# -*- coding: utf-8 -*-
"""
Scholarly enrichment layer for The Waste Land Annotated Reader.
Adds:
  - Movement headnotes & 19 scene/voice divisions (John H. Boyer style)
  - Foreign-language spans & English translations (Melancholy Reader 3-mode switcher)
  - Translations of foreign quotations inside T. S. Eliot's 1922 Notes
  - Expanded commentary, primary source parallels, and Ezra Pound 1922 MS notes
    (both deepening Winding Way's 86 CC BY-SA annotations and filling every gap)
  - Offline SVG Literary Atlas coordinates (14 London + 11 World sites)
  - Madame Sosostris's Tarot Deck & recurring motif/source indexes
"""

MOVEMENTS = [
    {
        "id": "part1",
        "numeral": "I",
        "title": "The Burial of the Dead",
        "line_start": 1,
        "line_end": 76,
        "summary": (
            "Named after the Anglican funeral service in the Book of Common Prayer, the opening movement "
            "establishes a winter-bound world that dreads rebirth. Its voices shift rapidly: a European aristocrat "
            "remembering pre-war sledding, a desert prophet quoting Ezekiel, an ecstatic paralysis in a hyacinth "
            "garden, a charlatan fortune-teller dealing an altered Tarot pack, and a spectral London commute "
            "echoing Dante's Limbo and Baudelaire's Paris."
        ),
    },
    {
        "id": "part2",
        "numeral": "II",
        "title": "A Game of Chess",
        "line_start": 77,
        "line_end": 172,
        "summary": (
            "Named after two plays by Thomas Middleton—where a game of chess distracts a mother while her "
            "daughter-in-law is seduced—this movement contrasts two suffocating portraits of modern marriage and "
            "erotic exhaustion. First comes an opulent, claustrophobic dressing-room choked with perfume and "
            "nervous dread; then a working-class London pub at closing time, where gossip about Lil's wrecked "
            "health collides with Ophelia's mad farewell in Hamlet."
        ),
    },
    {
        "id": "part3",
        "numeral": "III",
        "title": "The Fire Sermon",
        "line_start": 173,
        "line_end": 311,
        "summary": (
            "The longest movement takes its title from the Buddha's discourse declaring that all senses are "
            "burning with the fires of desire, hatred, and delusion. Along an autumn Thames stripped of Renaissance "
            "splendour, the blind prophet Tiresias watches a numb sexual encounter between a typist and a clerk; "
            "three Thames-daughters sing of ruined seductions from Highbury to Margate; and St. Augustine's "
            "Carthage merges with the Buddha's fire."
        ),
    },
    {
        "id": "part4",
        "numeral": "IV",
        "title": "Death by Water",
        "line_start": 312,
        "line_end": 321,
        "summary": (
            "A stark ten-line lyric—the briefest movement in the poem, stripped down by Ezra Pound from a "
            "much longer shipwreck narrative. It fulfills Madame Sosostris's prophecy ('Fear death by water') "
            "through Phlebas the Phoenician, whose bones are picked clean by an undersea current as he passes "
            "backward through the stages of his life."
        ),
    },
    {
        "id": "part5",
        "numeral": "V",
        "title": "What the Thunder Said",
        "line_start": 322,
        "line_end": 433,
        "summary": (
            "After the arrest in Gethsemane, pilgrims trudge through waterless mountains hallucinating a "
            "phantom companion (merging the Road to Emmaus with Shackleton's Antarctic expedition) as Europe's "
            "great cities crack and fall. At the empty Chapel Perilous, a cock crows and rain breaks over the "
            "Ganges. The thunder utters a single Sanskrit syllable—DA—interpreted three ways (Give, Sympathize, "
            "Control), before the Fisher King shores a collage of literary fragments against his ruins."
        ),
    },
]

SCENES = [
    {"id": "s1",  "part": 1, "line_start": 1,   "line_end": 18,  "title": "April & the Hofgarten", "voice": "Composite narrator → Marie (Countess Marie Larisch)", "setting": "Winter earth; Munich & Starnbergersee"},
    {"id": "s2",  "part": 1, "line_start": 19,  "line_end": 30,  "title": "The Red Rock", "voice": "Desert Prophet (Ezekiel)", "setting": "Arid stony wasteland"},
    {"id": "s3",  "part": 1, "line_start": 31,  "line_end": 42,  "title": "The Hyacinth Garden", "voice": "Wagner's Sailor → Silent Lover", "setting": "A garden in rain; an empty sea"},
    {"id": "s4",  "part": 1, "line_start": 43,  "line_end": 59,  "title": "Madame Sosostris & the Tarot", "voice": "Madame Sosostris, Clairvoyante", "setting": "Fortune-teller's parlour"},
    {"id": "s5",  "part": 1, "line_start": 60,  "line_end": 76,  "title": "Unreal City & Stetson", "voice": "City Commuter / Witness", "setting": "London Bridge & King William Street at 9 a.m."},
    {"id": "s6",  "part": 2, "line_start": 77,  "line_end": 110, "title": "The Burnished Throne & Philomel", "voice": "Observing Narrator", "setting": "Opulent perfume-heavy boudoir"},
    {"id": "s7",  "part": 2, "line_start": 111, "line_end": 138, "title": "Bad Nerves & Silence", "voice": "Anxious Woman & Silent Partner", "setting": "Drawing-room at night"},
    {"id": "s8",  "part": 2, "line_start": 139, "line_end": 172, "title": "Closing Time: Lil & Albert", "voice": "Pub Narrator, Bartender & Ophelia", "setting": "London public house at closing time"},
    {"id": "s9",  "part": 3, "line_start": 173, "line_end": 206, "title": "Sweet Thames & Waters of Leman", "voice": "Fisher-Speaker / Modern Witness", "setting": "Autumn Thames; Lake Geneva; canal behind the gashouse"},
    {"id": "s10", "part": 3, "line_start": 207, "line_end": 214, "title": "Mr. Eugenides of Smyrna", "voice": "City Wanderer & Smyrna Merchant", "setting": "Foggy City of London; Cannon Street Hotel"},
    {"id": "s11", "part": 3, "line_start": 215, "line_end": 256, "title": "Tiresias, the Typist & the Clerk", "voice": "Tiresias (Blind Prophet)", "setting": "Typist's small London flat at the violet hour"},
    {"id": "s12", "part": 3, "line_start": 257, "line_end": 278, "title": "Lower Thames & St. Magnus Martyr", "voice": "Wanderer & the Thames-Daughters", "setting": "Queen Victoria Street, Lower Thames Street, Isle of Dogs"},
    {"id": "s13", "part": 3, "line_start": 279, "line_end": 306, "title": "Elizabeth, Leicester & Three Maidens", "voice": "The Three Thames-Daughters", "setting": "Royal barge; Richmond, Kew, Moorgate, Margate Sands"},
    {"id": "s14", "part": 3, "line_start": 307, "line_end": 311, "title": "Carthage & Burning", "voice": "St. Augustine & the Buddha", "setting": "Spiritual conflagration"},
    {"id": "s15", "part": 4, "line_start": 312, "line_end": 321, "title": "Phlebas the Phoenician", "voice": "Elegiac Narrator", "setting": "Deep undersea whirlpool"},
    {"id": "s16", "part": 5, "line_start": 322, "line_end": 358, "title": "Gethsemane & the Waterless Rock", "voice": "Pilgrim in the Dry Mountains", "setting": "Stony desert mountains without water"},
    {"id": "s17", "part": 5, "line_start": 359, "line_end": 376, "title": "The Third Companion & Falling Towers", "voice": "Hallucinating Traveller", "setting": "White road; cracked Eastern plains; falling cities"},
    {"id": "s18", "part": 5, "line_start": 377, "line_end": 394, "title": "Chapel Perilous & the Damp Gust", "voice": "Grail Questor", "setting": "Ruined mountain chapel at moonlit night"},
    {"id": "s19", "part": 5, "line_start": 395, "line_end": 433, "title": "What the Thunder Said & Shored Fragments", "voice": "The Thunder (Prajapati) → Fisher King", "setting": "Ganga & Himavant → arid shore beside London Bridge"},
]

# Foreign-language spans inside the poem itself, powering Melancholy Reader's 3-mode switcher
# Modes: gloss (In margin), interlinear (Beneath), english (In place)
FOREIGN_SPANS = [
    {
        "anchor": "epigraph",
        "exact": "Nam Sibyllam quidem Cumis ego ipse oculis meis vidi in ampulla pendere, et cum illi pueri dicerent:",
        "lang": "la",
        "lang_name": "Latin",
        "translation": "For I myself saw the Sibyl at Cumae with my own eyes hanging in a jar, and when the boys said to her:",
    },
    {
        "anchor": "epigraph",
        "exact": "Σίβυλλα τί θέλεις;",
        "lang": "grc",
        "lang_name": "Ancient Greek",
        "translation": "Sibyl, what do you want?",
    },
    {
        "anchor": "epigraph",
        "exact": "respondebat illa:",
        "lang": "la",
        "lang_name": "Latin",
        "translation": "she answered:",
    },
    {
        "anchor": "epigraph",
        "exact": "ἀποθανεῖν θέλω.",
        "lang": "grc",
        "lang_name": "Ancient Greek",
        "translation": "I want to die.",
    },
    {
        "anchor": "dedication",
        "exact": "il miglior fabbro",
        "lang": "it",
        "lang_name": "Italian",
        "translation": "the better craftsman",
    },
    {
        "anchor": "12",
        "exact": "Bin gar keine Russin, stamm’ aus Litauen, echt deutsch.",
        "lang": "de",
        "lang_name": "German",
        "translation": "I am not Russian at all; I come from Lithuania, true German.",
    },
    {
        "anchor": "31",
        "exact": "Frisch weht der Wind",
        "lang": "de",
        "lang_name": "German",
        "translation": "Fresh blows the wind",
    },
    {
        "anchor": "32",
        "exact": "Der Heimat zu,",
        "lang": "de",
        "lang_name": "German",
        "translation": "Toward home,",
    },
    {
        "anchor": "33",
        "exact": "Mein Irisch Kind",
        "lang": "de",
        "lang_name": "German",
        "translation": "My Irish child,",
    },
    {
        "anchor": "34",
        "exact": "Wo weilest du?",
        "lang": "de",
        "lang_name": "German",
        "translation": "Where are you lingering?",
    },
    {
        "anchor": "42",
        "exact": "Oed’ und leer das Meer.",
        "lang": "de",
        "lang_name": "German",
        "translation": "Desolate and empty the sea.",
    },
    {
        "anchor": "76",
        "exact": "hypocrite lecteur!—mon semblable,—mon frère!",
        "lang": "fr",
        "lang_name": "French",
        "translation": "hypocrite reader!—my likeness,—my brother!",
    },
    {
        "anchor": "92",
        "exact": "laquearia",
        "lang": "la",
        "lang_name": "Latin",
        "translation": "coffered gilded ceilings",
    },
    {
        "anchor": "202",
        "exact": "Et O ces voix d’enfants, chantant dans la coupole!",
        "lang": "fr",
        "lang_name": "French",
        "translation": "And oh, those children’s voices singing in the dome!",
    },
    {
        "anchor": "392",
        "exact": "Co co rico co co rico",
        "lang": "fr",
        "lang_name": "French",
        "translation": "Cock-a-doodle-doo, cock-a-doodle-doo",
    },
    {
        "anchor": "401",
        "exact": "Datta",
        "lang": "sa",
        "lang_name": "Sanskrit",
        "translation": "Give",
    },
    {
        "anchor": "411",
        "exact": "Dayadhvam",
        "lang": "sa",
        "lang_name": "Sanskrit",
        "translation": "Sympathize",
    },
    {
        "anchor": "418",
        "exact": "Damyata",
        "lang": "sa",
        "lang_name": "Sanskrit",
        "translation": "Control",
    },
    {
        "anchor": "427",
        "exact": "Poi s’ascose nel foco che gli affina",
        "lang": "it",
        "lang_name": "Italian",
        "translation": "Then he hid himself in the fire that refines them",
    },
    {
        "anchor": "428",
        "exact": "Quando fiam uti chelidon",
        "lang": "la",
        "lang_name": "Latin",
        "translation": "When shall I become like the swallow",
    },
    {
        "anchor": "429",
        "exact": "Le Prince d’Aquitaine à la tour abolie",
        "lang": "fr",
        "lang_name": "French",
        "translation": "The Prince of Aquitaine at the ruined tower",
    },
    {
        "anchor": "432",
        "exact": "Datta. Dayadhvam. Damyata.",
        "lang": "sa",
        "lang_name": "Sanskrit",
        "translation": "Give. Sympathize. Control.",
    },
    {
        "anchor": "433",
        "exact": "Shantih\u00a0\u00a0\u00a0\u00a0shantih\u00a0\u00a0\u00a0\u00a0shantih",
        "lang": "sa",
        "lang_name": "Sanskrit",
        "translation": "Peace, peace, peace (the Peace which passeth understanding)",
    },
]

