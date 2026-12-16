# -*- coding: utf-8 -*-
"""
Builds data/edition.json and assets/edition-data.js from:
  - 1922 public-domain text of T. S. Eliot's The Waste Land & 1922 Notes
  - CC BY-SA 4.0 editorial annotations from wasteland.windingway.org
  - Scholarly enrichment layer (data/scholarly_enrichment.py)

Run: py data/build_data.py
"""

import html as htmllib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "data"))

from scholarly_enrichment import (
    ELIOT_NOTE_TRANSLATIONS,
    EXTRA_ANNOTATIONS,
    FOREIGN_SPANS,
    MOTIFS,
    MOVEMENTS,
    PLACES,
    SCENES,
    SOURCES_CONCORDANCE,
    TAROT_CARDS,
    WW_ENRICHMENTS,
)


def slugify_ww(path: str) -> str:
    return "ww-" + re.sub(r"[^a-z0-9]+", "-", path.strip("/").lower()).strip("-")


def clean_ww_context_html(body_html: str) -> str:
    """Extract only the Context / Supplementary prose from a Winding Way note page and fix broken tags."""
    # Find <h3>Context</h3> or anything after Eliot's Note
    m = re.search(r"<h3>\s*Context\s*</h3>(.*)", body_html, re.S | re.I)
    if m:
        ctx = m.group(1).strip()
    else:
        # Remove leading <h3>Lines...</h3> + <div class="cite">...</div> and Eliot's Note if present
        ctx = re.sub(r"<h3>.*?</h3>\s*<div class=\"cite\">.*?</div>", "", body_html, flags=re.S | re.I).strip()
    # Fix stray/orphan </a> tags where Winding Way forgot opening <a>
    # First protect valid <a ...>...</a>
    protected = []

    def protect_a(match):
        protected.append(match.group(0))
        return f"__LINK_{len(protected)-1}__"

    ctx = re.sub(r"<a\s+[^>]+>.*?</a>", protect_a, ctx, flags=re.S | re.I)
    # Remove any remaining stray </a>
    ctx = re.sub(r"</a\s*>", "", ctx, flags=re.I)

    # Restore valid links, converting internal Winding Way links to in-app line jumps
    def restore_a(match):
        idx = int(match.group(1))
        tag = protected[idx]
        # Internal link to /poem#123 or /123/slug
        im = re.search(r'href="/(?:poem#)?(\d+)(?:/[^"]*)?"', tag)
        if im:
            ln = im.group(1)
            inner = re.sub(r"^<a[^>]+>|</a>$", "", tag, flags=re.S | re.I)
            return f'<button type="button" class="inline-jump" data-jump-line="{ln}">{inner}</button>'
        # Internal link to /endnotes#...
        em = re.search(r'href="/endnotes(?:#(\d+))?"', tag)
        if em:
            inner = re.sub(r"^<a[^>]+>|</a>$", "", tag, flags=re.S | re.I)
            ln = em.group(1) or ""
            return f'<button type="button" class="inline-jump" data-jump-view="notes" data-jump-line="{ln}">{inner}</button>'
        # External link: ensure safe rel & target
        if 'href="http' in tag:
            tag = re.sub(r'\s+target="[^"]*"', "", tag)
            tag = tag.replace("<a ", '<a target="_blank" rel="noopener noreferrer" ', 1)
            return tag
        # Any other relative windingway link -> absolute link
        tag = re.sub(r'href="(/[^"]*)"', r'href="https://wasteland.windingway.org\1" target="_blank" rel="noopener noreferrer"', tag)
        return tag

    ctx = re.sub(r"__LINK_(\d+)__", restore_a, ctx)

    # Strip broken/external Google Maps iframe blocks from Winding Way place notes
    ctx = re.sub(r"<h3>\s*Location\s*</h3>.*?View full map on Google Maps</a>.*?(?=<h3|<p|$)", "", ctx, flags=re.S | re.I)
    ctx = re.sub(r"<iframe[^>]*>.*?</iframe>", "", ctx, flags=re.S | re.I)
    ctx = re.sub(r"<small>.*?View full map on Google Maps.*?</small>", "", ctx, flags=re.S | re.I)
    ctx = re.sub(r"<a[^>]*>\s*View full map on Google Maps\s*</a>", "", ctx, flags=re.S | re.I)
    ctx = re.sub(r"<h3>\s*Location\s*</h3>", "", ctx, flags=re.S | re.I)
    ctx = re.sub(r"<br\s*/?>\s*$", "", ctx.strip(), flags=re.I)

    # Fix a couple of known typos in Winding Way text
    ctx = ctx.replace("quotes form ", "quotes from ")
    ctx = ctx.replace("<p><p>", "<p>")
    # Ensure <div class="cite"> becomes <blockquote class="ww-cite">
    ctx = re.sub(r'<div class="cite">', '<blockquote class="ww-cite">', ctx)
    ctx = ctx.replace("</div>", "</blockquote>")
    # Clean stray empty paragraphs
    ctx = re.sub(r"<p>\s*</p>", "", ctx)
    # Normalize unclosed <p> before <blockquote> or <p>
    ctx = re.sub(r"(<p>[^<]*(?:<(?!/?p|blockquote)[^>]*>[^<]*)*)(?=<p>|<blockquote)", r"\1</p>", ctx)
    # Balance trailing <p>
    if ctx.count("<p>") > ctx.count("</p>"):
        ctx += "</p>"
    return ctx.strip()


