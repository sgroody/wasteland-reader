/* ==========================================================================
   The Waste Land (1922) — An Annotated Reader
   Poem-first, unboxed modernist editorial workbench.
   ========================================================================== */
(function () {
  "use strict";

  const ED = window.WASTELAND_EDITION;
  if (!ED) {
    document.getElementById("poem-folio").innerHTML =
      "<p>Could not load edition data (<code>assets/edition-data.js</code>).</p>";
    return;
  }

  const STORAGE_KEY = "wasteland-reader-prefs";
  const DEFAULT_PREFS = {
    theme: "auto",
    size: "m",
    langmode: "gloss",
    quietHighlights: false,
    textOnly1922: false,
  };

  let prefs = loadPrefs();
  let currentView = "poem";
  let railOpen = false;       // Starts closed — poem owns the page!
  let activeAnnId = null;
  let activeEliotOnlyKey = null;
  let atlasMap = "city";     // "city" | "thames" | "world"
  let activePlaceId = "loc-london-bridge";
  let leafletMap = null;
  let leafletTileLayer = null;
  let leafletRefLayer = null;
  let leafletMarkers = new Map();
  let leafletTheme = null;
  let sourceFilter = "All";
  let voicesSubtab = "voices";
  let toastTimer = null;

  const lineByNum = new Map();
  const sceneById = new Map(ED.scenes.map((s) => [s.id, s]));
  const movementByPart = new Map(ED.movements.map((m, i) => [i + 1, m]));
  for (const ln of ED.lines) {
    if (ln.line > 0) lineByNum.set(ln.line, ln);
  }

  function loadPrefs() {
    try {
      const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || "{}");
      return Object.assign({}, DEFAULT_PREFS, saved);
    } catch {
      return Object.assign({}, DEFAULT_PREFS);
    }
  }

  function savePrefs() {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(prefs));
    } catch {}
  }

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function showToast(msg) {
    const el = document.getElementById("toast");
    el.textContent = msg;
    el.classList.add("show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove("show"), 2000);
  }

  /* ------------------------------------------------------------------------
     Apply Preferences
     ------------------------------------------------------------------------ */
  function applyPrefs() {
    const html = document.documentElement;
    const body = document.body;

    if (prefs.theme === "auto") delete html.dataset.theme;
    else html.dataset.theme = prefs.theme;

    html.dataset.size = prefs.size;
    body.dataset.langmode = prefs.langmode;

    body.classList.toggle("quiet-highlights", Boolean(prefs.quietHighlights));
    body.classList.toggle("text-only-1922", Boolean(prefs.textOnly1922));

    const drawer = document.getElementById("options-drawer");
    if (drawer) {
      ["theme", "size", "langmode"].forEach((name) => {
        const input = drawer.querySelector(`input[name="${name}"][value="${prefs[name]}"]`);
        if (input) input.checked = true;
      });
      ["quietHighlights", "textOnly1922"].forEach((name) => {
        const input = drawer.querySelector(`input[name="${name}"]`);
        if (input) input.checked = Boolean(prefs[name]);
      });
    }

    syncLeafletTiles(isDarkThemeNow());
  }

  /* ------------------------------------------------------------------------
     Contents / Scenes Slide-Over Drawer
     ------------------------------------------------------------------------ */
  function setContentsOpen(open) {
    document.getElementById("contents-drawer").hidden = !open;
    document.getElementById("contents-backdrop").hidden = !open;
    document.getElementById("btn-contents").setAttribute("aria-expanded", String(open));
  }

  function renderSceneRail() {
    const container = document.getElementById("scene-rail");
    let html = "";
    ED.movements.forEach((mov, idx) => {
      const partNum = idx + 1;
      const scenes = ED.scenes.filter((s) => s.part === partNum);
      html += `<div class="scene-group">`;
      html += `<button type="button" class="scene-part-btn" data-jump-part="${partNum}">${mov.numeral}. ${esc(mov.title)}</button>`;
      html += `<ul class="scene-list">`;
      for (const sc of scenes) {
        html += `<li>
          <button type="button" class="scene-item-btn" data-scene-id="${sc.id}" data-jump-line="${sc.line_start}">
            <span class="scene-item-lines">${sc.line_start}–${sc.line_end}</span>
            <span>${esc(sc.title)}</span>
            <span class="scene-item-meta">${esc(sc.voice)}</span>
          </button>
        </li>`;
      }
      html += `</ul></div>`;
    });
    container.innerHTML = html;
  }

  /* ------------------------------------------------------------------------
     Render Pure Poem Folio (Unified Front Matter + Unbroken Verse)
     ------------------------------------------------------------------------ */
  function renderPoem() {
    const folio = document.getElementById("poem-folio");
    const titleAnnId = "ww-title-the-waste-land-and-the-fisher-king";
    const epigraphItem = ED.lines.find((x) => x.type === "epigraph");
    const dedicationItem = ED.lines.find((x) => x.type === "dedication");

    let html = `
      <div class="front-matter">
        <header class="title-plate">
          <h1>
            <button type="button" class="title-btn" data-ann="${titleAnnId}" title="Read Eliot’s general note on the title and plan">
              <span class="title-core">The Waste Land</span>
            </button>
          </h1>
        </header>
        ${epigraphItem ? `<blockquote class="epigraph-block" id="line-epigraph">${epigraphItem.html}</blockquote>` : ""}
        ${dedicationItem ? `<p class="dedication-block" id="line-dedication">${dedicationItem.html}</p>` : ""}
      </div>
    `;

    html += `<div class="poem-lines">`;

    for (const item of ED.lines) {
      if (item.type === "epigraph" || item.type === "dedication") continue;
      if (item.type === "part_header") {
        const mov = movementByPart.get(item.part);
        const titleInner = item.ann_id
          ? `<button type="button" class="title-ann-btn" data-ann="${item.ann_id}">${mov.numeral}. ${esc(mov.title)}</button>`
          : `${mov.numeral}. ${esc(mov.title)}`;
        html += `
          <div class="movement-header" id="part-${item.part}">
            <h2 class="movement-title">${titleInner}</h2>
          </div>
        `;
        continue;
      }

      const isStanza = item.classes.includes("stanza");
      const indentClasses = item.classes
        .filter((c) => c !== "stanza" && c !== "nobreak")
        .map((c) => "cls-" + c)
        .join(" ");

      const hasEliot = Boolean(item.eliot_note_key);
      const showFifth = item.line % 5 === 0 || item.line === 1 || hasEliot;
      const numCls = `line-num${showFifth ? "" : " num-hidden"}${hasEliot ? " has-eliot" : ""}`;
      const numTitle = hasEliot
        ? `Line ${item.line} — includes T. S. Eliot’s 1922 Note (click to read)`
        : `Select line ${item.line}`;

      html += `
        <div class="poem-line${isStanza ? " stanza-top" : ""}" id="L${item.line}" data-line="${item.line}" data-part="${item.part}" data-scene="${item.scene || ""}">
          <button type="button" class="${numCls}" data-line-select="${item.line}"${hasEliot ? ` data-eliot-key="${item.eliot_note_key}"` : ""} title="${numTitle}">${item.line}</button>
          <div class="line-text ${indentClasses}">${item.html}</div>
        </div>
      `;
    }

    html += `</div>`;
    folio.innerHTML = html;
  }

  /* ------------------------------------------------------------------------
     Floating Right Commentary Panel (Economical Hierarchy + Progressive Disclosure)
     ------------------------------------------------------------------------ */
  function renderRail() {
    const rail = document.getElementById("commentary-rail");
    const body = document.getElementById("rail-body");

    if (!railOpen) {
      rail.hidden = true;
      return;
    }

    rail.hidden = false;
    if (activeAnnId && ED.annotations[activeAnnId]) {
      renderAnnotationCard(body, ED.annotations[activeAnnId]);
    } else if (activeEliotOnlyKey && ED.eliot_notes[activeEliotOnlyKey]) {
      renderEliotOnlyCard(body, ED.eliot_notes[activeEliotOnlyKey]);
    } else {
      closeRail();
    }
  }

  function closeRail() {
    railOpen = false;
    activeAnnId = null;
    activeEliotOnlyKey = null;
    document.querySelectorAll(".ann-span.is-active").forEach((el) => el.classList.remove("is-active"));
    document.querySelectorAll(".poem-line.line-active").forEach((el) => el.classList.remove("line-active"));
    renderRail();
  }

  function buildNoteHeader(refLabel, copyLine) {
    const refBtn = copyLine > 0
      ? `<button type="button" class="note-ref" data-copy-line="${copyLine}" title="Copy link to line ${copyLine}">${esc(refLabel)}</button>`
      : `<span class="note-ref" style="cursor:default">${esc(refLabel)}</span>`;
    return `
      <div class="note-head">
        ${refBtn}
        <div class="note-actions">
          <button type="button" class="rail-step-btn" data-rail-step="-1" title="Previous note ([)" aria-label="Previous note">‹</button>
          <button type="button" class="rail-step-btn" data-rail-step="1" title="Next note (])" aria-label="Next note">›</button>
          <button type="button" class="rail-step-btn rail-close-btn" id="btn-close-rail" data-rail-close="true" title="Close (Esc)" aria-label="Close note">×</button>
        </div>
      </div>
    `;
  }

  function renderAnnotationCard(body, ann) {
    const rangeLabel =
      ann.line_start === 0
        ? (ann.id.includes("epigraph") ? "Epigraph" : ann.id.includes("dedication") ? "Dedication" : ann.id.includes("part5") ? "Part V" : "Title & Plan")
        : ann.line_start === ann.line_end
        ? `Line ${ann.line_start}`
        : `Lines ${ann.line_start}–${ann.line_end}`;

    const eliotNote = ann.eliot_note_key ? ED.eliot_notes[ann.eliot_note_key] : null;
    const sc = ann.line_start > 0 ? ED.scenes.find((s) => s.line_start <= ann.line_start && ann.line_end <= s.line_end) : null;

    let html = buildNoteHeader(rangeLabel, ann.line_start);

    // Show concise heading only for places / front matter / thematic titles (avoid parroting a quoted line verbatim)
    const isVerbatimQuoteTitle = ann.title.startsWith("“") && ann.line_start > 0;
    if (!isVerbatimQuoteTitle) {
      html += `<h3 class="note-title">${esc(ann.title)}</h3>`;
    }

    // 1. Translation — concise English rendering only (original sits right beside it in the poem!)
    if (ann.translations && ann.translations.length) {
      const langs = [...new Set(ann.translations.map((t) => t.lang_name))].join(" & ");
      const joined = ann.translations.map((t) => t.translation).join(" ");
      html += `<div class="note-translation">
        <span class="tr-lang">${esc(langs)}</span>
        “${esc(joined)}”
      </div>`;
    }

    // 2. T. S. Eliot's own 1922 Note (prominent, calm tinted block)
    if (eliotNote) {
      html += `<div class="note-eliot layer-eliot">
        <span class="note-eliot-tag">Eliot’s 1922 Note</span>
        <div>${eliotNote.html}</div>
        ${eliotNote.translation ? `<p class="tr-note"><strong>English:</strong> ${esc(eliotNote.translation.text)}</p>` : ""}
      </div>`;
    }

    // 3. Single primary commentary body (never stack two overlapping commentary paragraphs by default!)
    let hasSecondaryWW = false;
    if (ann.commentary) {
      html += `<div class="note-body layer-editorial"><p>${esc(ann.commentary)}</p></div>`;
      hasSecondaryWW = Boolean(ann.winding_way_html);
    } else if (ann.winding_way_html) {
      html += `<div class="note-body layer-ww">${ann.winding_way_html}</div>`;
    }

    // 4. Collapsible secondary scholarly layers — 1 click away, zero wall-of-text clutter
    if (ann.primary_source) {
      const ps = ann.primary_source;
      html += `<details class="note-fold layer-source">
        <summary><span>Source · ${esc(ps.author)}, <em>${esc(ps.work)}</em></span></summary>
        <div class="note-fold-body">
          ${ps.citation ? `<div class="src-meta">${esc(ps.citation)}</div>` : ""}
          <blockquote class="src-quote"${ps.original_lang ? ` lang="${esc(ps.original_lang)}"` : ""}>${esc(ps.original)}</blockquote>
          ${ps.translation ? `<p class="tr-note"><strong>English:</strong> ${esc(ps.translation)}</p>` : ""}
        </div>
      </details>`;
    }

    if (ann.pound_note) {
      html += `<details class="note-fold layer-pound">
        <summary><span>1922 drafts &amp; Ezra Pound</span></summary>
        <div class="note-fold-body"><p>${esc(ann.pound_note)}</p></div>
      </details>`;
    }

    if (hasSecondaryWW) {
      html += `<details class="note-fold layer-ww">
        <summary><span>More context · Winding Way</span></summary>
        <div class="note-fold-body">
          ${ann.winding_way_html}
          <p class="tr-note"><a href="${esc(ann.winding_way_url)}" target="_blank" rel="noopener noreferrer">wasteland.windingway.org</a> (CC BY-SA 4.0)</p>
        </div>
      </details>`;
    }

    // 5. Quiet footer: echoes, Atlas link, speaker context, or Winding Way credit
    const footRows = [];
    if (ann.place_id || (ann.cross_refs && ann.cross_refs.length)) {
      const links = [];
      if (ann.place_id) links.push(`<button type="button" class="echo-link" data-jump-atlas="${esc(ann.place_id)}" data-atlas-target="${esc(ann.place_map || "city")}">Atlas ↗</button>`);
      for (const cr of (ann.cross_refs || [])) {
        links.push(`<button type="button" class="echo-link" data-jump-line="${cr.line}">${esc(cr.label)}</button>`);
      }
      footRows.push(`<div class="note-foot-row layer-motifs">${links.join("")}</div>`);
    }
    if (sc) {
      footRows.push(`<div class="note-foot-row layer-motifs">${esc(sc.voice)} · ${esc(sc.setting)}</div>`);
    }
    if (!hasSecondaryWW && ann.winding_way_url) {
      footRows.push(`<div class="note-foot-row layer-ww">Note via <a href="${esc(ann.winding_way_url)}" target="_blank" rel="noopener noreferrer">Winding Way</a> (CC BY-SA 4.0)</div>`);
    }

    if (footRows.length) {
      html += `<div class="note-foot">${footRows.join("")}</div>`;
    }

    body.innerHTML = html;
  }

  function renderEliotOnlyCard(body, note) {
    body.innerHTML = `
      ${buildNoteHeader(note.label, note.line)}
      <div class="note-eliot layer-eliot">
        <span class="note-eliot-tag">Eliot’s 1922 Note</span>
        <div>${note.html}</div>
        ${note.translation ? `<p class="tr-note"><strong>English:</strong> ${esc(note.translation.text)}</p>` : ""}
      </div>
    `;
  }

  /* ------------------------------------------------------------------------
     Selection & Navigation
     ------------------------------------------------------------------------ */
  function selectAnnotation(annId, shouldScrollPoem = false) {
    const ann = ED.annotations[annId];
    if (!ann) return;
    if (currentView !== "poem") switchView("poem");

    railOpen = true;
    activeAnnId = annId;
    activeEliotOnlyKey = null;

    document.querySelectorAll(".ann-span.is-active").forEach((el) => el.classList.remove("is-active"));
    document.querySelectorAll(".poem-line.line-active").forEach((el) => el.classList.remove("line-active"));

    document.querySelectorAll(`.ann-span[data-ann="${CSS.escape(annId)}"]`).forEach((el) => {
      el.classList.add("is-active");
    });

    if (ann.line_start > 0) {
      for (let ln = ann.line_start; ln <= ann.line_end; ln++) {
        document.getElementById("L" + ln)?.classList.add("line-active");
      }
      if (shouldScrollPoem) {
        document.getElementById("L" + ann.line_start)?.scrollIntoView({ behavior: "smooth", block: "center" });
      }
    } else if (shouldScrollPoem) {
      window.scrollTo({ top: 0, behavior: "smooth" });
    }

    renderRail();
    document.getElementById("commentary-rail").scrollTop = 0;
  }

  function selectLine(lineNum, shouldScroll = true, preferEliot = false) {
    if (currentView !== "poem") switchView("poem");
    const ln = lineByNum.get(lineNum);
    if (!ln) return;

    if (preferEliot && ln.eliot_note_key && prefs.textOnly1922) {
      railOpen = true;
      activeAnnId = null;
      activeEliotOnlyKey = ln.eliot_note_key;
      renderRail();
    } else {
      let targetAnn = ln.ann_ids && ln.ann_ids.length ? ln.ann_ids[0] : ln.fallback_ann_id;
      if (!targetAnn) {
        for (const id of ED.annotation_order) {
          const a = ED.annotations[id];
          if (a.line_start > 0 && a.line_start <= lineNum && lineNum <= a.line_end) {
            targetAnn = id;
            break;
          }
        }
      }
      if (targetAnn && !prefs.textOnly1922) {
        selectAnnotation(targetAnn, false);
      } else if (ln.eliot_note_key) {
        railOpen = true;
        activeAnnId = null;
        activeEliotOnlyKey = ln.eliot_note_key;
        renderRail();
      }
    }

    const row = document.getElementById("L" + lineNum);
    if (row) {
      if (shouldScroll) row.scrollIntoView({ behavior: "smooth", block: "center" });
      row.classList.add("line-flash");
      setTimeout(() => row.classList.remove("line-flash"), 950);
    }
  }

  function stepAnnotation(delta) {
    if (prefs.textOnly1922) {
      const order = ED.eliot_notes_order;
      if (!order.length) return;
      let idx = activeEliotOnlyKey ? order.indexOf(activeEliotOnlyKey) : -1;
      if (idx === -1) idx = delta > 0 ? 0 : order.length - 1;
      else idx = (idx + delta + order.length) % order.length;
      const key = order[idx];
      const note = ED.eliot_notes[key];
      if (!note) return;
      railOpen = true;
      activeAnnId = null;
      activeEliotOnlyKey = key;
      document.querySelectorAll(".ann-span.is-active").forEach((el) => el.classList.remove("is-active"));
      document.querySelectorAll(".poem-line.line-active").forEach((el) => el.classList.remove("line-active"));
      if (note.line > 0) {
        const row = document.getElementById("L" + note.line);
        if (row) {
          row.classList.add("line-active");
          row.scrollIntoView({ behavior: "smooth", block: "center" });
        }
      } else {
        window.scrollTo({ top: 0, behavior: "smooth" });
      }
      renderRail();
      document.getElementById("commentary-rail").scrollTop = 0;
      return;
    }
    const order = ED.annotation_order;
    if (!order.length) return;
    let idx = activeAnnId ? order.indexOf(activeAnnId) : -1;
    if (idx === -1) idx = delta > 0 ? 0 : order.length - 1;
    else idx = (idx + delta + order.length) % order.length;
    selectAnnotation(order[idx], true);
  }

  /* ------------------------------------------------------------------------
     Companion Views
     ------------------------------------------------------------------------ */
  function renderEliotNotesView() {
    const sec = document.getElementById("view-notes");
    let html = `
      <h1>T. S. Eliot’s 1922 Notes</h1>
      <p class="folio-lead">
        Eliot’s original endnotes from the December 1922 Boni &amp; Liveright edition, with plain-English translations
        supplied for the nine untranslated Latin, Greek, Italian, French, German, and Provençal quotations he left inside them.
      </p>
    `;
    let lastSection = null;
    for (const key of ED.eliot_notes_order) {
      const n = ED.eliot_notes[key];
      if (n.section !== lastSection) {
        html += `<h2 class="section-h">${esc(n.section)}</h2>`;
        lastSection = n.section;
      }
      html += `
        <article class="enote-entry" id="enote-${esc(n.key)}">
          <div class="enote-head">
            <span class="enote-label">${esc(n.label)}</span>
            ${n.line > 0 ? `<button type="button" class="enote-jump" data-jump-line="${n.line}">Return to line ${n.line} ↗</button>` : `<button type="button" class="enote-jump" data-jump-part="1">Go to poem ↗</button>`}
          </div>
          <div>${n.html}</div>
          ${n.translation ? `<p class="tr-note"><strong>Translation (${esc(n.translation.lang)}):</strong> ${esc(n.translation.text)}</p>` : ""}
        </article>
      `;
    }
    sec.innerHTML = html;
  }

  function getAtlasPresetPlaces(key) {
    if (key === "city") return ED.places.filter((p) => p.map === "city");
    if (key === "thames") return ED.places.filter((p) => p.map === "city" || p.map === "thames");
    return ED.places.filter((p) => p.map === "world");
  }

  function fitAtlasPreset(key, animate = true) {
    if (!leafletMap || typeof L === "undefined") return;
    const pts = getAtlasPresetPlaces(key);
    if (!pts.length) return;
    const bounds = L.latLngBounds(pts.map((p) => [p.lat, p.lng]));
    leafletMap.fitBounds(bounds, { padding: [36, 36], maxZoom: key === "city" ? 15 : 12, animate });
  }

  function isDarkThemeNow() {
    return (
      prefs.theme === "dark" ||
      (prefs.theme === "auto" && window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches)
    );
  }

  function syncLeafletTiles(isDark) {
    if (!leafletMap || typeof L === "undefined") return;
    const style = isDark ? "dark" : "light";
    if (leafletTheme === style && leafletTileLayer) return;
    leafletTheme = style;
    if (leafletTileLayer) leafletMap.removeLayer(leafletTileLayer);
    if (leafletRefLayer) leafletMap.removeLayer(leafletRefLayer);

    const baseName = isDark ? "World_Dark_Gray_Base" : "World_Light_Gray_Base";
    const refName  = isDark ? "World_Dark_Gray_Reference" : "World_Light_Gray_Reference";

    leafletTileLayer = L.tileLayer(
      `https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/${baseName}/MapServer/tile/{z}/{y}/{x}`,
      { maxZoom: 16, attribution: "Tiles &copy; Esri, HERE, Garmin, OpenStreetMap" }
    ).addTo(leafletMap);

    leafletRefLayer = L.tileLayer(
      `https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/${refName}/MapServer/tile/{z}/{y}/{x}`,
      { maxZoom: 16, pane: "overlayPane" }
    ).addTo(leafletMap);
  }

  function styleAtlasMarkers() {
    const dark = isDarkThemeNow();
    const accent = dark ? "#8cb4cf" : "#25465d";
    const activeFill = dark ? "#e2e2dd" : "#16171a";
    const stroke = dark ? "#171a1e" : "#fbfaf7";

    for (const [id, marker] of leafletMarkers.entries()) {
      const isAct = id === activePlaceId;
      marker.setStyle({
        radius: isAct ? 9 : 6.5,
        fillColor: isAct ? activeFill : accent,
        color: stroke,
        weight: isAct ? 2.5 : 2,
        fillOpacity: 0.95,
      });
      if (isAct) marker.bringToFront();
    }
  }

  function renderAtlasInspector() {
    const inspector = document.getElementById("atlas-inspector");
    if (!inspector) return;

    const listPlaces = getAtlasPresetPlaces(atlasMap);

    const activePlace = ED.places.find((p) => p.id === activePlaceId) || listPlaces[0];
    if (activePlace) activePlaceId = activePlace.id;

    inspector.innerHTML = `
      ${activePlace ? `
        <span class="ref-kicker">Part ${esc(activePlace.part)} · Lines ${activePlace.lines.join(", ")}</span>
        <h2 style="margin:0.15rem 0 0.45rem;font-size:1.3rem;font-weight:400">${esc(activePlace.name)}</h2>
        <p style="margin:0 0 0.75rem;color:var(--ink-soft);font-size:0.92rem">${esc(activePlace.desc)}</p>
        <div class="echo-list" style="margin-bottom:1.25rem">
          ${activePlace.lines.map((ln) => `<button type="button" class="echo-link" data-jump-line="${ln}">Jump to line ${ln} ↗</button>`).join("")}
        </div>
      ` : ""}
      <ul class="atlas-list">
        ${listPlaces.map((p) => `
          <li><button type="button" class="atlas-list-btn${activePlace && p.id === activePlace.id ? " active" : ""}" data-place-id="${p.id}">
            ${esc(p.name)}<span>ll. ${p.lines.join(", ")}</span>
          </button></li>
        `).join("")}
      </ul>
    `;

    document.querySelectorAll("[data-atlas-map]").forEach((b) => {
      b.setAttribute("aria-pressed", String(b.dataset.atlasMap === atlasMap));
    });
    styleAtlasMarkers();
  }

  function focusPlaceOnMap(placeId, shouldZoom = true) {
    const p = ED.places.find((x) => x.id === placeId);
    if (!p) return;
    activePlaceId = p.id;
    renderAtlasInspector();
    if (leafletMap) {
      const targetZoom = p.map === "city" ? 16 : p.map === "thames" ? 12 : 6;
      if (shouldZoom) leafletMap.setView([p.lat, p.lng], Math.max(leafletMap.getZoom(), targetZoom), { animate: true });
      else leafletMap.panTo([p.lat, p.lng], { animate: true });
    }
  }

  function renderAtlasView(flyToActive = false) {
    const sec = document.getElementById("view-atlas");
    if (!sec.querySelector("#atlas-map")) {
      sec.innerHTML = `
        <h1>Literary Atlas</h1>
        <p class="folio-lead">
          Real street-level and continental maps of the 28 places woven into <em>The Waste Land</em>—from Eliot’s daily
          commute over London Bridge past St. Mary Woolnoth to Lake Leman, Carthage, Jerusalem, and the Himalayas.
        </p>
        <div class="subtab-bar" role="group" aria-label="Choose map region">
          <button type="button" class="subtab-btn" data-atlas-map="city" aria-pressed="${atlasMap === "city"}">City of London (Street Level)</button>
          <button type="button" class="subtab-btn" data-atlas-map="thames" aria-pressed="${atlasMap === "thames"}">Greater Thames &amp; Margate</button>
          <button type="button" class="subtab-btn" data-atlas-map="world" aria-pressed="${atlasMap === "world"}">Europe, Mediterranean &amp; India</button>
        </div>
        <div class="atlas-layout">
          <div class="atlas-plate">
            <div id="atlas-map" class="atlas-map-canvas" role="region" aria-label="Interactive map of The Waste Land locations"></div>
            <div class="atlas-map-note">
              <span>Zoom, pan, or click any pin · Real street &amp; world cartography via Esri World Gray Canvas</span>
              <span id="atlas-coords"></span>
            </div>
          </div>
          <div id="atlas-inspector"></div>
        </div>
      `;

      if (typeof L !== "undefined") {
        leafletMap = L.map("atlas-map", {
          center: [51.5122, -0.0888],
          zoom: 15,
          scrollWheelZoom: true,
        });
        syncLeafletTiles(isDarkThemeNow());

        // Plot all 28 real GPS pins across the entire globe so panning/zooming always reveals everything seamlessly!
        leafletMarkers.clear();
        for (const p of ED.places) {
          const m = L.circleMarker([p.lat, p.lng], { radius: 6.5 }).addTo(leafletMap);
          m.bindTooltip(`${p.name} (ll. ${p.lines.join(", ")})`, {
            direction: "top",
            offset: [0, -6],
            className: "wl-tooltip",
          });
          m.on("click", () => {
            activePlaceId = p.id;
            renderAtlasInspector();
          });
          leafletMarkers.set(p.id, m);
        }
      } else {
        document.getElementById("atlas-map").innerHTML =
          `<p style="padding:1.5rem;color:var(--muted)">Map library did not load. Browse all 28 places in the index on the right.</p>`;
      }
    }

    renderAtlasInspector();
    if (leafletMap) {
      setTimeout(() => {
        leafletMap.invalidateSize();
        syncLeafletTiles(isDarkThemeNow());
        if (flyToActive) {
          focusPlaceOnMap(activePlaceId, true);
        } else {
          fitAtlasPreset(atlasMap, false);
        }
      }, 60);
    }
  }

  function renderSourcesView() {
    const sec = document.getElementById("view-sources");
    const cats = ["All", ...new Set(ED.sources.map((s) => s.cat))];
    const list = sourceFilter === "All" ? ED.sources : ED.sources.filter((s) => s.cat === sourceFilter);

    sec.innerHTML = `
      <h1>Sources &amp; Allusions</h1>
      <p class="folio-lead">
        Thirty-three literary, scriptural, operatic, and anthropological works quoted or echoed in <em>The Waste Land</em>.
      </p>
      <div class="filter-bar" role="group" aria-label="Filter sources">
        ${cats.map((c) => `<button type="button" class="filter-pill" data-source-cat="${esc(c)}" aria-pressed="${c === sourceFilter}">${esc(c)}</button>`).join("")}
      </div>
      <div class="ref-grid">
        ${list.map((s) => `
          <article class="ref-item">
            <span class="ref-kicker">${esc(s.cat)}</span>
            <h3>${esc(s.author)}</h3>
            <div class="ref-sub">${esc(s.work)}</div>
            <p>${esc(s.note)}</p>
            <div class="echo-list">
              ${s.lines.map((ln) => ln === 0
                ? `<button type="button" class="echo-link" data-open-ann="ww-title-the-waste-land-and-the-fisher-king">Front / Note</button>`
                : `<button type="button" class="echo-link" data-jump-line="${ln}">Line ${ln}</button>`
              ).join("")}
            </div>
          </article>
        `).join("")}
      </div>
    `;
  }

  function renderVoicesView() {
    const sec = document.getElementById("view-voices");
    let content = "";

    if (voicesSubtab === "voices") {
      content = `<div class="ref-grid">
        ${ED.scenes.map((sc) => {
          const mov = movementByPart.get(sc.part);
          return `
            <article class="ref-item">
              <span class="ref-kicker">${mov.numeral}. ${esc(mov.title)} · ll. ${sc.line_start}–${sc.line_end}</span>
              <h3>${esc(sc.title)}</h3>
              <div class="ref-sub">${esc(sc.voice)}</div>
              <p>${esc(sc.setting)}</p>
              <div class="echo-list"><button type="button" class="echo-link" data-jump-line="${sc.line_start}">Read from line ${sc.line_start} ↗</button></div>
            </article>
          `;
        }).join("")}
      </div>`;
    } else if (voicesSubtab === "tarot") {
      content = `<div class="ref-grid">
        ${ED.tarot.map((c) => `
          <article class="ref-item">
            <span class="ref-kicker">Line ${c.line} · ${esc(c.status)}</span>
            <h3>${esc(c.name)}</h3>
            <p>${esc(c.meaning)}</p>
            <div class="echo-list">
              <button type="button" class="echo-link" data-jump-line="${c.line}">Spread (l. ${c.line})</button>
              ${c.fulfillment.map((f) => `<button type="button" class="echo-link" data-jump-line="${f.line}">${esc(f.label)}</button>`).join("")}
            </div>
          </article>
        `).join("")}
      </div>`;
    } else {
      content = `<div class="ref-grid">
        ${ED.motifs.map((m) => `
          <article class="ref-item" id="motif-${m.id}">
            <span class="ref-kicker">${m.lines.length} occurrences</span>
            <h3>${esc(m.name)}</h3>
            <p>${esc(m.desc)}</p>
            <div class="echo-list">
              ${m.lines.map((ln) => `<button type="button" class="echo-link" data-jump-line="${ln}">l. ${ln}</button>`).join("")}
            </div>
          </article>
        `).join("")}
      </div>`;
    }

    sec.innerHTML = `
      <h1>Voices, Tarot &amp; Motifs</h1>
      <p class="folio-lead">
        Eliot’s working title was <em>“He Do the Police in Different Voices.”</em> Browse the 19 scenes and speakers,
        Madame Sosostris’s 8 Tarot cards, or the poem’s 12 recurring motifs.
      </p>
      <div class="subtab-bar" role="group" aria-label="Voices and Tarot subviews">
        <button type="button" class="subtab-btn" data-voices-sub="voices" aria-pressed="${voicesSubtab === "voices"}">19 Scenes &amp; Voices</button>
        <button type="button" class="subtab-btn" data-voices-sub="tarot" aria-pressed="${voicesSubtab === "tarot"}">Tarot Deck (8)</button>
        <button type="button" class="subtab-btn" data-voices-sub="motifs" aria-pressed="${voicesSubtab === "motifs"}">Motifs (12)</button>
      </div>
      ${content}
    `;
  }

  function renderAboutView() {
    const sec = document.getElementById("view-about");
    sec.innerHTML = `
      <h1>About This Edition</h1>
      <p class="folio-lead">
        A poem-first, offline reading edition of T. S. Eliot’s <em>The Waste Land</em> (1922). The verse stands
        uncluttered by default; commentary, Eliot’s 1922 Notes, primary source passages, and 7-language translations
        open quietly beside the text only when you call for them.
      </p>

      <h2 class="section-h">Keyboard Shortcuts</h2>
      <table class="kbd-table">
        <thead><tr><th>Key</th><th>Action</th></tr></thead>
        <tbody>
          <tr><td><kbd>C</kbd></td><td>Open or close the Movements &amp; 19 Scenes contents drawer</td></tr>
          <tr><td><kbd>L</kbd></td><td>Cycle foreign languages: <em>In margin</em> → <em>Beneath (Interlinear)</em> → <em>In place</em></td></tr>
          <tr><td><kbd>[</kbd> / <kbd>]</kbd></td><td>Step to the previous / next annotation</td></tr>
          <tr><td><kbd>/</kbd></td><td>Search poem lines, Eliot’s notes, commentary &amp; sources</td></tr>
          <tr><td><kbd>O</kbd></td><td>Open or close Display options</td></tr>
          <tr><td><kbd>Esc</kbd></td><td>Close the commentary sheet, contents drawer, display popover, or search</td></tr>
        </tbody>
      </table>

      <h2 class="section-h">Texts &amp; Provenance</h2>
      <ul>
        <li><strong>Poem &amp; 1922 Notes</strong>: T. S. Eliot, <em>The Waste Land</em> (New York: Boni &amp; Liveright, 1922), Public Domain. Canonical text verified (epigraph polytonic Greek restored; line 356 <em>pine trees</em>).</li>
        <li><strong>Winding Way Annotations</strong>: All 86 notes adapted from <a href="https://wasteland.windingway.org/" target="_blank" rel="noopener noreferrer">wasteland.windingway.org</a> under <strong>CC BY-SA 4.0</strong>, clearly credited on each note.</li>
        <li><strong>Expanded Apparatus</strong>: 15 additional scholarly notes filling unannotated passages (Chaucer/April, Hyacinth Girl, pub scene, Tiresias &amp; the typist, all of Part IV), direct primary source quotations, Ezra Pound’s 1922 manuscript revisions (from Valerie Eliot’s 1971 <em>Facsimile</em>), and translations of all 9 untranslated quotations inside Eliot’s own 1922 Notes.</li>
        <li><strong>Typography</strong>: Self-hosted <em>Libre Caslon Text</em> (a nod to the Caslon hand-set by Virginia Woolf at the Hogarth Press in 1923), <em>IBM Plex Sans</em>, and <em>GFS Didot</em> (SIL OFL 1.1).</li>
      </ul>
    `;
  }

  /* ------------------------------------------------------------------------
     View Switching & Instant Search
     ------------------------------------------------------------------------ */
  const VIEW_LABELS = {
    notes: "Eliot’s Notes",
    atlas: "Literary Atlas",
    sources: "Sources",
    voices: "Voices & Tarot",
    about: "About",
  };

  function setRefMenuOpen(open) {
    const menu = document.getElementById("ref-menu");
    const btn = document.getElementById("btn-ref-menu");
    if (menu) menu.hidden = !open;
    if (btn) btn.setAttribute("aria-expanded", String(open));
  }

  function switchView(viewName, updateHash = true) {
    currentView = viewName;
    setRefMenuOpen(false);
    document.querySelectorAll(".view-section").forEach((s) => {
      s.hidden = s.id !== "view-" + viewName;
    });
    document.querySelectorAll(".ref-drop-item").forEach((t) => {
      if (t.dataset.view === viewName) t.setAttribute("aria-current", "page");
      else t.removeAttribute("aria-current");
    });

    const locBtn = document.getElementById("btn-contents");
    const backBtn = document.getElementById("btn-back-poem");
    const refBtn = document.getElementById("btn-ref-menu");
    const refLbl = document.getElementById("ref-menu-label");
    if (viewName === "poem") {
      if (locBtn) locBtn.hidden = false;
      if (backBtn) backBtn.hidden = true;
      if (refBtn) refBtn.classList.remove("is-active");
      if (refLbl) refLbl.textContent = "Reference";
    } else {
      if (locBtn) locBtn.hidden = true;
      if (backBtn) backBtn.hidden = false;
      if (refBtn) refBtn.classList.add("is-active");
      if (refLbl) refLbl.textContent = VIEW_LABELS[viewName] || "Reference";
    }

    if (viewName === "atlas") renderAtlasView();
    if (viewName === "sources") renderSourcesView();
    if (viewName === "voices") renderVoicesView();
    if (updateHash) {
      try { history.replaceState(null, "", "#" + viewName); } catch {}
    }
    window.scrollTo({ top: 0, behavior: "instant" });
  }

  function openSearch() {
    document.getElementById("search-backdrop").hidden = false;
    const input = document.getElementById("search-input");
    input.focus();
    input.select();
    runSearch(input.value);
  }

  function closeSearch() {
    document.getElementById("search-backdrop").hidden = true;
  }

  function highlightMatch(text, query) {
    const safe = esc(text);
    if (!query) return safe;
    const re = new RegExp("(" + query.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig");
    return safe.replace(re, "<mark>$1</mark>");
  }

  function runSearch(rawQuery) {
    const q = (rawQuery || "").trim().toLowerCase();
    const out = document.getElementById("search-results");
    if (!q) {
      out.innerHTML = `<p style="padding:0.65rem 0;color:var(--muted);font-family:var(--font-ui);font-size:0.82rem">
        Search across all 433 lines, Eliot’s 1922 Notes, 101 annotations, primary sources, and places (e.g. <em>Tiresias</em>, <em>Dante</em>, <em>Phlebas</em>, <em>Pound</em>).
      </p>`;
      return;
    }

    const hits = [];
    for (const ln of ED.lines) {
      if (ln.type === "line" && ln.plain.toLowerCase().includes(q)) {
        hits.push({ meta: `Poem · Line ${ln.line}`, body: ln.plain, line: ln.line });
      }
    }
    for (const id of ED.annotation_order) {
      const a = ED.annotations[id];
      const hay = [
        a.title, a.commentary || "", a.pound_note || "",
        a.primary_source ? `${a.primary_source.author} ${a.primary_source.work} ${a.primary_source.original} ${a.primary_source.translation || ""}` : "",
        (a.winding_way_html || "").replace(/<[^>]+>/g, " "),
      ].join(" ");
      if (hay.toLowerCase().includes(q)) {
        const idx = hay.toLowerCase().indexOf(q);
        const start = Math.max(0, idx - 50);
        const snippet = (start > 0 ? "…" : "") + hay.slice(start, start + 145).trim() + "…";
        hits.push({ meta: `Note · ${a.line_start > 0 ? "Line " + a.line_start : "Front"} · ${a.title}`, body: snippet, annId: id });
      }
    }
    for (const key of ED.eliot_notes_order) {
      const n = ED.eliot_notes[key];
      const plain = n.html.replace(/<[^>]+>/g, " ") + " " + (n.translation ? n.translation.text : "");
      if (plain.toLowerCase().includes(q)) {
        const idx = plain.toLowerCase().indexOf(q);
        const start = Math.max(0, idx - 45);
        hits.push({ meta: `Eliot 1922 · ${n.label}`, body: (start > 0 ? "…" : "") + plain.slice(start, start + 140).trim() + "…", line: n.line || 1 });
      }
    }

    if (!hits.length) {
      out.innerHTML = `<p style="padding:0.65rem 0;color:var(--muted)">No matches for “${esc(rawQuery)}”.</p>`;
      return;
    }

    out.innerHTML = hits.slice(0, 40).map((h, i) => `
      <button type="button" class="search-hit" data-hit-idx="${i}">
        <div class="search-hit-meta">${esc(h.meta)}</div>
        <div class="search-hit-body">${highlightMatch(h.body, rawQuery.trim())}</div>
      </button>
    `).join("");

    out.querySelectorAll(".search-hit").forEach((btn) => {
      btn.addEventListener("click", () => {
        const h = hits[Number(btn.dataset.hitIdx)];
        closeSearch();
        if (h.annId) selectAnnotation(h.annId, true);
        else if (h.line) selectLine(h.line, true);
      });
    });
  }

  function updateScrollUi() {
    const fill = document.getElementById("progress-fill");
    const docH = document.documentElement.scrollHeight - window.innerHeight;
    if (fill && docH > 0) {
      fill.style.width = Math.max(0, Math.min(100, (window.scrollY / docH) * 100)).toFixed(1) + "%";
    }
    if (currentView !== "poem") return;
    const lines = document.querySelectorAll(".poem-line[data-scene]");
    let activeScene = ED.scenes[0]?.id;
    let activePart = 1;
    for (const el of lines) {
      if (el.getBoundingClientRect().top <= 240) {
        activeScene = el.dataset.scene;
        activePart = Number(el.dataset.part || 1);
      } else {
        break;
      }
    }
    // Also honor movement headers scrolled near the top of the viewport
    document.querySelectorAll(".movement-header").forEach((mh) => {
      if (mh.getBoundingClientRect().top <= 180) {
        const num = Number((mh.id || "").replace("part-", ""));
        if (num >= 1) activePart = num;
      }
    });
    document.querySelectorAll(".scene-item-btn").forEach((b) => {
      b.classList.toggle("active", b.dataset.sceneId === activeScene);
    });
    const mov = movementByPart.get(activePart);
    const lbl = document.getElementById("locator-label");
    if (mov && lbl) {
      lbl.textContent = `${mov.numeral}. ${mov.title}`;
    }
  }

  /* ------------------------------------------------------------------------
     Events & Keyboard Shortcuts
     ------------------------------------------------------------------------ */
  function bindEvents() {
    document.querySelectorAll("[data-view]").forEach((btn) => {
      btn.addEventListener("click", () => switchView(btn.dataset.view));
    });
    document.querySelector("[data-view-link]")?.addEventListener("click", (e) => {
      e.preventDefault();
      switchView("poem");
    });

    // Contents / Jump to Passage drawer
    document.getElementById("btn-contents").addEventListener("click", () => {
      const isOpen = !document.getElementById("contents-drawer").hidden;
      setContentsOpen(!isOpen);
    });
    document.getElementById("btn-contents-close").addEventListener("click", () => setContentsOpen(false));
    document.getElementById("contents-backdrop").addEventListener("click", () => setContentsOpen(false));

    // Reference dropdown menu
    const refBtn = document.getElementById("btn-ref-menu");
    const refMenu = document.getElementById("ref-menu");
    refBtn.addEventListener("click", () => {
      setRefMenuOpen(refMenu.hidden);
    });

    // Display options popover
    const optBtn = document.getElementById("btn-options");
    const optDrawer = document.getElementById("options-drawer");
    function toggleOptions(force) {
      const open = typeof force === "boolean" ? force : optDrawer.hidden;
      optDrawer.hidden = !open;
      optBtn.setAttribute("aria-expanded", String(open));
    }
    optBtn.addEventListener("click", () => toggleOptions());
    document.getElementById("btn-options-close").addEventListener("click", () => toggleOptions(false));
    optDrawer.addEventListener("change", (e) => {
      const t = e.target;
      if (!t || !t.name) return;
      prefs[t.name] = t.type === "checkbox" ? t.checked : t.value;
      savePrefs();
      applyPrefs();
      if (railOpen) renderRail();
    });
    document.getElementById("btn-reset-prefs").addEventListener("click", () => {
      prefs = Object.assign({}, DEFAULT_PREFS);
      savePrefs();
      applyPrefs();
      if (railOpen) renderRail();
      showToast("Display options reset");
    });

    // Delegated note-header actions (step & close) handled in main click listener below

    // Search
    document.getElementById("btn-search").addEventListener("click", openSearch);
    document.getElementById("btn-search-close").addEventListener("click", closeSearch);
    document.getElementById("search-backdrop").addEventListener("click", (e) => {
      if (e.target.id === "search-backdrop") closeSearch();
    });
    document.getElementById("search-input").addEventListener("input", (e) => runSearch(e.target.value));

    // Synchronized multi-line hover
    const folio = document.getElementById("poem-folio");
    folio.addEventListener("mouseover", (e) => {
      const span = e.target.closest(".ann-span");
      if (!span) return;
      document.querySelectorAll(`.ann-span[data-ann="${CSS.escape(span.dataset.ann)}"]`).forEach((el) => el.classList.add("is-hovered"));
    });
    folio.addEventListener("mouseout", (e) => {
      const span = e.target.closest(".ann-span");
      if (!span) return;
      document.querySelectorAll(`.ann-span[data-ann="${CSS.escape(span.dataset.ann)}"]`).forEach((el) => el.classList.remove("is-hovered"));
    });

    // Delegated clicks
    document.addEventListener("click", (e) => {
      if (!optDrawer.hidden && !optDrawer.contains(e.target) && !optBtn.contains(e.target)) {
        toggleOptions(false);
      }
      if (!refMenu.hidden && !refMenu.contains(e.target) && !refBtn.contains(e.target)) {
        setRefMenuOpen(false);
      }

      const stepBtn = e.target.closest("[data-rail-step]");
      if (stepBtn) {
        stepAnnotation(Number(stepBtn.dataset.railStep));
        return;
      }
      if (e.target.closest("[data-rail-close]")) {
        closeRail();
        return;
      }

      const annEl = e.target.closest("[data-ann]");
      if (annEl && !prefs.textOnly1922) {
        selectAnnotation(annEl.dataset.ann, false);
        return;
      }

      const openAnnEl = e.target.closest("[data-open-ann]");
      if (openAnnEl) {
        selectAnnotation(openAnnEl.dataset.openAnn, openAnnEl.dataset.scrollPoem !== "false");
        return;
      }

      const lineSel = e.target.closest("[data-line-select]");
      if (lineSel) {
        selectLine(Number(lineSel.dataset.lineSelect), false, Boolean(lineSel.dataset.eliotKey));
        return;
      }

      const jumpLine = e.target.closest("[data-jump-line]");
      if (jumpLine) {
        setContentsOpen(false);
        const v = jumpLine.dataset.jumpView;
        const ln = Number(jumpLine.dataset.jumpLine || 0);
        if (v === "notes") {
          switchView("notes");
          if (ln) {
            const target = document.getElementById("enote-" + ln);
            if (target) {
              target.scrollIntoView({ behavior: "smooth", block: "center" });
              target.classList.add("flash");
              setTimeout(() => target.classList.remove("flash"), 1300);
            }
          }
        } else if (ln > 0) {
          selectLine(ln, true);
        }
        return;
      }

      const jumpPart = e.target.closest("[data-jump-part]");
      if (jumpPart) {
        setContentsOpen(false);
        const pNum = Number(jumpPart.dataset.jumpPart);
        if (currentView !== "poem") switchView("poem");
        const mov = movementByPart.get(pNum);
        const lbl = document.getElementById("locator-label");
        if (mov && lbl) lbl.textContent = `${mov.numeral}. ${mov.title}`;
        document.getElementById("part-" + pNum)?.scrollIntoView({ behavior: "smooth", block: "start" });
        return;
      }

      const jumpAtlas = e.target.closest("[data-jump-atlas]");
      if (jumpAtlas) {
        atlasMap = jumpAtlas.dataset.atlasTarget || "city";
        activePlaceId = jumpAtlas.dataset.jumpAtlas;
        switchView("atlas");
        renderAtlasView(true);
        return;
      }

      const jumpMotif = e.target.closest("[data-jump-motif]");
      if (jumpMotif) {
        voicesSubtab = "motifs";
        switchView("voices");
        setTimeout(() => document.getElementById("motif-" + jumpMotif.dataset.jumpMotif)?.scrollIntoView({ behavior: "smooth", block: "center" }), 50);
        return;
      }

      const copyBtn = e.target.closest("[data-copy-line]");
      if (copyBtn) {
        const ln = copyBtn.dataset.copyLine;
        const url = `${location.href.split("#")[0]}#L${ln}`;
        navigator.clipboard?.writeText(url).catch(() => {});
        try { history.replaceState(null, "", "#L" + ln); } catch {}
        showToast(`Copied link to line ${ln}`);
        return;
      }

      const atlasBtn = e.target.closest("[data-atlas-map]");
      if (atlasBtn) {
        atlasMap = atlasBtn.dataset.atlasMap;
        const first = getAtlasPresetPlaces(atlasMap)[0] || ED.places[0];
        if (first) activePlaceId = first.id;
        renderAtlasInspector();
        fitAtlasPreset(atlasMap, true);
        return;
      }
      const placeEl = e.target.closest("[data-place-id]");
      if (placeEl) {
        focusPlaceOnMap(placeEl.dataset.placeId, true);
        return;
      }

      const srcCat = e.target.closest("[data-source-cat]");
      if (srcCat) {
        sourceFilter = srcCat.dataset.sourceCat;
        renderSourcesView();
        return;
      }

      const vSub = e.target.closest("[data-voices-sub]");
      if (vSub) {
        voicesSubtab = vSub.dataset.voicesSub;
        renderVoicesView();
        return;
      }
    });

    document.addEventListener("keydown", (e) => {
      if ((e.key === "Enter" || e.key === " ") && e.target.matches(".ann-span, .map-pin")) {
        e.preventDefault();
        e.target.click();
        return;
      }
      const tag = (e.target.tagName || "").toLowerCase();
      const inInput = tag === "input" || tag === "textarea" || e.target.isContentEditable;

      if (e.key === "Escape") {
        if (!document.getElementById("search-backdrop").hidden) closeSearch();
        else if (!refMenu.hidden) setRefMenuOpen(false);
        else if (!optDrawer.hidden) toggleOptions(false);
        else if (!document.getElementById("contents-drawer").hidden) setContentsOpen(false);
        else if (railOpen) closeRail();
        return;
      }
      if (inInput || e.metaKey || e.ctrlKey || e.altKey) return;

      if (e.key === "/") {
        e.preventDefault();
        openSearch();
      } else if (e.key === "c" || e.key === "C") {
        setContentsOpen(document.getElementById("contents-drawer").hidden);
      } else if (e.key === "l" || e.key === "L") {
        const modes = ["gloss", "interlinear", "english"];
        const labels = { gloss: "Foreign languages: In margin", interlinear: "Foreign languages: Beneath", english: "Foreign languages: In place" };
        prefs.langmode = modes[(modes.indexOf(prefs.langmode) + 1) % modes.length];
        savePrefs();
        applyPrefs();
        showToast(labels[prefs.langmode]);
      } else if (e.key === "o" || e.key === "O") {
        toggleOptions();
      } else if (e.key === "[") {
        stepAnnotation(-1);
      } else if (e.key === "]") {
        stepAnnotation(1);
      }
    });

    let ticking = false;
    window.addEventListener("scroll", () => {
      if (!ticking) {
        requestAnimationFrame(() => { updateScrollUi(); ticking = false; });
        ticking = true;
      }
    }, { passive: true });
  }

  function handleInitialHash() {
    const h = (location.hash || "").replace(/^#/, "");
    if (!h || h === "poem") return;
    if (["notes", "atlas", "sources", "voices", "about"].includes(h)) {
      switchView(h, false);
      return;
    }
    const lm = h.match(/^L(\d+)$/i);
    if (lm) setTimeout(() => selectLine(Number(lm[1]), true), 80);
  }

  applyPrefs();
  renderSceneRail();
  renderPoem();
  renderEliotNotesView();
  renderAboutView();
  renderRail();
  bindEvents();
  updateScrollUi();
  handleInitialHash();
})();