# Translations of foreign quotations that T. S. Eliot left untranslated in his own 1922 Notes
ELIOT_NOTE_TRANSLATIONS = {
    "60": {
        "lang": "French (Baudelaire, 'Les Sept Vieillards')",
        "text": "“Swarming city, city full of dreams, / Where the ghost in broad daylight accosts the passer-by.”",
    },
    "63": {
        "lang": "Italian (Dante, Inferno III, 55–57)",
        "text": "“…so long a train / of people, that I would never have believed / that death had undone so many.”",
    },
    "64": {
        "lang": "Italian (Dante, Inferno IV, 25–27)",
        "text": "“Here, so far as could be heard, / there was no lamentation other than sighs, / which caused the eternal air to tremble.”",
    },
    "92": {
        "lang": "Latin (Virgil, Aeneid I, 726–727)",
        "text": "“Lit lamps hang from the gilded coffered ceilings, and blazing torches vanquish the night.”",
    },
    "218": {
        "lang": "Latin (Ovid, Metamorphoses III, 320–338)",
        "text": (
            "“…Jove, relaxed with nectar, joked with Juno: ‘Surely your pleasure is greater than that which falls "
            "to males.’ She denied it; they decided to ask the opinion of learned Tiresias, who knew love from both "
            "sides. For once in a green wood he had struck two huge serpents coupling with his staff, and—wondrous "
            "to tell—turned from a man into a woman for seven autumns. In the eighth he saw the same snakes again "
            "and said: ‘If striking you has such power to change one’s sex, I will strike you now again.’ Striking "
            "them, his former shape and native manhood returned. Chosen therefore as umpire in their playful dispute, "
            "he confirmed Jove’s words. Saturnia [Juno] took it more gravely than was right and condemned the judge’s "
            "eyes to eternal night; but the almighty father—since no god may undo another god’s act—gave him "
            "knowledge of the future to lighten his penalty.”"
        ),
    },
    "293": {
        "lang": "Italian (Dante, Purgatorio V, 133–136)",
        "text": (
            "“‘Remember me, who am La Pia: / Siena made me, Maremma unmade me: / he knows it who, first "
            "plighting troth, / had wedded me with his gem.’”"
        ),
    },
    "366": {
        "lang": "German (Hermann Hesse, Blick ins Chaos)",
        "text": (
            "“Already half of Europe, already at least half of Eastern Europe, is on the road to chaos, "
            "reeling drunkenly in sacred madness along the abyss and singing as it goes, singing drunkenly "
            "and hymn-like as Dmitri Karamazov sang. The offended bourgeois laughs at these songs; the saint "
            "and the seer hear them with tears.”"
        ),
    },
    "411": {
        "lang": "Italian (Dante, Inferno XXXIII, 46–47)",
        "text": "“…and below I heard the door of the horrible tower being nailed shut.”",
    },
    "427": {
        "lang": "Provençal & Italian (Dante, Purgatorio XXVI, 145–148)",
        "text": (
            "“‘Now I pray you, by that Goodness / which guides you to the summit of the stair, / be mindful in "
            "due time of my pain.’ / Then he hid himself in the fire that refines them.”"
        ),
    },
}

