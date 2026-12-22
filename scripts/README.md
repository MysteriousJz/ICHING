# Gnostic Book of Changes Scripts

These scripts parse James DeKorne's Gnostic Book of Changes HTML pages into structured JSON and print-ready HTML.

## Files

- `gnostic_data_model.py` - dataclasses for hexagrams, titles, lines, and sections
- `gnostic_config.py` - paths, translator normalization, and output naming helpers
- `gnostic_html_extractor.py` - BeautifulSoup parser for the source HTML pages
- `gnostic_json_generator.py` - JSON serialization and metadata helpers
- `gnostic_html_generator.py` - print-ready HTML and glossary rendering
- `gnostic_processor.py` - CLI entrypoint

## Requirements

- Python 3.10+
- `beautifulsoup4`
- `lxml` (optional, retained for compatibility)

## Usage

From the repository root:

```bash
python scripts/gnostic_processor.py --dir . --output output
```

Process one hexagram:

```bash
python scripts/gnostic_processor.py --number 56 --dir . --output output
```

Process a range:

```bash
python scripts/gnostic_processor.py --numbers 23,30,45,56 --dir . --output output
```

Process all matching hexagrams in a directory:

```bash
python scripts/gnostic_processor.py --dir ./GnosticBookOfChanges --output output
```

Formats:

- `--format json`
- `--format html`
- `--format both`

Outputs:

- `output/hexagram_56_transition.json`
- `output/html/hexagram_56_transition.html`
- `output/all_hexagrams.json`
- `output/metadata.json`
- `output/glossary.html`

## Classical anthology builder

Generate the three requested print-ready anthology files with no glossary:

```bash
python scripts/process_classics_collections.py --output output
```

Outputs:

- `output/daodejing_collection.html`
- `output/yijing_commentaries_anthology.html`
- `output/tcm_classics_collection.html`

## Composite hexagram editions

Build source/translation work packets (requires `pypinyin`):

```bash
python scripts/build_hexagram_translation_data.py --numbers 1-8
```

Assemble and validate completed translation JSON files:

```bash
python scripts/assemble_hexagram_editions.py --numbers 1,2,3
python scripts/validate_hexagram_editions.py --numbers 1,2,3
```

Supporting files:

- `hexagram_structure.py` — King Wen sequence and structural trigram labels
- `build_hexagram_translation_data.py` — source/pinyin packet builder
- `assemble_hexagram_editions.py` — DeKorne + Chinese commentary composite builder
- `validate_hexagram_editions.py` — source coverage and format checks
- `build_hexagram_index.py` — structural navigation index in `周易/en/README.md`

See `HEXAGRAM_EDITION_STATUS.md` for the canonical format and resume point.

Forest annotations are aligned label-first because some volumes swap rows or print variant verses. A strong verse match is used only when the target label is absent or wrong. Substantial base/annotated verse differences are marked as source variants; missing annotated rows are marked as source gaps, never silently filled.