def clean_eliot_note_html(raw_html: str) -> str:
    """Clean Eliot's 1922 endnote HTML: strip broken/external book links into clean italic titles or safe links."""
    s = raw_html.strip()
    # Convert internal /poem# or /NN/ links into inline jump buttons
    def repl_link(m):
        href = m.group(1)
        inner = m.group(2)
        lm = re.match(r"^/(?:poem#)?(\d+)", href)
        if lm:
            return f'<button type="button" class="inline-jump" data-jump-line="{lm.group(1)}">{inner}</button>'
        if href.startswith("http"):
            return f'<a href="{href}" target="_blank" rel="noopener noreferrer">{inner}</a>'
        return inner

    s = re.sub(r'<a\s+href="([^"]+)"[^>]*>(.*?)</a>', repl_link, s, flags=re.S | re.I)
    s = re.sub(r"</a\s*>", "", s, flags=re.I)
    s = re.sub(r'<div class="cite">', '<blockquote class="eliot-cite">', s)
    s = s.replace("</div>", "</blockquote>")
    s = re.sub(r"<p class=\"cf\">", '<p class="eliot-cf">', s)
    s = re.sub(r"</p>\s*$", "", s).strip()
    return s


def typographize(text: str) -> str:
    """Convert straight ASCII apostrophes in poetic text to typographic curly apostrophes without touching HTML tags."""
    parts = re.split(r"(<[^>]+>)", text)
    out = []
    for p in parts:
        if p.startswith("<"):
            out.append(p)
        else:
            out.append(p.replace("'", "’"))
    return "".join(out)