# Primary source parallels & Ezra Pound MS notes & expanded commentary keyed by Winding Way path
# (Enriches Winding Way's 86 notes with parallel primary texts, Pound draft history, and cross-refs!)
WW_ENRICHMENTS = {
    "/title/the-waste-land-and-the-fisher-king": {
        "category": "myth",
        "motifs": ["grail", "drought", "water"],
        "cross_refs": [{"line": 46, "label": "Man with Three Staves (l. 51)"}, {"line": 189, "label": "Fishing in the dull canal (l. 189)"}, {"line": 424, "label": "Fishing on the shore (l. 424)"}],
        "pound_note": "Eliot’s working title for Parts I and II was “He Do the Police in Different Voices,” a line from Dickens’s Our Mutual Friend about Sloppy reading the newspaper aloud in character. The final title points straight to the Grail legend’s blighted kingdom.",
        "primary_source": {
            "author": "Jessie L. Weston",
            "work": "From Ritual to Romance (1920)",
            "citation": "Ch. IX, ‘The Fisher King’",
            "original": "The task of the hero is to restore to health and youth the maimed King, on whose vitality the fertility of the land directly depends.",
            "translation": None,
        },
    },
    "/epigraph/nam-sibyllam-quidem": {
        "category": "language",
        "motifs": ["drought", "voices"],
        "cross_refs": [{"line": 43, "label": "Madame Sosostris (l. 43)"}, {"line": 218, "label": "Tiresias (l. 218)"}],
        "pound_note": "Eliot originally chose Kurtz’s dying words from Joseph Conrad’s Heart of Darkness—“The horror! the horror!”—as the epigraph. Pound objected that Conrad wasn’t “weighty enough” to stand at the head of the poem, so Eliot switched to Petronius’s trapped, deathless Sibyl.",
        "primary_source": {
            "author": "Petronius",
            "work": "Satyricon",
            "citation": "§48 (Trimalchio’s banquet)",
            "original": "Nam Sibyllam quidem Cumis ego ipse oculis meis vidi in ampulla pendere, et cum illi pueri dicerent: Σίβυλλα τί θέλεις; respondebat illa: ἀποθανεῖν θέλω.",
            "original_lang": "la",
            "translation": "For I myself saw the Sibyl at Cumae with my own eyes hanging in a jar, and when the boys asked her, “Sibyl, what do you want?” she answered, “I want to die.”",
        },
        "commentary": "Apollo granted the Cumaean Sibyl as many years of life as grains of sand in her hand, but she forgot to ask for eternal youth. Shrivelled into a jar yet unable to die, she frames the entire poem’s dread of living death—and introduces the poem’s polyglot style by shifting from Latin into Greek mid-sentence.",
    },
    "/dedication/il-miglior-fabbro": {
        "category": "language",
        "motifs": ["dante"],
        "cross_refs": [{"line": 427, "label": "Arnaut Daniel in fire (l. 427)"}],
        "pound_note": "Added in 1925 (inscribed by hand in Pound’s copy of the 1922 edition). Pound cut nearly half of Eliot’s original draft—removing weak satire, tightening transitions, and turning a sprawling sequence into a taut modernist masterpiece. Eliot called it a “Caesarean operation.”",
        "primary_source": {
            "author": "Dante Alighieri",
            "work": "Purgatorio",
            "citation": "Canto XXVI, l. 117",
            "original": "“O frate,” disse, “questi ch’io ti cerno / col dito,” e additò un spirto innanzi, / “fu miglior fabbro del parlar materno.”",
            "original_lang": "it",
            "translation": "“O brother,” he said, “this one whom I point out to you with my finger”—and he pointed to a spirit ahead—“was a better craftsman of the mother tongue.”",
        },
    },
    "/8/starnbergersee": {
        "category": "place",
        "motifs": ["water"],
        "cross_refs": [{"line": 10, "label": "Hofgarten (l. 10)"}, {"line": 182, "label": "Lake Leman (l. 182)"}],
        "commentary": "A resort lake southwest of Munich where the eccentric King Ludwig II of Bavaria mysteriously drowned in 1886—quietly introducing the poem’s motif of royal drowning and pre-war European elegance swept away by World War I.",
    },
    "/12/bin-gar-keine-russin": {
        "category": "language",
        "motifs": ["voices"],
        "commentary": "The first sudden foreign intrusion in the body of the poem. A displaced Baltic-German voice insists on ethnic identity amid the fractured post-WWI borders of Central Europe—foreshadowing the crumbling empires of Part V.",
    },
    "/13/and-when-we-were-children": {
        "category": "voice",
        "motifs": ["voices"],
        "commentary": "Eliot drew these exact lines almost verbatim from conversations with Countess Marie Larisch (niece of Empress Elisabeth of Austria) and her 1913 memoir My Past. In contrast to the frozen dread of lines 1–7, Marie recalls a rare childhood thrill of movement (“In the mountains, there you feel free”) before admitting she now reads “much of the night” and flees south in winter.",
    },
    "/20/son-of-man": {
        "category": "allusion",
        "motifs": ["drought", "grail"],
        "cross_refs": [{"line": 331, "label": "Here is no water (l. 331)"}, {"line": 390, "label": "Dry bones (l. 390)"}],
        "primary_source": {
            "author": "Book of Ezekiel",
            "work": "King James Bible",
            "citation": "Ezekiel 2:1 & 6:6",
            "original": "And he said unto me, Son of man, stand upon thy feet, and I will speak unto thee. … Your altars shall be laid waste, and your images shall be broken.",
            "translation": None,
        },
    },
    "/23/a-heap-of-broken-images": {
        "category": "allusion",
        "motifs": ["drought"],
        "cross_refs": [{"line": 430, "label": "Shored fragments (l. 430)"}],
        "primary_source": {
            "author": "Ecclesiastes",
            "work": "King James Bible",
            "citation": "Ecclesiastes 12:5",
            "original": "Also when they shall be afraid of that which is high, and fears shall be in the way, and the almond tree shall flourish, and the grasshopper shall be a burden, and desire shall fail.",
            "translation": None,
        },
    },
    "/30/i-will-show-you-fear-in-a-handful-of-dust": {
        "category": "allusion",
        "motifs": ["drought"],
        "commentary": "Echoes John Donne’s Devotions (“a handful of dust”) and Tennyson’s Maud, and later gave Evelyn Waugh the title of his 1934 novel A Handful of Dust. Lines 25–30 were salvaged by Eliot from his own unpublished early poem “The Death of Saint Narcissus.”",
    },
    "/31/frisch-weht-der-wind": {
        "category": "language",
        "motifs": ["wagner", "water"],
        "cross_refs": [{"line": 42, "label": "Oed’ und leer das Meer (l. 42)"}, {"line": 277, "label": "Weialala leia (l. 277)"}],
        "primary_source": {
            "author": "Richard Wagner",
            "work": "Tristan und Isolde (1865)",
            "citation": "Act I, Scene 1 (Young Sailor’s song)",
            "original": "Frisch weht der Wind / der Heimat zu: / mein irisch Kind, / wo weilest du?",
            "original_lang": "de",
            "translation": "Fresh blows the wind toward home: my Irish child, where do you linger?",
        },
        "commentary": "The hopeful sea-breeze opening Wagner’s tragic love opera frames the Hyacinth Girl episode (lines 35–41), only to collapse into Act III’s barren emptiness in line 42.",
    },
    "/42/oed-und-leer-das-meer": {
        "category": "language",
        "motifs": ["wagner", "water", "drought"],
        "cross_refs": [{"line": 31, "label": "Frisch weht der Wind (l. 31)"}],
        "primary_source": {
            "author": "Richard Wagner",
            "work": "Tristan und Isolde",
            "citation": "Act III, Scene 1 (Shepherd’s report to dying Tristan)",
            "original": "Öd’ und leer das Meer.",
            "original_lang": "de",
            "translation": "Desolate and empty the sea.",
        },
        "commentary": "In Act III, the mortally wounded Tristan waits for Isolde’s ship to heal him; the lookout scans the horizon and reports only an empty sea. Placing this line immediately after the Hyacinth Girl turns erotic transcendence into desolate absence.",
    },
    "/43/madame-sosostris-famous-clairvoyante": {
        "category": "voice",
        "motifs": ["tarot", "voices"],
        "commentary": "A comic, slightly fraudulent fortune-teller suffering from a “bad cold”—a degraded modern descendant of the Cumaean Sibyl and Tiresias. Yet despite her banality, every prophecy in her reading comes true across the remaining four movements.",
    },
    "/46/a-wicked-pack-of-cards": {
        "category": "myth",
        "motifs": ["tarot", "grail", "water"],
        "cross_refs": [{"line": 209, "label": "Smyrna merchant (l. 209)"}, {"line": 312, "label": "Phlebas drowned (l. 312)"}, {"line": 360, "label": "Hooded figure (l. 360)"}, {"line": 424, "label": "Fisher King (l. 424)"}],
        "commentary": "This spread serves as the poem’s structural table of contents. Notice Eliot’s candid admission in his 1922 Note that he invented cards—the drowned Phoenician Sailor, the One-Eyed Merchant, and “Belladonna, the Lady of the Rocks” (Italian for ‘beautiful lady,’ deadly nightshade poison, and Leonardo da Vinci’s enigmatic Virgin of the Rocks)—to weave together Weston’s Grail mythology, Frazer’s vegetation gods, and the characters who reappear across Parts III–V. Explore the full card-by-card breakdown in the Voices & Tarot tab.",
    },
    "/48/those-are-pearls-that-were-his-eyes-look": {
        "category": "allusion",
        "motifs": ["shakespeare", "eyes-pearls", "water"],
        "cross_refs": [{"line": 125, "label": "Those are pearls (l. 125)"}, {"line": 192, "label": "King my brother’s wreck (l. 192)"}, {"line": 257, "label": "Music upon the waters (l. 257)"}, {"line": 312, "label": "Phlebas the Phoenician (l. 312)"}],
        "primary_source": {
            "author": "William Shakespeare",
            "work": "The Tempest",
            "citation": "Act I, Scene 2, ll. 397–402 (Ariel’s song)",
            "original": "Full fathom five thy father lies; / Of his bones are coral made; / Those are pearls that were his eyes: / Nothing of him that doth fade, / But doth suffer a sea-change / Into something rich and strange.",
            "translation": None,
        },
        "commentary": "Ariel sings this to Ferdinand, making him believe his father drowned—though the drowning is an illusion and leads to miraculous renewal. In The Waste Land the line recurs like an obsession (l. 125), haunted by the question of whether death brings transformation or merely decay.",
    },
    "/60/unreal-city": {
        "category": "place",
        "motifs": ["unreal-city", "london", "dante"],
        "cross_refs": [{"line": 207, "label": "Unreal City (l. 207)"}, {"line": 376, "label": "Falling towers / Unreal (l. 376)"}],
        "primary_source": {
            "author": "Charles Baudelaire",
            "work": "Les Fleurs du mal (‘Les Sept Vieillards’)",
            "citation": "ll. 1–2",
            "original": "Fourmillante cité, cité pleine de rêves, / Où le spectre en plein jour raccroche le passant.",
            "original_lang": "fr",
            "translation": "Swarming city, city full of dreams, where the ghost in broad daylight accosts the passer-by.",
        },
        "commentary": "Eliot worked as a clerk in the Colonial and Foreign Department of Lloyds Bank in the City of London (1917–1925) and walked this exact commuter route across London Bridge every winter morning.",
    },
    "/63/i-had-not-thought-death-had-undone-so-many": {
        "category": "allusion",
        "motifs": ["dante", "unreal-city", "london"],
        "cross_refs": [{"line": 64, "label": "Sighs, short and infrequent (l. 64)"}],
        "primary_source": {
            "author": "Dante Alighieri",
            "work": "Inferno",
            "citation": "Canto III, ll. 55–57",
            "original": "… sì lunga tratta / di gente, ch’i’ non averei creduto / che morte tanta n’avesse disfatta.",
            "original_lang": "it",
            "translation": "… so long a train of people, that I would never have believed death had undone so many.",
        },
        "commentary": "Dante speaks these lines in the Vestibule of Hell, watching the uncommitted souls who lived “without infamy and without praise.” Eliot superimposes them onto office commuters crossing London Bridge—and, for 1922 readers, onto the staggering dead of World War I.",
    },
    "/64/sighs-short-and-infrequent": {
        "category": "allusion",
        "motifs": ["dante", "unreal-city"],
        "primary_source": {
            "author": "Dante Alighieri",
            "work": "Inferno",
            "citation": "Canto IV, ll. 25–27 (Limbo)",
            "original": "Quivi, secondo che per ascoltare, / non avea pianto mai che di sospiri / che l’aura etterna facevan tremare.",
            "original_lang": "it",
            "translation": "Here, so far as listening told, there was no wailing other than sighs that made the eternal air tremble.",
        },
    },
    "/68/with-a-dead-sound-on-the-final-stroke-of-nine": {
        "category": "place",
        "motifs": ["london"],
        "commentary": "Nine o’clock is both the start of the London banking workday (when Eliot clocked in at Lloyds Bank, right across from St. Mary Woolnoth) and the “ninth hour” of the Crucifixion in the Gospels (Luke 23:44). Eliot’s deadpan note—“A phenomenon which I have often noticed”—is dry biographical wit.",
    },
    "/70/mylae": {
        "category": "history",
        "motifs": ["water", "history"],
        "commentary": "A naval battle of the First Punic War (260 BCE) between Rome and Carthage. By hailing a modern London commuter named Stetson as a shipmate from ancient Mylae, Eliot collapses all wars—Punic Wars and World War I alike—into a single recurring catastrophe.",
    },
    "/74/oh-keep-the-dog-far-hence": {
        "category": "allusion",
        "motifs": ["drought", "grail"],
        "primary_source": {
            "author": "John Webster",
            "work": "The White Devil (1612)",
            "citation": "Act V, Scene 4 (Cornelia’s dirge)",
            "original": "Call for the robin-redbreast and the wren, / Since o’er shady groves they hover, / And with leaves and flowers do cover / The friendless bodies of unburied men. … But keep the wolf far thence, that’s foe to men, / For with his nails he’ll dig them up again.",
            "translation": None,
        },
        "commentary": "Notice Eliot’s startling twist: Webster wrote “wolf… foe to men,” but Eliot changes it to “Dog… friend to men” (capitalized—possibly Sirius, the Dog Star tied to the Nile flood and Osiris’s rebirth, or simply domesticated humanity afraid of what waking up might unearth).",
    },
    "/76/you-hypocrite-lecteur": {
        "category": "language",
        "motifs": ["unreal-city", "voices"],
        "primary_source": {
            "author": "Charles Baudelaire",
            "work": "Les Fleurs du mal (‘Au Lecteur’)",
            "citation": "Final line",
            "original": "Tu le connais, lecteur, ce monstre délicat, / —Hypocrite lecteur,—mon semblable,—mon frère!",
            "original_lang": "fr",
            "translation": "You know him, reader, this delicate monster—Hypocrite reader, my likeness, my brother!",
        },
        "commentary": "The closing shout breaks the fourth wall, dragging the reader directly into the poem’s world of spiritual lethargy and complicity—the “delicate monster” Baudelaire calls Ennui (boredom/accidie).",
    },
    "/77/the-chair-she-sat-in-like-a-burnished-throne": {
        "category": "allusion",
        "motifs": ["shakespeare"],
        "primary_source": {
            "author": "William Shakespeare",
            "work": "Antony and Cleopatra",
            "citation": "Act II, Scene 2, ll. 196–200 (Enobarbus)",
            "original": "The barge she sat in, like a burnish’d throne, / Burn’d on the water: the poop was beaten gold; / Purple the sails, and so perfumed that / The winds were love-sick with them.",
            "translation": None,
        },
        "commentary": "Shakespeare’s open-air, radiant Cleopatra on the Nile is shrunk into a suffocating indoor dressing-table cluttered with synthetic perfumes and artificial light—a sharp satiric contrast between mythic passion and modern neurasthenia.",
    },
    "/92/in-vials-of-ivory-and-coloured-glass": {
        "category": "allusion",
        "motifs": ["fire"],
        "primary_source": {
            "author": "Virgil",
            "work": "Aeneid",
            "citation": "Book I, ll. 726–727",
            "original": "dependent lychni laquearibus aureis / incensi et noctem flammis funalia vincunt.",
            "original_lang": "la",
            "translation": "Lit lamps hang from the gilded coffered ceilings, and blazing torches vanquish the night.",
        },
        "commentary": "Virgil’s lines describe Queen Dido’s banquet for Aeneas—another tragic queen doomed to madness and suicide by flame.",
    },
    "/98/as-though-a-window-gave-upon-the-sylvan-scene": {
        "category": "allusion",
        "motifs": ["philomel"],
        "primary_source": {
            "author": "John Milton",
            "work": "Paradise Lost",
            "citation": "Book IV, l. 140",
            "original": "Over head up grew / Insuperable highth of loftiest shade, / Cedar, and Pine, and Firr, and branching Palm, / A Silvan Scene…",
            "translation": None,
        },
        "commentary": "In Paradise Lost, “sylvan scene” is Satan’s first glimpse of Eden just before he violates it—an ominous prelude to the painting of Philomela’s rape directly above the mantel.",
    },
    "/99/the-change-of-philomel": {
        "category": "myth",
        "motifs": ["philomel", "voices"],
        "cross_refs": [{"line": 203, "label": "Twit twit / Jug jug (l. 203)"}, {"line": 428, "label": "Quando fiam uti chelidon (l. 428)"}],
        "primary_source": {
            "author": "Ovid",
            "work": "Metamorphoses",
            "citation": "Book VI, ll. 424–674",
            "original": "King Tereus of Thrace raped his sister-in-law Philomela and cut out her tongue so she could not tell; she wove the story into a tapestry, and the gods transformed her into a nightingale (and her sister Procne into a swallow).",
            "translation": None,
        },
        "commentary": "One of the poem’s deepest emblems: trauma transformed into art (“inviolable voice”), yet reduced by modern “dirty ears” to the crude Elizabethan pun “Jug Jug” (both birdsong and slang for sexual intercourse).",
    },
    "/115/i-think-we-are-in-rats-alley": {
        "category": "voice",
        "motifs": ["drought", "voices"],
        "cross_refs": [{"line": 187, "label": "A rat crept softly (l. 187)"}, {"line": 195, "label": "Dry garret / rat’s foot (l. 195)"}],
        "commentary": "“Rat’s Alley” was British WWI trench slang for a notoriously dead-end sector of the Western Front. Here the silent male partner answers the woman’s anxious questions only inside his own head—a harrowing portrait of marital alienation and shell-shocked numbness.",
    },
    "/128/that-shakespeherian-rag": {
        "category": "history",
        "motifs": ["shakespeare", "voices"],
        "pound_note": "In the margins of the manuscript beside these lines, Ezra Pound scribbled approvingly: “Yes” and “photography.”",
        "commentary": "Directly adapts the chorus of the 1912 hit ragtime song “That Shakespearian Rag” by Gene Buck, Herman Ruby, and Dave Stamper (“That Shakespearian rag— / Most intelligent, very elegant”). High tragedy (The Tempest’s pearls) dissolves instantly into Tin Pan Alley jazz.",
    },
    "/138/and-we-shall-play-a-game-of-chess": {
        "category": "allusion",
        "motifs": ["shakespeare"],
        "primary_source": {
            "author": "Thomas Middleton",
            "work": "Women Beware Women (c. 1621)",
            "citation": "Act II, Scene 2",
            "original": "Every move on the chessboard corresponds to a stage in the Duke’s off-stage seduction of Bianca.",
            "translation": None,
        },
        "commentary": "“Pressing lidless eyes” evokes sleepless torment (a motif linking back to the trapped Sibyl and forward to blind Tiresias), waiting for an unspecified knock—death, fate, or simply another identical day.",
    },
    "/141/hurry-up-please-its-time": {
        "category": "voice",
        "motifs": ["london", "voices"],
        "pound_note": "Eliot’s first wife, Vivienne Haigh-Wood Eliot, contributed directly to this pub scene—writing the line “What you get married for if you don’t want children?” and praising the passage in the manuscript as “WONDERFUL.”",
        "commentary": "The traditional cry of a London publican announcing closing time cuts across the speaker’s gossip like a tolling bell of mortality and judgment—time is running out for Lil, for youth, and for post-war civilization.",
    },
    "/172/good-night-ladies-good-night": {
        "category": "allusion",
        "motifs": ["shakespeare", "water", "voices"],
        "primary_source": {
            "author": "William Shakespeare",
            "work": "Hamlet",
            "citation": "Act IV, Scene 5, ll. 72–73 (Ophelia)",
            "original": "Come, my coach! Good night, ladies; good night, sweet ladies; good night, good night.",
            "translation": None,
        },
        "commentary": "Just as the drunken pub regulars stumble out calling “Goonight Bill. Goonight Lou,” their chatter melts seamlessly into the mad Ophelia’s farewell right before she drowns—a masterstroke of Eliot’s voice-montage.",
    },
    "/176/sweet-thames-run-softly": {
        "category": "allusion",
        "motifs": ["water", "london"],
        "primary_source": {
            "author": "Edmund Spenser",
            "work": "Prothalamion (1596)",
            "citation": "Refrain of every stanza",
            "original": "Sweete Themmes runne softly, till I end my Song.",
            "translation": None,
        },
        "commentary": "Spenser’s Renaissance wedding song celebrates a pristine, nymph-filled Thames. Eliot invokes the refrain bitterly beside a littered modern river of empty bottles, cardboard boxes, and cigarette ends.",
    },
    "/182/leman-lake-geneva": {
        "category": "place",
        "motifs": ["water"],
        "primary_source": {
            "author": "Book of Psalms",
            "work": "King James Bible",
            "citation": "Psalm 137:1",
            "original": "By the rivers of Babylon, there we sat down, yea, we wept, when we remembered Zion.",
            "translation": None,
        },
        "commentary": "A triple resonance: (1) Lake Geneva (Lac Léman) in Lausanne, Switzerland, where Eliot wrote much of Part III and Part V while recovering from a nervous breakdown in late 1921; (2) the Babylonian exile of Psalm 137; and (3) the archaic English word ‘leman,’ meaning an illicit lover or mistress.",
    },
    "/185/but-at-my-back-in-a-cold-blast-i-hear": {
        "category": "allusion",
        "motifs": ["drought"],
        "cross_refs": [{"line": 196, "label": "Horns and motors (l. 196)"}],
        "primary_source": {
            "author": "Andrew Marvell",
            "work": "To His Coy Mistress (1681)",
            "citation": "ll. 21–22",
            "original": "But at my back I alwaies hear / Times wingèd Charriot hurrying near…",
            "translation": None,
        },
        "commentary": "Marvell’s urgent carpe diem chariot becomes a chilling rattle of bones and a mocking skull’s grin—and ten lines later (l. 196) it degrades further into the honking of motorcars ferrying Sweeney to Mrs. Porter’s brothel.",
    },
    "/192/musing-upon-the-king-my-brothers-wreck": {
        "category": "allusion",
        "motifs": ["shakespeare", "grail", "water"],
        "cross_refs": [{"line": 48, "label": "Pearls that were his eyes (l. 48)"}, {"line": 257, "label": "Music upon the waters (l. 257)"}],
        "primary_source": {
            "author": "William Shakespeare",
            "work": "The Tempest",
            "citation": "Act I, Scene 2, ll. 390–392 (Ferdinand)",
            "original": "Sitting on a bank, / Weeping again the King my father’s wreck, / This music crept by me upon the waters…",
            "translation": None,
        },
    },
    "/202/et-o-ces-voix-denfants": {
        "category": "language",
        "motifs": ["grail", "wagner", "voices"],
        "primary_source": {
            "author": "Paul Verlaine",
            "work": "Parsifal (1886)",
            "citation": "Final line of the sonnet",
            "original": "Et, ô ces voix d’enfants chantant dans la coupole!",
            "original_lang": "fr",
            "translation": "And oh, those children’s voices singing in the dome!",
        },
        "commentary": "In Verlaine’s sonnet on Wagner’s Grail opera Parsifal, the pure knight resists temptation and heals the Fisher King’s wound, culminating in children’s voices ringing in the temple dome—here juxtaposed shockingly right after Mrs. Porter washing her feet in soda water.",
    },
    "/218/i-tiresias-though-blind": {
        "category": "myth",
        "motifs": ["eyes-pearls", "voices"],
        "cross_refs": [{"line": 43, "label": "Madame Sosostris (l. 43)"}, {"line": 243, "label": "Tiresias foresuffered all (l. 243)"}],
        "pound_note": "In the original draft, the typist-and-clerk scene was written in strict rhymed quatrains (modeled on Gray’s Elegy) and included harsh, mock-heroic lines about the clerk’s pride and departure. Pound cut the coarsest lines and tightened the rhythm, leaving Tiresias’s bleak witness starkly exposed.",
        "commentary": "The blind Theban prophet who lived as both man and woman becomes the unifying consciousness of the entire poem. Unlike Madame Sosostris (who can’t see the blank card), Tiresias is physically blind yet sees everything—and is doomed to “foresuffer” this joyless modern seduction without being able to change it.",
    },
    "/234/bradford": {
        "category": "place",
        "motifs": ["london"],
        "commentary": "An industrial wool-manufacturing city in West Yorkshire whose textile barons made swift fortunes supplying World War I uniforms. In 1922 London, “a silk hat on a Bradford millionaire” was an unmistakable shorthand for brash, newly minted wealth wearing borrowed aristocratic assurance—matching the house-agent clerk’s unearned swagger.",
    },
    "/245/thebes": {
        "category": "place",
        "motifs": ["eyes-pearls", "voices"],
        "cross_refs": [{"line": 218, "label": "I Tiresias, though blind (l. 218)"}],
        "commentary": "Ancient Greek city of Sophocles’s Oedipus Rex and Antigone, where Tiresias prophesied beneath the walls and witnessed a plagued, blighted kingdom—directly linking the ancient wasted city of Thebes with the typist’s dreary modern London divan.",
    },
    "/253/when-lovely-woman-stoops-to-folly": {
        "category": "allusion",
        "motifs": ["voices"],
        "primary_source": {
            "author": "Oliver Goldsmith",
            "work": "The Vicar of Wakefield (1766)",
            "citation": "Ch. XXIV, Olivia’s song",
            "original": "When lovely woman stoops to folly, / And finds too late that men betray, / What charm can soothe her melancholy, / What art can wash her guilt away? / The only art her guilt to cover… is—to die.",
            "translation": None,
        },
        "commentary": "Goldsmith’s 18th-century heroine could only resolve seduction through tragic death. Eliot’s modern typist simply smooths her hair with an “automatic hand” and puts a record on the gramophone—tragedy replaced by mechanical anesthesia.",
    },
    "/257/this-music-crept-by-me-upon-the-waters": {
        "category": "allusion",
        "motifs": ["shakespeare", "london", "water"],
        "commentary": "The gramophone record dissolves into Ariel’s enchanting music from The Tempest, leading the narrator out onto Queen Victoria Street and Lower Thames Street—where for one brief, luminous stanza the poem hears genuine community and beauty (fishermen lounging at noon, the whining mandoline, and the “inexplicable splendour” of Wren’s church of St. Magnus Martyr).",
    },
    "/264/magnus-martyr": {
        "category": "place",
        "motifs": ["london"],
        "commentary": "Designed by Christopher Wren after the Great Fire of 1666 and standing near the north foot of Old London Bridge, St. Magnus Martyr was one of nineteen City churches threatened with demolition in 1920—which prompted Eliot’s pointed footnote. Its luminous “Ionian white and gold” interior provides the poem’s rare glimpse of living sacred beauty in the City.",
    },
    "/266/the-river-sweats": {
        "category": "allusion",
        "motifs": ["wagner", "water", "london"],
        "commentary": "Begins the Song of the Three Thames-Daughters, modeled on the three Rhinemaidens of Wagner’s Götterdämmerung who lament the theft of the Rhinegold. Their wordless refrain (“Weialala leia / Wallala leialala”) haunts a commercial river sweating oil and tar past Greenwich and the Isle of Dogs.",
    },
    "/293/highbury-bore-me": {
        "category": "place",
        "motifs": ["dante", "london", "water"],
        "primary_source": {
            "author": "Dante Alighieri",
            "work": "Purgatorio",
            "citation": "Canto V, ll. 133–136 (La Pia de’ Tolomei)",
            "original": "Ricorditi di me, che son la Pia: / Siena mi fé, disfecemi Maremma.",
            "original_lang": "it",
            "translation": "Remember me, who am La Pia: Siena made me, Maremma unmade me.",
        },
        "commentary": "Like Dante’s murdered noblewoman La Pia, each of the three Thames-daughters speaks with quiet, devastated brevity of her seduction along the river—from suburban Highbury and a canoe at Richmond/Kew, to Moorgate, to the bleak seaside sands of Margate.",
    },
    "/300/margate": {
        "category": "place",
        "motifs": ["london", "water"],
        "commentary": "Eliot wrote much of Part III in a seaside shelter on Margate Sands in October–November 1921 while suffering a severe emotional collapse. “I can connect / Nothing with nothing” is both the third Thames-daughter’s despair and the poem’s own starkest confession of fragmentation.",
    },
    "/307/to-carthage-then-i-came": {
        "category": "allusion",
        "motifs": ["fire"],
        "primary_source": {
            "author": "St. Augustine of Hippo",
            "work": "Confessions",
            "citation": "Book III, Ch. 1",
            "original": "Veni Carthaginem, et circumstrepebat me undique sartago flagitiosorum amorum.",
            "original_lang": "la",
            "translation": "To Carthage then I came, where a cauldron of unholy loves sang all about mine ears.",
        },
    },
    "/308/burning-burning-burning-burning": {
        "category": "allusion",
        "motifs": ["fire"],
        "primary_source": {
            "author": "Gautama Buddha",
            "work": "The Fire Sermon (Ādittapariyāya Sutta)",
            "citation": "Mahavagga I.21 (tr. Henry Clarke Warren)",
            "original": "All things, O priests, are on fire. … With the fire of passion, say I, with the fire of hatred, with the fire of infatuation; with birth, old age, death, sorrow, lamentation, misery, grief, and despair are they on fire.",
            "translation": None,
        },
        "commentary": "Eliot fuses Western Christian asceticism (St. Augustine) with Eastern Buddhist renunciation (the Buddha’s Fire Sermon) into five jagged lines that reduce Part III to embers before Part IV’s cold immersion in water.",
    },
    "/357/where-the-hermit-thrush-sings-in-the-pine-trees": {
        "category": "allusion",
        "motifs": ["water", "drought"],
        "commentary": "The North American hermit thrush (which Eliot heard in New England and Quebec) sings a liquid, bell-like cadence that sounds tantalizingly like falling water—only for line 358 (“But there is no water”) to snap the desert mirage shut.",
    },
    "/360/who-is-the-third-who-always-walks-beside-you": {
        "category": "history",
        "motifs": ["grail", "tarot", "voices"],
        "cross_refs": [{"line": 55, "label": "The Hanged Man (l. 55)"}],
        "primary_source": {
            "author": "Gospel of Luke & Ernest Shackleton",
            "work": "Luke 24:13–32 & South (1919)",
            "citation": "Road to Emmaus & South Georgia crossing",
            "original": "Shackleton wrote of his 36-hour forced march across South Georgia with Worsley and Crean: “It seemed to me often that we were four, not three.” In Luke 24, two grieving disciples walk to Emmaus joined by the unrecognized risen Christ.",
            "translation": None,
        },
        "commentary": "One of the eeriest passages in modern poetry: an uncanny “third” presence walking beside exhausted travellers—neither clearly man nor woman, fusing Shackleton’s polar survival hallucination with the unrecognized risen Christ (the Hanged Man Madame Sosostris could not find in Part I).",
    },
    "/366/what-is-that-sound-high-in-the-air": {
        "category": "history",
        "motifs": ["unreal-city", "drought"],
        "cross_refs": [{"line": 60, "label": "Unreal City (l. 60)"}, {"line": 426, "label": "London Bridge falling (l. 426)"}],
        "commentary": "The apocalyptic collapse of Western civilization: “hooded hordes” driven by the Russian Revolution and post-WWI chaos (inspired by Hermann Hesse’s Blick ins Chaos), followed by the great capitals of history—Jerusalem, Athens, Alexandria, Vienna, London—cracking and bursting in violet air.",
    },
    "/385/there-is-the-empty-chapel-only-the-winds-home": {
        "category": "myth",
        "motifs": ["grail", "drought", "water"],
        "commentary": "In Jessie Weston’s From Ritual to Romance, the Grail knight must endure a night of terrifying supernatural visions inside the ruined Chapel Perilous before the Fisher King can be healed. Here the chapel seems utterly empty—“only the wind’s home”—yet facing its emptiness without terror breaks the drought: the cock crows (banishing ghosts, as in Hamlet I.1), lightning flashes, and rain begins.",
    },
    "/395/ganga": {
        "category": "place",
        "motifs": ["water", "thunder"],
        "commentary": "The poem suddenly shifts from ruined Europe to sacred India—the sunken Ganges waiting under dark monsoon clouds gathering over Himavant (the Himalayas). Eliot studied Sanskrit and Indian philosophy at Harvard (1911–1913) under Charles Rockwell Lanman and James Haughton Woods.",
    },
    "/401/then-spoke-the-thunder": {
        "category": "language",
        "motifs": ["thunder", "water"],
        "cross_refs": [{"line": 411, "label": "Dayadhvam (l. 411)"}, {"line": 418, "label": "Damyata (l. 418)"}, {"line": 432, "label": "Datta. Dayadhvam. Damyata. (l. 432)"}],
        "primary_source": {
            "author": "Brihadaranyaka Upanishad",
            "work": "V.2 (The Fable of the Thunder)",
            "citation": "5.2.1–3",
            "original": "The threefold offspring of Prajapati—gods, humans, and demons—asked for instruction. The Thunder spoke a single syllable: DA. The gods heard Damyata (control yourselves); humans heard Datta (give); demons heard Dayadhvam (be compassionate).",
            "translation": None,
        },
        "commentary": "Eliot reorders the Upanishad’s triad so that “Datta” (Give) comes first. True existence is measured not by respectable obituaries or legal wills, but by “the awful daring of a moment’s surrender”—an irreversible act of self-giving.",
    },
    "/411/dayadhvam-i-have-heard-the-key": {
        "category": "language",
        "motifs": ["thunder", "dante"],
        "primary_source": {
            "author": "Dante Alighieri & F. H. Bradley",
            "work": "Inferno XXXIII, 46 & Appearance and Reality (1893)",
            "citation": "Count Ugolino’s tower & p. 346",
            "original": "ed io sentii chiavar l’uscio di sotto / all’orribile torre.",
            "original_lang": "it",
            "translation": "and below I heard the door of the horrible tower being nailed shut.",
        },
        "commentary": "Eliot (who wrote his Harvard doctoral dissertation on the idealist philosopher F. H. Bradley) fuses Bradley’s solipsism—each mind locked inside its own opaque sphere—with Dante’s Count Ugolino listening to his prison tower being nailed shut forever. Only “Dayadhvam” (sympathy/compassion) can reach beyond the self’s cell.",
    },
    "/424/fishing-with-the-arid-plain-behind-me": {
        "category": "myth",
        "motifs": ["grail", "water", "drought"],
        "cross_refs": [{"line": 189, "label": "Fishing in the dull canal (l. 189)"}],
        "primary_source": {
            "author": "Book of Isaiah",
            "work": "King James Bible",
            "citation": "Isaiah 38:1",
            "original": "Thus saith the LORD, Set thine house in order: for thou shalt die, and not live.",
            "translation": None,
        },
        "commentary": "The Fisher King sits at the boundary between the arid waste land behind him and the open water before him. His question—“Shall I at least set my lands in order?”—echoes God’s warning to the dying King Hezekiah in Isaiah, shifting from grand civilizational rescue to humble personal stewardship.",
    },
    "/427/poi-sascose-nel-foco-che-gli-affina": {
        "category": "language",
        "motifs": ["dante", "fire"],
        "cross_refs": [{"line": 0, "label": "Dedication: il miglior fabbro"}],
        "primary_source": {
            "author": "Dante Alighieri",
            "work": "Purgatorio",
            "citation": "Canto XXVI, l. 148 (Arnaut Daniel)",
            "original": "Poi s’ascose nel foco che gli affina.",
            "original_lang": "it",
            "translation": "Then he hid himself in the fire that refines them.",
        },
        "commentary": "Unlike the sterile flames of Part III, the fire of Purgatory is redemptive—Arnaut Daniel (the Provençal poet Dante called “il miglior fabbro,” linking straight back to the dedication to Ezra Pound) dives willingly back into the refining flame.",
    },
    "/428/quando-fiam-uti-chelidon": {
        "category": "language",
        "motifs": ["philomel", "voices"],
        "cross_refs": [{"line": 99, "label": "Philomel (l. 99)"}, {"line": 203, "label": "Twit twit / Tereu (l. 203)"}],
        "primary_source": {
            "author": "Anonymous (2nd–4th c. CE)",
            "work": "Pervigilium Veneris (The Vigil of Venus)",
            "citation": "ll. 89–90",
            "original": "Quando fiam uti chelidon, ut tacere desinam?",
            "original_lang": "la",
            "translation": "When shall I become like the swallow, that I may cease to be silent?",
        },
        "commentary": "Completes the Philomela/Procne myth from Parts II and III: a plea for spring’s return and the recovery of voice after long silence—immediately paired with Tennyson’s “O swallow swallow” from The Princess.",
    },
    "/429/le-prince-daquitaine-la-tour-abolie": {
        "category": "language",
        "motifs": ["unreal-city", "grail"],
        "primary_source": {
            "author": "Gérard de Nerval",
            "work": "El Desdichado (‘The Disinherited’, 1854)",
            "citation": "Line 2",
            "original": "Je suis le Ténébreux,—le Veuf,—l’Inconsolé, / Le Prince d’Aquitaine à la tour abolie.",
            "original_lang": "fr",
            "translation": "I am the Dark One—the Widower—the Unconsoled, / The Prince of Aquitaine at the ruined tower.",
        },
        "commentary": "Nerval’s sonnet of dispossession, madness, and a ruined tower resonates with the Tarot’s Tower Struck by Lightning, the falling towers of line 373, and the wounded Fisher King.",
    },
    "/431/ile-fit-you": {
        "category": "allusion",
        "motifs": ["voices"],
        "primary_source": {
            "author": "Thomas Kyd",
            "work": "The Spanish Tragedy (c. 1587)",
            "citation": "Act IV, Scene 1, l. 70 & subtitle",
            "original": "“Why then Ile fit you”: Hieronymo agrees to stage a polyglot play—performed in Latin, Greek, Italian, and French—through which he avenges his murdered son.",
            "translation": None,
        },
        "commentary": "A brilliantly self-reflexive finale: Hieronymo’s polyglot play-within-a-play mirrors The Waste Land itself! Just as Hieronymo’s feigned madness hides a coherent design in multiple languages, Eliot’s collage of broken quotations (“These fragments I have shored against my ruins”) is both a confession of fracture and a deliberate act of survival.",
    },
    "/433/shantih": {
        "category": "language",
        "motifs": ["thunder"],
        "commentary": "The traditional threefold Sanskrit benediction closing an Upanishad (invoking peace across body, mind, and spirit—or cosmic, terrestrial, and internal realms). Rather than a triumphant resolution, the spacious typographic gaps between the three words leave the poem hovering in quiet, hard-won stillness.",
    },
}

# Brand-new scholarly annotations filling EVERY major gap that Winding Way omitted!
# (Inspired by Genius.com, Lawrence Rainey, Christopher Ricks & Jim McCue, and Michael North)
EXTRA_ANNOTATIONS = [
    {
        "id": "ann-april-cruellest",
        "title": "“April is the cruellest month”",
        "line_start": 1,
        "line_end": 7,
        "part": 1,
        "anchor_text": "April is the cruellest month",
        "category": "allusion",
        "motifs": ["drought", "water", "grail"],
        "cross_refs": [{"line": 19, "label": "Roots that clutch (l. 19)"}, {"line": 395, "label": "Ganga waiting for rain (l. 395)"}],
        "pound_note": "In Eliot’s original manuscript, the poem did NOT open with “April is the cruellest month.” It opened with 54 lines describing a boozy night out in Boston/Cambridge (“First we had a couple of feelers down at Tom’s place”). Ezra Pound crossed out the entire opening—leaving “April is the cruellest month” as the most famous first line in 20th-century poetry.",
        "primary_source": {
            "author": "Geoffrey Chaucer",
            "work": "The Canterbury Tales (c. 1387)",
            "citation": "General Prologue, ll. 1–4",
            "original": "Whan that Aprill with his shoures soote / The droghte of March hath perced to the roote, / And bathed every veyne in swich licour / Of which vertu engendred is the flour…",
            "translation": "When April with its sweet showers has pierced the drought of March to the root, and bathed every vein in such moisture by whose power the flower is engendered…",
        },
        "commentary": (
            "Eliot flips Chaucer’s jubilant opening of English poetry upside down. Instead of welcoming spring’s sweet showers, "
            "the speakers of the modern waste land recoil from renewal: waking up hurts because it stirs painful “memory and desire.” "
            "“Winter kept us warm” is a dark paradox—snow acts as an anesthetic (“forgetful snow”), letting numb half-life hibernate "
            "in “dried tubers” rather than face the vulnerability of rebirth. Also resonates with Walt Whitman’s “When Lilacs Last "
            "in the Dooryard Bloom’d” (a grief elegy set in April) and Frazer’s spring burial-and-resurrection rites."
        ),
    },
    {
        "id": "ann-hyacinth-girl",
        "title": "The Hyacinth Girl & “the heart of light”",
        "line_start": 35,
        "line_end": 41,
        "anchor_line": 36,
        "part": 1,
        "anchor_text": "They called me the hyacinth girl",
        "category": "myth",
        "motifs": ["water", "eyes-pearls", "voices"],
        "cross_refs": [{"line": 31, "label": "Wagner’s Sailor (l. 31)"}, {"line": 42, "label": "Empty sea (l. 42)"}, {"line": 403, "label": "Awful daring of a moment’s surrender (l. 403)"}],
        "primary_source": {
            "author": "Sir James George Frazer & Joseph Conrad",
            "work": "The Golden Bough (Adonis, Attis, Osiris) & Heart of Darkness",
            "citation": "Myth of Hyacinthus",
            "original": "In Greek myth, the flower hyacinth sprang from the blood of the beautiful youth Hyacinthus, accidentally slain by Apollo—one of Frazer’s dying-and-reviving vegetation gods.",
            "translation": None,
        },
        "commentary": (
            "The emotional core of Part I. Framed by Wagner’s Tristan und Isolde, a voice recalls returning late from a rain-drenched "
            "hyacinth garden—arms full, hair wet—only for the speaker to be struck utterly mute, blind, and frozen: “I was neither / "
            "Living nor dead, and I knew nothing, / Looking into the heart of light, the silence.” Inverting Conrad’s “heart of darkness,” "
            "this is the poem’s most devastating failure of nerve: offered ecstatic love or vision, the speaker freezes and cannot answer."
        ),
    },
    {
        "id": "ann-crowds-ring",
        "title": "“Crowds of people, walking round in a ring”",
        "line_start": 56,
        "line_end": 59,
        "anchor_line": 56,
        "part": 1,
        "anchor_text": "I see crowds of people, walking round in a ring.",
        "category": "myth",
        "motifs": ["tarot", "unreal-city", "dante"],
        "cross_refs": [{"line": 46, "label": "Wicked pack of cards (l. 46)"}, {"line": 62, "label": "London Bridge crowd (l. 62)"}, {"line": 368, "label": "Hooded hordes (l. 368)"}],
        "commentary": (
            "Madame Sosostris’s closing vision bridges her Tarot reading directly into the Unreal City of line 60. The aimless "
            "circular march anticipates both Dante’s damned souls in the Vestibule of Hell (chasing a blank banner forever) and "
            "modern commuters trapped in mechanical routine—before Sosostris drops straight back into petty suburban gossip about "
            "delivering Mrs. Equitone’s horoscope in person (“One must be so careful these days”—police routinely prosecuted London fortune-tellers)."
        ),
    },
    {
        "id": "ann-stetson-corpse",
        "title": "“Stetson! … That corpse you planted”",
        "line_start": 69,
        "line_end": 73,
        "anchor_line": 71,
        "part": 1,
        "anchor_text": "That corpse you planted last year in your garden",
        "category": "myth",
        "motifs": ["grail", "drought", "london"],
        "cross_refs": [{"line": 1, "label": "Breeding lilacs out of dead land (l. 1)"}, {"line": 74, "label": "Keep the Dog far hence (l. 74)"}],
        "commentary": (
            "In Sir James Frazer’s The Golden Bough, ancient Mediterranean worshippers literally buried clay effigies of the slain "
            "vegetation god Osiris (or Adonis) packed with grain in garden plots so the sprouting corn would guarantee fertility. "
            "In Eliot’s modern London, the ritual turns macabre and guilt-ridden—half ancient fertility rite, half buried war dead or "
            "repressed trauma threatening to “sprout” back to the surface."
        ),
    },
    {
        "id": "ann-my-nerves-are-bad",
        "title": "“My nerves are bad to-night”",
        "line_start": 111,
        "line_end": 124,
        "part": 2,
        "anchor_text": "My nerves are bad to-night",
        "category": "voice",
        "motifs": ["voices", "eyes-pearls"],
        "cross_refs": [{"line": 38, "label": "I could not speak / knew nothing (l. 38)"}, {"line": 131, "label": "What shall we ever do? (l. 134)"}],
        "pound_note": "Biographers and the 1971 Facsimile note how painfully these jagged questions mirror the real domestic strain between T. S. Eliot and his first wife Vivienne, who both suffered acute nervous exhaustion in 1920–21.",
        "commentary": (
            "A harrowing one-sided conversation: every spoken line in quotation marks belongs to an anxious, pacing woman pleading for "
            "contact (“Speak to me. Why do you never speak? Speak.”), while the unquoted lines are the partner’s unspoken, morbid interior "
            "replies (“I think we are in rats’ alley / Where the dead men lost their bones”; “Nothing again nothing”). Neither can break "
            "out of isolation—anticipating the locked prison of Dayadhvam in Part V."
        ),
    },
    {
        "id": "ann-lil-and-albert",
        "title": "Lil, Albert & the Demobbed Soldier",
        "line_start": 139,
        "line_end": 169,
        "part": 2,
        "anchor_text": "When Lil’s husband got demobbed",
        "category": "history",
        "motifs": ["london", "voices"],
        "cross_refs": [{"line": 141, "label": "Hurry up please its time (l. 141)"}, {"line": 172, "label": "Good night, ladies (l. 172)"}],
        "commentary": (
            "“Demobbed” is British slang for demobilized from military service after World War I (1918–1919). The speaker—a sharp-tongued "
            "acquaintance who clearly has her own eye on Albert—lectures Lil for looking “antique” at thirty-one after bearing five children "
            "and taking chemist’s pills to induce a dangerous abortion (“nearly died of young George”). Where the upper-class couple in lines "
            "77–138 suffers from sterile paralysis, Lil suffers from brutal biological exhaustion—showing the waste land cuts across every class."
        ),
    },
    {
        "id": "ann-rivers-tent",
        "title": "“The river’s tent is broken”",
        "line_start": 173,
        "line_end": 181,
        "part": 3,
        "anchor_text": "The river’s tent is broken",
        "category": "allusion",
        "motifs": ["water", "london"],
        "cross_refs": [{"line": 176, "label": "Sweet Thames (l. 176)"}, {"line": 266, "label": "The river sweats (l. 266)"}],
        "pound_note": "In Eliot’s original draft, Part III opened with 70 lines of Pope-style heroic couplets satirizing a society lady named Fresca waking up to hot chocolate and French novels. Pound crossed out the whole Fresca section, judging that Pope had already done it better—allowing Part III to open instead with this haunting autumn elegy on the Thames.",
        "commentary": (
            "The leafy summer canopy (“tent”) of riverbank trees has collapsed in autumn. Unlike the romantic summer nights of casual "
            "flirtation—when “the nymphs” and “their friends, the loitering heirs of City directors” departed without leaving addresses—the "
            "river now bears no paper litter or silk handkerchiefs, only cold wind across brown land."
        ),
    },
    {
        "id": "ann-twit-twit-tereu",
        "title": "“Twit twit twit / Jug jug jug … Tereu”",
        "line_start": 203,
        "line_end": 206,
        "part": 3,
        "anchor_text": "Twit twit twit",
        "category": "allusion",
        "motifs": ["philomel", "voices"],
        "cross_refs": [{"line": 99, "label": "Change of Philomel (l. 99)"}, {"line": 428, "label": "Quando fiam uti chelidon (l. 428)"}],
        "primary_source": {
            "author": "John Lyly",
            "work": "Campaspe (1584)",
            "citation": "Act V, Scene 1 (Trico’s song)",
            "original": "What bird so sings, yet so dos wayle? / O ’tis the ravish’d nightingale. / Jug, jug, jug, jug, tereu! shee cryes…",
            "translation": None,
        },
        "commentary": (
            "The nightingale’s cry returns directly from Part II (l. 103), now naming her rapist—King Tereus (“Tereu”)—directly. "
            "“So rudely forc’d” underlines that across the poem, from Philomel to the typist to the three Thames-daughters, desire "
            "has been severed from consent and tenderness."
        ),
    },
    {
        "id": "ann-typist-carbuncular",
        "title": "The Typist & the Young Man Carbuncular",
        "line_start": 222,
        "line_end": 252,
        "anchor_line": 231,
        "part": 3,
        "anchor_text": "He, the young man carbuncular, arrives",
        "category": "voice",
        "motifs": ["london", "voices", "eyes-pearls"],
        "cross_refs": [{"line": 218, "label": "Tiresias (l. 218)"}, {"line": 253, "label": "When lovely woman stoops to folly (l. 253)"}],
        "pound_note": "Pound heavily pruned Eliot’s draft of this encounter, cutting stanzas that mocked the clerk’s cheap vanity and urinating on the street, and tightening the rhyme scheme so the passage feels mechanically weary rather than merely sneering.",
        "commentary": (
            "Tiresias watches an archetypal 1920s London working woman—a typist living in a cramped studio flat where her divan doubles "
            "as a bed and her meal comes out of tins—visited by “a small house agent’s clerk” with acne/boils (“carbuncular”). The "
            "seduction is neither passionate nor resisted, merely endured in bored indifference: “Flushed and decided, he assaults at once; / "
            "Exploring hands encounter no defence; / His vanity requires no response, / And makes a welcome of indifference.” When he "
            "gropes down the unlit stairs, her only reaction is half-formed relief: “Well now that’s done: and I’m glad it’s over.”"
        ),
    },
    {
        "id": "ann-phlebas-part4",
        "title": "Phlebas the Phoenician — Death by Water",
        "line_start": 312,
        "line_end": 321,
        "part": 4,
        "anchor_text": "Phlebas the Phoenician, a fortnight dead",
        "category": "allusion",
        "motifs": ["water", "tarot", "eyes-pearls"],
        "cross_refs": [{"line": 47, "label": "Drowned Phoenician Sailor (l. 47)"}, {"line": 55, "label": "Fear death by water (l. 55)"}, {"line": 209, "label": "Mr. Eugenides (l. 209)"}],
        "pound_note": "Originally Part IV began with an 83-line narrative of Gloucester fishermen sailing past Cape Ann and sinking on an iceberg (modeled on Ulysses’s final voyage in Dante’s Inferno XXVI). Pound crossed out all 83 lines! When Eliot asked anxiously whether he should cut Phlebas too, Pound wrote back firmly: “I DO advise keeping Phlebas. In fact I more’n advise. Phlebas is an integral part of the poem; the card pack introduces him, the drowned phoen. sailor. And he is needed ABSoloootly where he is.”",
        "primary_source": {
            "author": "T. S. Eliot",
            "work": "Dans le Restaurant (1918)",
            "citation": "Closing stanza (self-translated from French)",
            "original": "Phlébas, le Phénicien, pendant quinze jours noyé, / Oubliait les cris des mouettes et la houle de Cornouaille, / Et les profits et les pertes, et la cargaison d’étain: / Un courant de sous-mer l’emporta très loin…",
            "original_lang": "fr",
            "translation": "Phlebas the Phoenician, drowned for a fortnight, forgot the cry of gulls and the Cornish swell, and the profit and loss, and the cargo of tin: an undersea current carried him far away…",
        },
        "commentary": (
            "The shortest movement in The Waste Land—and one of its most musical. Fulfills Madame Sosostris’s prophecy (“Fear death by water”) "
            "and fuses the Phoenician Sailor with Mr. Eugenides (“the profit and the loss”). Notice what is missing: unlike Ariel’s song in "
            "The Tempest, there is no sea-change into pearls here—only bones picked in whispers and a stark memento mori addressed to every "
            "reader (“Gentile or Jew / O you who turn the wheel and look to windward”), recalling the Tarot’s Wheel of Fortune."
        ),
    },
    {
        "id": "ann-gethsemane",
        "title": "Gethsemane: “He who was living is now dead”",
        "line_start": 322,
        "line_end": 330,
        "part": 5,
        "anchor_text": "After the torchlight red on sweaty faces",
        "category": "allusion",
        "motifs": ["grail", "drought", "thunder"],
        "cross_refs": [{"line": 360, "label": "The Third on the road to Emmaus (l. 360)"}],
        "commentary": (
            "Part V opens in the aftermath of Christ’s arrest in the Garden of Gethsemane (“torchlight red on sweaty faces,” “frosty silence "
            "in the gardens”), the Crucifixion (“reverberation / Of thunder of spring over distant mountains”), and the death of the slain god "
            "(echoing both the Gospels and Frazer’s dying vegetation gods Adonis, Attis, and Osiris). Yet there is no immediate Easter triumph: "
            "“We who were living are now dying / With a little patience.”"
        ),
    },
    {
        "id": "ann-water-dripping-song",
        "title": "The Waterless Mountains (Water-Dripping Song)",
        "line_start": 331,
        "line_end": 358,
        "part": 5,
        "anchor_text": "Here is no water but only rock",
        "category": "structure",
        "motifs": ["drought", "water", "thunder"],
        "cross_refs": [{"line": 24, "label": "Dry stone no sound of water (l. 24)"}, {"line": 357, "label": "Hermit-thrush (l. 357)"}],
        "pound_note": "Eliot later wrote to Bertrand Russell that this water-dripping song (lines 331–358) was “the only part that justifies the whole, at all”—and Pound left Part V almost completely untouched.",
        "commentary": (
            "Notice how the very syntax and punctuation break down under thirst: periods vanish, lines repeat “rock” and “water” like a "
            "feverish chant, and the rhythm slows into a narrow dripping column (“If there were water / And no rock / If there were rock / "
            "And also water / And water / A spring”). Even the thunder here is “dry sterile thunder without rain”—until the hermit thrush "
            "mimics dripping water, only to be cut off by “But there is no water.”"
        ),
    },
    {
        "id": "ann-bats-upside-down-towers",
        "title": "Black Hair, Baby-Faced Bats & Upside-Down Towers",
        "line_start": 377,
        "line_end": 384,
        "part": 5,
        "anchor_text": "A woman drew her long black hair out tight",
        "category": "myth",
        "motifs": ["grail", "unreal-city", "drought"],
        "cross_refs": [{"line": 385, "label": "Chapel Perilous (l. 385)"}],
        "commentary": (
            "The nightmare hallucinations that assail the Grail knight approaching the Chapel Perilous (from Jessie Weston’s accounts of "
            "medieval Grail romances, fused with surrealist horror and Bosch-like imagery). The bells tolling “reminiscent” hours and "
            "“voices singing out of empty cisterns and exhausted wells” echo Jeremiah 2:13 (“broken cisterns, that can hold no water”)."
        ),
    },
    {
        "id": "ann-damyata",
        "title": "“Damyata: The boat responded / Gaily”",
        "line_start": 417,
        "line_end": 422,
        "anchor_line": 418,
        "part": 5,
        "anchor_text": "The boat responded",
        "category": "language",
        "motifs": ["thunder", "water"],
        "cross_refs": [{"line": 401, "label": "Datta (l. 401)"}, {"line": 411, "label": "Dayadhvam (l. 411)"}],
        "commentary": (
            "The third command of the Thunder—Damyata (“Control” or self-restraint)—is illustrated through sailing, Eliot’s lifelong "
            "passion from summers off Cape Ann, Massachusetts. True control is not rigid domination, but skilled harmony between hand, "
            "wind, and water (“expert with sail and oar”). Notice the wistful past-conditional tense (“your heart WOULD HAVE responded”): "
            "it recalls a missed chance for mutual trust—perhaps echoing the paralysis of the Hyacinth Garden in Part I."
        ),
    },
    {
        "id": "ann-london-bridge-fragments",
        "title": "“London Bridge is falling down” & Shored Fragments",
        "line_start": 425,
        "line_end": 430,
        "anchor_line": 426,
        "part": 5,
        "anchor_text": "London Bridge is falling down",
        "category": "structure",
        "motifs": ["london", "unreal-city", "dante", "philomel"],
        "cross_refs": [{"line": 62, "label": "Crowd over London Bridge (l. 62)"}, {"line": 23, "label": "Heap of broken images (l. 23)"}],
        "commentary": (
            "The nursery rhyme collapses the entire poem’s urban world (returning to London Bridge from line 62) into a dizzying polyglot "
            "montage: English nursery rhyme, Dante’s Italian refining fire, Latin longing for the swallow’s voice, Nerval’s French ruined "
            "tower, and Kyd’s Elizabethan revenge tragedy. “These fragments I have shored against my ruins” is the poem’s signature "
            "statement of modernist method—propping up a collapsing world with the salvaged literature of Western and Eastern civilization."
        ),
    },
]