def main():
    with open(os.path.join(ROOT, "_research", "poem_extracted.json"), "r", encoding="utf-8") as f:
        poem_raw = json.load(f)
    with open(os.path.join(ROOT, "_research", "ww_parsed.json"), "r", encoding="utf-8") as f:
        ww_parsed = json.load(f)
    with open(os.path.join(ROOT, "_research", "eliot_notes_parsed.json"), "r", encoding="utf-8") as f:
        eliot_raw = json.load(f)

    # 1. Build Eliot's 1922 Notes dictionary
    eliot_notes = {}
    eliot_notes_order = []
    for item in eliot_raw:
        key = item["key"]
        section = item["section"]
        html_clean = clean_eliot_note_html(item["html"])
        # Distinguish general headnote, Part V headnote, and 366-376 note
        if key == "headnote" and "What the Thunder" in section:
            if html_clean.startswith("366-376.") or "366-376" in html_clean[:20]:
                key = "366"
                html_clean = re.sub(r"^366-376\.\s*", "", html_clean)
                line_num = 366
                label = "Lines 366–376"
            else:
                key = "part5"
                line_num = 322
                label = "Part V Headnote"
        elif key == "headnote":
            line_num = 0
            label = "General Note (1922)"
        else:
            line_num = int(key)
            label = f"Line {line_num}"

        note_obj = {
            "key": key,
            "line": line_num,
            "label": label,
            "section": section,
            "html": html_clean,
            "translation": ELIOT_NOTE_TRANSLATIONS.get(key),
        }
        eliot_notes[key] = note_obj
        eliot_notes_order.append(key)

    # 2. Scan poem to map Winding Way href -> line range and exact quote
    ww_line_ranges = {}
    for item in poem_raw:
        anchor = item["anchor"]
        ln = int(anchor) if anchor.isdigit() else 0
        for href in item["ann_hrefs"]:
            if href not in ww_line_ranges:
                ww_line_ranges[href] = {"start": ln, "end": ln, "anchors": [anchor], "part": item["part"]}
            else:
                if ln > 0:
                    if ww_line_ranges[href]["start"] == 0 or ln < ww_line_ranges[href]["start"]:
                        ww_line_ranges[href]["start"] = ln
                    if ln > ww_line_ranges[href]["end"]:
                        ww_line_ranges[href]["end"] = ln
                if anchor not in ww_line_ranges[href]["anchors"]:
                    ww_line_ranges[href]["anchors"].append(anchor)

    # 3. Build unified Annotations dictionary (86 Winding Way + 15 Extra Scholarly = 101!)
    annotations = {}
    ww_path_to_id = {}

    for path, ww in ww_parsed.items():
        aid = slugify_ww(path)
        ww_path_to_id[path] = aid
        lr = ww_line_ranges.get(path, {"start": 0, "end": 0, "anchors": [], "part": 0})
        enr = WW_ENRICHMENTS.get(path, {})

        # Match Eliot note key if line falls on an Eliot note
        eliot_key = None
        if path == "/title/the-waste-land-and-the-fisher-king":
            eliot_key = "headnote"
        elif path == "/part5/what-the-thunder-said":
            eliot_key = "part5"
        else:
            # Check path leading number
            pm = re.match(r"^/(\d+)[a-z]?/", path)
            if pm and pm.group(1) in eliot_notes:
                eliot_key = pm.group(1)
            else:
                for ln in range(lr["start"], lr["end"] + 1):
                    if str(ln) in eliot_notes:
                        eliot_key = str(ln)
                        break

        # Detect category automatically if not overridden
        cat = enr.get("category")
        if not cat:
            h_low = ww["heading"].lower()
            if any(w in path for w in ["street", "hotel", "greenwich", "isle-of-dogs", "highbury", "moorgate", "margate", "smyrna", "bradford", "thebes", "jerusalem", "athens", "alexandria", "vienna", "ganga", "himavant", "hofgarten", "starnbergersee", "leman", "magnus-martyr"]):
                cat = "place"
            elif any(w in path for w in ["bin-gar", "frisch", "oed-und", "hypocrite", "voix-denfants", "poi-sascose", "quando-fiam", "prince-daquitaine", "shantih", "il-miglior", "nam-sibyllam"]):
                cat = "language"
            else:
                cat = "allusion"

        # Find matching foreign translations if any span falls in this line range
        foreign_entries = []
        for fs in FOREIGN_SPANS:
            if fs["anchor"] in lr["anchors"]:
                foreign_entries.append({
                    "lang": fs["lang"],
                    "lang_name": fs["lang_name"],
                    "original": fs["exact"],
                    "translation": fs["translation"],
                })

        ww_ctx = clean_ww_context_html(ww["body_html"])
        # If cleaning stripped an iframe-only Winding Way page down to empty text, set None
        if not re.sub(r"<[^>]+>", "", ww_ctx).strip():
            ww_ctx = None

        # Match to offline Literary Atlas pin if this annotation is a place
        matched_place = None
        for pl in PLACES:
            if lr["start"] > 0 and lr["start"] in pl["lines"]:
                # Match by name keyword or exact line match for place notes
                if cat == "place" or any(tok in path for tok in pl["id"].replace("loc-", "").split("-") if len(tok) > 3):
                    matched_place = pl
                    break

        commentary_text = enr.get("commentary")
        if not commentary_text and not ww_ctx and matched_place:
            commentary_text = matched_place["desc"]

        annotations[aid] = {
            "id": aid,
            "title": ww["heading"],
            "line_start": lr["start"],
            "line_end": lr["end"],
            "anchors": lr["anchors"],
            "part": lr["part"] if lr["part"] else (5 if "part5" in path else 0),
            "category": cat,
            "eliot_note_key": eliot_key,
            "translations": foreign_entries,
            "winding_way_html": ww_ctx,
            "winding_way_url": ww["url"] if ww_ctx else None,
            "commentary": commentary_text,
            "primary_source": enr.get("primary_source"),
            "pound_note": enr.get("pound_note"),
            "place_id": matched_place["id"] if matched_place else None,
            "place_map": matched_place["map"] if matched_place else None,
            "motifs": enr.get("motifs", []),
            "cross_refs": enr.get("cross_refs", []),
            "provenance": (["winding-way"] if ww_ctx else []) + (["eliot-1922"] if eliot_key else []) + (["editorial"] if commentary_text or enr.get("primary_source") or enr.get("pound_note") else []),
        }

    # Add our 15 brand-new scholarly annotations covering every gap!
    extra_by_line = {}
    for ex in EXTRA_ANNOTATIONS:
        aid = ex["id"]
        # Check if any Eliot note sits inside this extra annotation
        eliot_key = None
        for ln in range(ex["line_start"], ex["line_end"] + 1):
            if str(ln) in eliot_notes and str(ln) not in [a["eliot_note_key"] for a in annotations.values()]:
                eliot_key = str(ln)
                break
        annotations[aid] = {
            "id": aid,
            "title": ex["title"],
            "line_start": ex["line_start"],
            "line_end": ex["line_end"],
            "anchors": [str(n) for n in range(ex["line_start"], ex["line_end"] + 1)],
            "part": ex["part"],
            "category": ex["category"],
            "eliot_note_key": eliot_key,
            "translations": [
                {"lang": fs["lang"], "lang_name": fs["lang_name"], "original": fs["exact"], "translation": fs["translation"]}
                for fs in FOREIGN_SPANS
                if fs["anchor"].isdigit() and ex["line_start"] <= int(fs["anchor"]) <= ex["line_end"]
            ],
            "winding_way_html": None,
            "winding_way_url": None,
            "commentary": ex["commentary"],
            "primary_source": ex.get("primary_source"),
            "pound_note": ex.get("pound_note"),
            "motifs": ex.get("motifs", []),
            "cross_refs": ex.get("cross_refs", []),
            "provenance": ["editorial"] + (["eliot-1922"] if eliot_key else []),
        }
        target_anchor = str(ex.get("anchor_line", ex["line_start"]))
        extra_by_line.setdefault(target_anchor, []).append(ex)

    # 4. Build cleaned poem lines with exact typography, annotation spans, and foreign-language spans
    poem_lines = []
    foreign_matched = 0
    extra_matched = 0

    for item in poem_raw:
        anchor = item["anchor"]
        if anchor in ("title", "author"):
            continue
        if anchor.startswith("part"):
            part_num = int(anchor.replace("part", ""))
            poem_lines.append({
                "type": "part_header",
                "anchor": anchor,
                "part": part_num,
                "ann_id": ww_path_to_id.get("/part5/what-the-thunder-said") if part_num == 5 else None,
            })
            continue

        raw = item["raw_html"]

        # Fix canonical epigraph Greek Unicode and line 356 typo
        if anchor == "epigraph":
            ep_id = ww_path_to_id["/epigraph/nam-sibyllam-quidem"]
            raw = (
                f'<a href="/epigraph/nam-sibyllam-quidem">“Nam Sibyllam quidem Cumis ego ipse oculis meis vidi<br />'
                f'in ampulla pendere, et cum illi pueri dicerent: Σίβυλλα τί θέλεις; respondebat illa: ἀποθανεῖν θέλω.”</a>'
            )
        elif anchor == "356":
            raw = raw.replace("pines trees", "pine trees")

        # Extract typography classes from outer <p class="...">
        classes = []
        pm = re.match(r'^<p class="([^"]+)">', raw)
        if pm:
            classes = pm.group(1).split()
        # Strip outer <p ...>, </p>, and wrapper <div id="Wasteland...">
        inner = re.sub(r'^<div[^>]*>|</div>$', "", raw).strip()
        inner = re.sub(r'^<p[^>]*>|</p>$', "", inner).strip()
        # Convert &ldquo; &rdquo; etc. to clean UTF-8
        inner = htmllib.unescape(inner)
        # Preserve non-breaking spaces in Shantih (line 433)
        if anchor == "433":
            inner = re.sub(r"Shantih\s+shantih\s+shantih", "Shantih\u00a0\u00a0\u00a0\u00a0shantih\u00a0\u00a0\u00a0\u00a0shantih", inner)

        # Typographic apostrophes
        inner = typographize(inner)

        # Replace Winding Way <a href="/...">...</a> with interactive <span class="ann-span" ...>
        line_ann_ids = []

        def repl_ww_a(m):
            href = m.group(1)
            txt = m.group(2)
            aid = ww_path_to_id.get(href)
            if aid:
                if aid not in line_ann_ids:
                    line_ann_ids.append(aid)
                return f'<span class="ann-span" role="button" tabindex="0" data-ann="{aid}">{txt}</span>'
            return txt

        inner = re.sub(r'<a\s+href="(/[^"#]+)"[^>]*>(.*?)</a>', repl_ww_a, inner, flags=re.S)

        # Inject our extra scholarly annotations onto anchor lines that don't already have a span on that phrase
        for ex in extra_by_line.get(anchor, []):
            phrase = ex["anchor_text"]
            aid = ex["id"]
            if phrase in inner and f'data-ann="{aid}"' not in inner:
                # Avoid double-wrapping inside an existing ann-span
                if 'class="ann-span"' not in inner:
                    inner = inner.replace(phrase, f'<span class="ann-span ann-editorial" role="button" tabindex="0" data-ann="{aid}">{phrase}</span>', 1)
                    line_ann_ids.append(aid)
                    extra_matched += 1
                else:
                    # Only wrap if phrase appears outside existing spans
                    parts = re.split(r'(<span class="ann-span"[^>]*>.*?</span>)', inner, flags=re.S)
                    replaced = False
                    for idx_p, seg in enumerate(parts):
                        if not seg.startswith('<span class="ann-span"') and phrase in seg:
                            parts[idx_p] = seg.replace(phrase, f'<span class="ann-span ann-editorial" role="button" tabindex="0" data-ann="{aid}">{phrase}</span>', 1)
                            replaced = True
                            break
                    if replaced:
                        inner = "".join(parts)
                        line_ann_ids.append(aid)
                        extra_matched += 1

        # Wrap foreign-language spans for the 3-mode Melancholy switcher
        line_langs = []
        for fs in FOREIGN_SPANS:
            if fs["anchor"] == anchor:
                exact = fs["exact"]
                # Epigraph has <br /> between vidi and in ampulla
                if anchor == "epigraph" and "vidi in ampulla" in exact:
                    exact_in_html = exact.replace("vidi in ampulla", "vidi<br />in ampulla")
                else:
                    exact_in_html = exact
                if exact_in_html in inner:
                    tr_esc = htmllib.escape(fs["translation"], quote=True)
                    ln_esc = htmllib.escape(fs["lang_name"], quote=True)
                    wrapped = (
                        f'<span class="fl" lang="{fs["lang"]}" data-lang="{fs["lang"]}" '
                        f'data-lang-name="{ln_esc}" data-tr="{tr_esc}">'
                        f'<span class="fl-orig">{exact_in_html}</span>'
                        f'<span class="fl-tr-inline" aria-hidden="true">⟨{htmllib.escape(fs["translation"])}⟩</span>'
                        f'<span class="fl-tr-sub"><span class="fl-badge">{fs["lang_name"]}</span> {htmllib.escape(fs["translation"])}</span>'
                        f"</span>"
                    )
                    inner = inner.replace(exact_in_html, wrapped, 1)
                    foreign_matched += 1
                    if fs["lang"] not in line_langs:
                        line_langs.append(fs["lang"])
                else:
                    print(f"WARNING: Foreign span did not match on anchor {anchor}: {exact_in_html!r}")

        # Find Eliot note key for this line
        eliot_key = anchor if anchor in eliot_notes else None
        if anchor == "366":
            eliot_key = "366"

        # Find which scene this line belongs to
        scene_id = None
        if anchor.isdigit():
            ln_int = int(anchor)
            for sc in SCENES:
                if sc["line_start"] <= ln_int <= sc["line_end"]:
                    scene_id = sc["id"]
                    break

        # Plain text for fast search index
        plain = re.sub(r'<span class="fl-tr-(?:inline|sub)"[^>]*>.*?</span>', "", inner, flags=re.S)
        plain = htmllib.unescape(re.sub(r"<[^>]+>", " ", plain))
        plain = re.sub(r"\s+", " ", plain).strip()

        poem_lines.append({
            "type": "epigraph" if anchor == "epigraph" else ("dedication" if anchor == "dedication" else "line"),
            "anchor": anchor,
            "line": int(anchor) if anchor.isdigit() else 0,
            "part": item["part"],
            "scene": scene_id,
            "classes": classes,
            "html": inner,
            "plain": plain,
            "ann_ids": line_ann_ids,
            "eliot_note_key": eliot_key,
            "langs": line_langs,
        })

    # Verify every line inside a multi-line extra annotation gets a fallback annotation pointer
    for ex in EXTRA_ANNOTATIONS:
        for pl in poem_lines:
            if pl["type"] == "line" and ex["line_start"] <= pl["line"] <= ex["line_end"]:
                if not pl["ann_ids"]:
                    pl["fallback_ann_id"] = ex["id"]

    # Sort annotations in reading order
    sorted_ann_ids = sorted(
        annotations.keys(),
        key=lambda k: (
            0 if annotations[k]["line_start"] == 0 else 1,
            annotations[k]["line_start"],
            annotations[k]["line_end"],
            k,
        ),
    )

    edition = {
        "meta": {
            "title": "The Waste Land",
            "subtitle": "An Annotated Reader",
            "author": "T. S. Eliot",
            "year": 1922,
            "lines_count": sum(1 for x in poem_lines if x["type"] == "line"),
            "annotations_count": len(annotations),
            "eliot_notes_count": len(eliot_notes),
            "foreign_spans_count": foreign_matched,
        },
        "movements": MOVEMENTS,
        "scenes": SCENES,
        "lines": poem_lines,
        "annotations": annotations,
        "annotation_order": sorted_ann_ids,
        "eliot_notes": eliot_notes,
        "eliot_notes_order": eliot_notes_order,
        "sources": SOURCES_CONCORDANCE,
        "places": PLACES,
        "tarot": TAROT_CARDS,
        "motifs": MOTIFS,
    }

    # Verification assertions
    assert edition["meta"]["lines_count"] == 433, f"Expected 433 lines, got {edition['meta']['lines_count']}"
    assert foreign_matched == len(FOREIGN_SPANS), f"Matched {foreign_matched}/{len(FOREIGN_SPANS)} foreign spans"
    assert extra_matched == len(EXTRA_ANNOTATIONS), f"Matched {extra_matched}/{len(EXTRA_ANNOTATIONS)} extra annotations"

    json_path = os.path.join(ROOT, "data", "edition.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(edition, f, ensure_ascii=False, indent=2)

    js_path = os.path.join(ROOT, "assets", "edition-data.js")
    with open(js_path, "w", encoding="utf-8") as f:
        f.write("/* Pre-bundled edition data for offline file:// and static hosting. Generated by data/build_data.py */\n")
        f.write("window.WASTELAND_EDITION = ")
        json.dump(edition, f, ensure_ascii=False, separators=(",", ":"))
        f.write(";\n")

    print(f"SUCCESS!")
    print(f"  Lines verified:       {edition['meta']['lines_count']} (1..433)")
    print(f"  Annotations built:    {edition['meta']['annotations_count']} (86 Winding Way CC BY-SA + {extra_matched} expanded)")
    print(f"  Eliot 1922 Notes:     {edition['meta']['eliot_notes_count']} ({len(ELIOT_NOTE_TRANSLATIONS)} with foreign quote translations)")
    print(f"  Foreign spans tagged: {foreign_matched}/{len(FOREIGN_SPANS)} across 6 non-English languages")
    print(f"  Wrote: data/edition.json ({os.path.getsize(json_path):,} bytes)")
    print(f"  Wrote: assets/edition-data.js ({os.path.getsize(js_path):,} bytes)")


if __name__ == "__main__":
    main()