# Real-world GPS Literary Atlas — 28 locations across City of London, Greater Thames, and Europe–India
PLACES = [
    # --- CITY OF LONDON (Street-level walking route, 8 sites) ---
    {"id": "loc-london-bridge", "map": "city", "name": "London Bridge", "lines": [62, 426], "lat": 51.5079, "lng": -0.0877, "part": "I & V", "desc": "Commuters flow across the bridge into the City at dawn in a Dantean stream (l. 62); collapses into nursery rhyme at the end (l. 426)."},
    {"id": "loc-king-william", "map": "city", "name": "King William Street", "lines": [66], "lat": 51.5116, "lng": -0.0879, "part": "I", "desc": "Major banking thoroughfare rising north from London Bridge toward Bank junction; Eliot walked it daily to Lloyds Bank."},
    {"id": "loc-woolnoth", "map": "city", "name": "St. Mary Woolnoth", "lines": [67, 68], "lat": 51.5128, "lng": -0.0887, "part": "I", "desc": "Nicholas Hawksmoor’s baroque church at Lombard & King William Street, keeping the hours with a “dead sound on the final stroke of nine.”"},
    {"id": "loc-cannon-st", "map": "city", "name": "Cannon Street Hotel", "lines": [213], "lat": 51.5113, "lng": -0.0904, "part": "III", "desc": "Railway hotel adjoining Cannon Street Station where Mr. Eugenides invites the speaker to luncheon before a weekend at the Metropole."},
    {"id": "loc-queen-victoria", "map": "city", "name": "Queen Victoria Street", "lines": [258], "lat": 51.5121, "lng": -0.0958, "part": "III", "desc": "City thoroughfare leading eastward toward Lower Thames Street, along which Ariel’s music drifts beside the narrator."},
    {"id": "loc-magnus-martyr", "map": "city", "name": "St. Magnus Martyr", "lines": [264], "lat": 51.5094, "lng": -0.0863, "part": "III", "desc": "Christopher Wren’s church near Old London Bridge whose walls hold “inexplicable splendour of Ionian white and gold.”"},
    {"id": "loc-lower-thames", "map": "city", "name": "Lower Thames Street", "lines": [260], "lat": 51.5092, "lng": -0.0832, "part": "III", "desc": "Historic riverside fish-market street near Billingsgate, where fishmen lounge at noon beside a public bar and a whining mandoline."},
    {"id": "loc-moorgate", "map": "city", "name": "Moorgate", "lines": [296], "lat": 51.5186, "lng": -0.0886, "part": "III", "desc": "Northern edge of the City of London; site of the second Thames-daughter’s quiet, stoic seduction (“My heart / Under my feet”)."},

    # --- GREATER THAMES & KENT COAST (6 sites) ---
    {"id": "loc-highbury", "map": "thames", "name": "Highbury", "lines": [293], "lat": 51.5522, "lng": -0.0970, "part": "III", "desc": "North London suburb (“Highbury bore me”) opening the first Thames-daughter’s Dantean lament."},
    {"id": "loc-richmond", "map": "thames", "name": "Richmond", "lines": [293], "lat": 51.4613, "lng": -0.3037, "part": "III", "desc": "Leafy upstream bend of the Thames southwest of London (“Richmond and Kew / Undid me”)."},
    {"id": "loc-kew", "map": "thames", "name": "Kew", "lines": [293], "lat": 51.4787, "lng": -0.2956, "part": "III", "desc": "Thames riverside district beside Kew Gardens, where the first Thames-daughter recalls lying supine in a narrow canoe."},
    {"id": "loc-isle-of-dogs", "map": "thames", "name": "Isle of Dogs", "lines": [276], "lat": 51.4952, "lng": -0.0150, "part": "III", "desc": "Industrial docklands peninsula inside the great horseshoe loop of the Thames opposite Greenwich."},
    {"id": "loc-greenwich", "map": "thames", "name": "Greenwich", "lines": [275], "lat": 51.4826, "lng": -0.0077, "part": "III", "desc": "Downstream maritime borough past which oil-slicked barges drift in the Song of the Thames-Daughters."},
    {"id": "loc-margate", "map": "thames", "name": "Margate Sands (Kent)", "lines": [300], "lat": 51.3895, "lng": 1.3868, "part": "III", "desc": "Seaside resort on the Thames estuary where Eliot convalesced in autumn 1921 and wrote “I can connect / Nothing with nothing.”"},

    # --- BRITAIN, EUROPE, MEDITERRANEAN & INDIA (14 sites) ---
    {"id": "loc-bradford", "map": "world", "name": "Bradford (Yorkshire)", "lines": [234], "lat": 53.7950, "lng": -1.7594, "part": "III", "desc": "Industrial Yorkshire wool city synonymous in 1922 Britain with wartime profiteers (“a silk hat on a Bradford millionaire”)."},
    {"id": "loc-london-world", "map": "world", "name": "London (“Unreal City”)", "lines": [60, 207, 375], "lat": 51.5074, "lng": -0.1278, "part": "I, III & V", "desc": "The poem’s “Unreal City,” paired at the climax with Jerusalem, Athens, Alexandria, and Vienna as falling capitals of empire."},
    {"id": "loc-leman", "map": "world", "name": "Lake Leman (Lausanne / Geneva)", "lines": [182], "lat": 46.5197, "lng": 6.6323, "part": "III", "desc": "Swiss lake beside Lausanne where Eliot completed much of the poem during his 1921 rest cure (“By the waters of Leman I sat down and wept”)."},
    {"id": "loc-starnbergersee", "map": "world", "name": "Starnbergersee (Bavaria)", "lines": [8], "lat": 47.9050, "lng": 11.3130, "part": "I", "desc": "Alpine resort lake southwest of Munich where King Ludwig II mysteriously drowned in 1886 and where Marie’s summer shower begins."},
    {"id": "loc-hofgarten", "map": "world", "name": "Hofgarten (Munich)", "lines": [10], "lat": 48.1429, "lng": 11.5800, "part": "I", "desc": "Historic royal court garden and café colonnade in central Munich where Marie recalls drinking coffee and talking for an hour."},
    {"id": "loc-vienna", "map": "world", "name": "Vienna", "lines": [375], "lat": 48.2082, "lng": 16.3738, "part": "V", "desc": "Fallen capital of the Austro-Hungarian Empire, named among the cracking cities of Part V."},
    {"id": "loc-mylae", "map": "world", "name": "Mylae (Milazzo, Sicily)", "lines": [70], "lat": 38.2219, "lng": 15.2422, "part": "I", "desc": "Site of the 260 BCE naval battle between Rome and Carthage (“You who were with me in the ships at Mylae!”)."},
    {"id": "loc-carthage", "map": "world", "name": "Carthage (Tunisia)", "lines": [307], "lat": 36.8528, "lng": 10.3233, "part": "III", "desc": "Ancient North African city where young St. Augustine felt surrounded by “a cauldron of unholy loves,” and Queen Dido burned on her pyre."},
    {"id": "loc-thebes", "map": "world", "name": "Thebes (Greece)", "lines": [245], "lat": 38.3226, "lng": 23.3189, "part": "III", "desc": "Ancient city of Sophocles’s Oedipus Rex, below whose walls blind Tiresias prophesied over a blighted kingdom."},
    {"id": "loc-athens", "map": "world", "name": "Athens", "lines": [374], "lat": 37.9838, "lng": 23.7275, "part": "V", "desc": "Classical Greek capital listed among the great civilizations rising and bursting in violet air."},
    {"id": "loc-smyrna", "map": "world", "name": "Smyrna (İzmir)", "lines": [209], "lat": 38.4237, "lng": 27.1428, "part": "III", "desc": "Cosmopolitan Aegean port (destroyed by fire in Sept. 1922, just weeks before publication), home of the currant merchant Mr. Eugenides."},
    {"id": "loc-alexandria", "map": "world", "name": "Alexandria", "lines": [374], "lat": 31.2001, "lng": 29.9187, "part": "V", "desc": "Hellenistic center of learning and Cleopatra’s Egypt—another fallen capital in Part V’s litany."},
    {"id": "loc-jerusalem", "map": "world", "name": "Jerusalem", "lines": [374], "lat": 31.7767, "lng": 35.2345, "part": "V", "desc": "Sacred city of Ezekiel, Ecclesiastes, Gethsemane, and the Road to Emmaus—first of the five falling towers."},
    {"id": "loc-ganga-himavant", "map": "world", "name": "Ganga & Himavant (India)", "lines": [395, 397], "lat": 29.9457, "lng": 78.1642, "part": "V", "desc": "The sunken Ganges river and the Himalayan peaks where black monsoon clouds gather and the Upanishadic Thunder utters DA."},
]

# Madame Sosostris's Tarot Deck (Lines 46-56)
TAROT_CARDS = [
    {
        "name": "The Drowned Phoenician Sailor",
        "line": 47,
        "status": "Eliot’s invention",
        "meaning": "Introduced with Shakespeare’s Tempest (“Those are pearls that were his eyes”), representing both mortality at sea and the ancient fertility god effigy thrown into the waters.",
        "fulfillment": [{"line": 209, "label": "Merges with Mr. Eugenides (Note 218)"}, {"line": 312, "label": "Executed as Phlebas in Part IV (l. 312)"}],
    },
    {
        "name": "Belladonna, the Lady of the Rocks",
        "line": 49,
        "status": "Eliot’s invention",
        "meaning": "“Beautiful lady” + deadly nightshade poison + Leonardo’s Virgin of the Rocks; “the lady of situations” trapped in neurotic or manipulative intrigue.",
        "fulfillment": [{"line": 77, "label": "The lady on the burnished throne (l. 77)"}, {"line": 218, "label": "All women united in Tiresias (Note 218)"}],
    },
    {
        "name": "The Man with Three Staves",
        "line": 51,
        "status": "Authentic Tarot (Three of Wands)",
        "meaning": "Traditionally represents enterprise, trade, and looking across the water. Eliot notes he associates it “quite arbitrarily, with the Fisher King himself.”",
        "fulfillment": [{"line": 189, "label": "Fishing in the dull canal (l. 189)"}, {"line": 424, "label": "Fisher King on the shore (l. 424)"}],
    },
    {
        "name": "The Wheel",
        "line": 51,
        "status": "Authentic Tarot (Wheel of Fortune, Arcana X)",
        "meaning": "The turning cycle of fortune, fate, and the rise and fall of empires—and the ship’s helm turned by every mortal voyager.",
        "fulfillment": [{"line": 320, "label": "“O you who turn the wheel” (l. 320)"}, {"line": 373, "label": "Falling towers of empires (l. 373)"}],
    },
    {
        "name": "The One-Eyed Merchant",
        "line": 52,
        "status": "Eliot’s invention (profile face card)",
        "meaning": "A profile portrait (like the Jack of Spades or Hearts) of a Levantine trader carrying a secret burden.",
        "fulfillment": [{"line": 209, "label": "Mr. Eugenides, Smyrna merchant (l. 209)"}],
    },
    {
        "name": "The Blank Card",
        "line": 53,
        "status": "Eliot’s invention",
        "meaning": "“Something he carries on his back, / Which I am forbidden to see.” Suggests either the secret mysteries of the Grail/fertility cults (which merchants carried across the ancient world, per Weston) or the uncomprehended spiritual void.",
        "fulfillment": [{"line": 210, "label": "Pocket full of currants / C.i.f. (l. 210)"}],
    },
    {
        "name": "The Hanged Man (Missing)",
        "line": 55,
        "status": "Authentic Tarot (Arcana XII)",
        "meaning": "Associated by Eliot both with Frazer’s Hanged God (Attis/Odin) and with the sacrificed Christ. Madame Sosostris CANNOT find him—signifying a world blind to sacrifice and redemption.",
        "fulfillment": [{"line": 328, "label": "He who was living is now dead (l. 328)"}, {"line": 360, "label": "The hooded figure on the Road to Emmaus (l. 360)"}],
    },
    {
        "name": "Crowds of People, Walking Round in a Ring",
        "line": 56,
        "status": "Clairvoyant vision",
        "meaning": "A bleak vision of aimless, trapped circularity—fulfilled immediately in the very next stanza on London Bridge.",
        "fulfillment": [{"line": 62, "label": "Crowd flowing over London Bridge (l. 62)"}, {"line": 368, "label": "Hooded hordes on endless plains (l. 368)"}],
    },
]

# Motif Index
MOTIFS = [
    {"id": "water", "name": "Water & Drowning", "desc": "Paradoxically both the source of life (rain, rivers, Grail fertility) and the agent of destruction (drowning, Phlebas, Ophelia).", "lines": [4, 8, 42, 47, 55, 176, 182, 266, 312, 331, 357, 394, 395, 420]},
    {"id": "drought", "name": "Drought, Stone & Dust", "desc": "Barren roots, stony rubbish, cracked mud, dry bones, and sterile thunder without rain.", "lines": [1, 19, 24, 30, 115, 331, 358, 385, 390, 424]},
    {"id": "grail", "name": "The Fisher King & Grail Legend", "desc": "Drawn from Jessie Weston’s From Ritual to Romance: the maimed king, the blighted land, the Chapel Perilous, and the quest for healing.", "lines": [20, 51, 189, 202, 360, 385, 424]},
    {"id": "unreal-city", "name": "Unreal City & Falling Towers", "desc": "London superimposed on Baudelaire’s Paris, Dante’s Hell, and the crumbling empires of Jerusalem, Athens, Alexandria, and Vienna.", "lines": [60, 62, 207, 373, 376, 382, 426, 429]},
    {"id": "philomel", "name": "Philomel, Swallows & Silenced Voices", "desc": "Trauma turned into song—from Ovid’s violated nightingale to Elizabethan birdsong to the Latin plea to cease being silent.", "lines": [99, 103, 203, 428]},
    {"id": "eyes-pearls", "name": "Eyes, Pearls & Blindness", "desc": "Drowned eyes transformed into pearls, lidless sleepless eyes, blind Tiresias who sees all, and fixed commuters’ eyes.", "lines": [39, 48, 65, 125, 138, 218, 316]},
    {"id": "shakespeare", "name": "Shakespearean Echoes", "desc": "The Tempest, Antony and Cleopatra, Hamlet, and Coriolanus refracted through modern London and ragtime.", "lines": [48, 77, 125, 128, 172, 192, 257, 416]},
    {"id": "dante", "name": "Dante’s Underworld & Purgatory", "desc": "From the lost commuters of Inferno III–IV and Ugolino’s locked prison to Arnaut Daniel’s refining fire in Purgatorio XXVI.", "lines": [63, 64, 293, 411, 427]},
    {"id": "wagner", "name": "Wagnerian Opera", "desc": "Tristan und Isolde (love’s longing and emptiness), Parsifal (the Grail), and Götterdämmerung (the Rhinemaidens’ lament).", "lines": [31, 42, 202, 266, 277]},
    {"id": "fire", "name": "Fire, Burning & Purification", "desc": "Sterile lust burning in Augustine’s Carthage and Buddha’s Fire Sermon, transmuted at the end into Dante’s refining flame.", "lines": [307, 308, 309, 427]},
    {"id": "thunder", "name": "The Thunder & Eastern Wisdom", "desc": "The Brihadaranyaka Upanishad’s threefold command (Datta, Dayadhvam, Damyata) and the final Sanskrit benediction Shantih.", "lines": [395, 399, 401, 411, 418, 432, 433]},
    {"id": "tarot", "name": "Tarot & Prophecy", "desc": "Madame Sosostris’s altered Tarot deck acting as the poem’s structural map, linking Part I to Parts III, IV, and V.", "lines": [43, 46, 47, 49, 51, 55, 312, 360]},
]

# Structured Sources Concordance (Boyer / Melancholy style)
SOURCES_CONCORDANCE = [
    {"author": "Jessie L. Weston", "work": "From Ritual to Romance (1920)", "cat": "Myth & Anthropology", "lines": [0, 46, 189, 385, 424], "note": "Eliot’s primary structural key: links the Arthurian Grail quest, Fisher King, and Tarot symbols to ancient fertility rituals."},
    {"author": "Sir James George Frazer", "work": "The Golden Bough (Adonis, Attis, Osiris)", "cat": "Myth & Anthropology", "lines": [0, 35, 55, 71, 328], "note": "Monumental study of dying-and-reviving vegetation gods (Adonis, Attis, Osiris, the Hanged God) and spring resurrection ceremonies."},
    {"author": "Dante Alighieri", "work": "The Divine Comedy (Inferno & Purgatorio)", "cat": "Classical & Medieval", "lines": [0, 63, 64, 293, 411, 427], "note": "Provides the dedication (il miglior fabbro), the undead London commuters (Inferno III–IV), La Pia (Purgatorio V), Ugolino’s locked prison (Inferno XXXIII), and Arnaut Daniel’s refining fire (Purgatorio XXVI)."},
    {"author": "William Shakespeare", "work": "The Tempest, Antony & Cleopatra, Hamlet, Coriolanus", "cat": "Elizabethan & English", "lines": [48, 77, 125, 128, 172, 192, 257, 416], "note": "The poem’s most frequent English source—especially Ariel’s drowning song (“Those are pearls”), Cleopatra’s burnished throne, Ophelia’s farewell, and broken Coriolanus."},
    {"author": "Richard Wagner", "work": "Tristan und Isolde, Götterdämmerung, Parsifal", "cat": "Modern & Opera", "lines": [31, 42, 202, 266, 277], "note": "Supplies the German operatic frame around the Hyacinth Girl, the Grail chorus via Verlaine, and the Rhinemaidens’ lament adapted for the Thames-Daughters."},
    {"author": "Charles Baudelaire", "work": "Les Fleurs du mal (1857)", "cat": "Modern & Opera", "lines": [60, 76], "note": "Invents the spectral modern city (“Fourmillante cité”) and indicts the reader directly (“Hypocrite lecteur!—mon semblable,—mon frère!”)."},
    {"author": "The Bible (KJV)", "work": "Ezekiel, Ecclesiastes, Psalms, Isaiah, Luke", "cat": "Biblical & Eastern", "lines": [20, 23, 182, 322, 360, 390, 425], "note": "Voices of desolation and exile—Ezekiel’s valley of dry bones, Ecclesiastes’s failing desire, Psalm 137’s exile by the rivers, Gethsemane, Emmaus, and Isaiah’s “set thine house in order.”"},
    {"author": "Brihadaranyaka Upanishad", "work": "Section V.2 (The Fable of the Thunder)", "cat": "Biblical & Eastern", "lines": [395, 401, 411, 418, 432, 433], "note": "Ancient Hindu scripture supplying the Sanskrit syllable DA (Datta, Dayadhvam, Damyata) and the closing benediction Shantih."},
    {"author": "Gautama Buddha", "work": "The Fire Sermon (Ādittapariyāya Sutta)", "cat": "Biblical & Eastern", "lines": [173, 308], "note": "Gives Part III its title and climactic refrain (“Burning burning burning burning”)—paired with St. Augustine as the meeting of Eastern and Western asceticism."},
    {"author": "St. Augustine of Hippo", "work": "Confessions (Book III & X)", "cat": "Biblical & Eastern", "lines": [307, 309], "note": "“To Carthage then I came” and “O Lord Thou pluckest me out”—the spiritual turning point of Part III."},
    {"author": "Ovid", "work": "Metamorphoses (Books III & VI)", "cat": "Classical & Medieval", "lines": [99, 203, 218], "note": "Tells both the rape and transformation of Philomela into the nightingale (Book VI) and the myth of Tiresias’s double sex and blindness (Book III, quoted in full in Eliot’s Latin note)."},
    {"author": "Petronius", "work": "Satyricon (§48)", "cat": "Classical & Medieval", "lines": [0], "note": "Provides the Latin-and-Greek epigraph of the Cumaean Sibyl hanging shrivelled in a jar, wishing only to die."},
    {"author": "Virgil", "work": "The Aeneid (Book I, 726)", "cat": "Classical & Medieval", "lines": [92], "note": "Supplies the gilded coffered ceilings (laquearia) of Queen Dido’s banquet hall, echoed in Part II’s dressing-room."},
    {"author": "Pervigilium Veneris", "work": "The Vigil of Venus (Anonymous Latin)", "cat": "Classical & Medieval", "lines": [428], "note": "Late classical spring hymn yielding “Quando fiam uti chelidon” (“When shall I become like the swallow?”)."},
    {"author": "Geoffrey Chaucer", "work": "The Canterbury Tales (General Prologue)", "cat": "Classical & Medieval", "lines": [1], "note": "Inverted in the very first line: Chaucer’s sweet, life-giving April becomes “the cruellest month.”"},
    {"author": "John Webster", "work": "The White Devil & The Devil’s Law-Case", "cat": "Elizabethan & English", "lines": [74, 118, 407], "note": "Jacobean tragic darkness: Cornelia’s dirge (“keep the wolf/Dog far hence”), “Is the wind in that door still?”, and the beneficent spider."},
    {"author": "Thomas Middleton", "work": "Women Beware Women & A Game at Chess", "cat": "Elizabethan & English", "lines": [77, 138], "note": "Provides Part II’s title and the disturbing image of a chess game masking betrayal and seduction."},
    {"author": "Thomas Kyd", "work": "The Spanish Tragedy (c. 1587)", "cat": "Elizabethan & English", "lines": [431], "note": "Hieronymo’s polyglot play-within-a-play (“Why then Ile fit you. Hieronymo’s mad againe”) mirrors The Waste Land’s own multilingual collage."},
    {"author": "Edmund Spenser", "work": "Prothalamion (1596)", "cat": "Elizabethan & English", "lines": [176, 183], "note": "Renaissance bridal hymn whose refrain (“Sweet Thames, run softly, till I end my song”) highlights the pollution and emptiness of the modern river."},
    {"author": "Andrew Marvell", "work": "To His Coy Mistress (1681)", "cat": "Elizabethan & English", "lines": [185, 196], "note": "“Time’s wingèd chariot” becomes the cold rattle of bones and the honking horns of modern London traffic."},
    {"author": "John Milton", "work": "Paradise Lost (Book IV, 140)", "cat": "Elizabethan & English", "lines": [98], "note": "“Sylvan scene”—Satan’s view of unfallen Eden before he corrupts it."},
    {"author": "John Day", "work": "The Parliament of Bees (c. 1607)", "cat": "Elizabethan & English", "lines": [197], "note": "“A noise of horns and hunting, which shall bring / Actaeon to Diana in the spring”—degraded into Sweeney visiting Mrs. Porter."},
    {"author": "Oliver Goldsmith", "work": "The Vicar of Wakefield (1766)", "cat": "Elizabethan & English", "lines": [253], "note": "“When lovely woman stoops to folly”—contrasts 18th-century tragic despair with the typist’s mechanical gramophone."},
    {"author": "Paul Verlaine", "work": "Parsifal (1886)", "cat": "Modern & Opera", "lines": [202], "note": "French Symbolist sonnet providing the radiant children’s voices singing in the dome."},
    {"author": "Gérard de Nerval", "work": "El Desdichado (1854)", "cat": "Modern & Opera", "lines": [429], "note": "“Le Prince d’Aquitaine à la tour abolie”—French Romantic sonnet of dispossession and ruined towers."},
    {"author": "Hermann Hesse", "work": "Blick ins Chaos (In Sight of Chaos, 1920)", "cat": "Modern & Opera", "lines": [366], "note": "Essay warning that half of Eastern Europe was reeling drunkenly toward chaos after WWI, inspiring the “hooded hordes.”"},
    {"author": "F. H. Bradley", "work": "Appearance and Reality (1893)", "cat": "Modern & Opera", "lines": [411], "note": "Idealist philosophy (subject of Eliot’s Harvard PhD thesis) describing every consciousness as a closed, private circle."},
    {"author": "Countess Marie Larisch", "work": "My Past (1913)", "cat": "Modern & Opera", "lines": [13], "note": "Memoir and personal conversations providing Marie’s childhood sledding memories in Part I."},
    {"author": "Sir Ernest Shackleton", "work": "South (1919)", "cat": "Modern & Opera", "lines": [360], "note": "Antarctic survival memoir describing the eerie hallucination of an extra companion walking beside exhausted explorers."},
    {"author": "J. A. Froude", "work": "History of England (Vol. VII)", "cat": "History & Topical", "lines": [279], "note": "Spanish ambassador De Quadra’s 1561 letter describing Queen Elizabeth and Robert Dudley (Leicester) flirting on the Thames."},
    {"author": "Aldous Huxley", "work": "Crome Yellow (1921)", "cat": "Modern & Opera", "lines": [43], "note": "Novel containing the disguised fortune-teller “Sesostris, the Sorceress of Ecbatana,” inspiring Madame Sosostris’s name."},
    {"author": "Gene Buck, Herman Ruby & Dave Stamper", "work": "“That Shakespearian Rag” (1912)", "cat": "History & Topical", "lines": [128], "note": "Popular American ragtime song echoed in Part II’s nervous dialogue."},
    {"author": "Sappho", "work": "Fragment 104a (Evening Star)", "cat": "Classical & Medieval", "lines": [221], "note": "Cited by Eliot in Note 221 for the “violet hour” bringing the sailor home from sea."},
]
