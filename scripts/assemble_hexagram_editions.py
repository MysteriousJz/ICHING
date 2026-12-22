"""Assemble composite English/Chinese/pinyin editions for the 64 hexagrams.

Inputs are source packets from build_hexagram_translation_data.py and matching
translation JSON files. DeKorne's existing English output is retained as the
comparative base; only the terminology explicitly requested by Joey is changed.
"""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
import re
import sys

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from hexagram_structure import TRIGRAMS

BASE_HEADINGS = {"Judgment", "The Image", "COMMENTARY", "NOTES & PARAPHRASES", "Lines 1-6"}
SECTION_ENGLISH = {
    "判斷辭": "Judgment",
    "彖傳": "Tuan Commentary",
    "象傳": "Image Commentary",
    "爻辭": "Line Texts and Image Commentary",
    "文言": "Wenyan Commentary",
    "京氏易傳": "Jing Fang's Yi Tradition",
    "周易注": "Wang Bi's Commentary",
}


def plain(fragment: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def normalize_terms(text: str) -> str:
    replacements = [
        (r"\bHeaven\b", "Sky"), (r"\bheaven\b", "sky"),
        (r"\bEarth\b", "earth"),
        (r"\bYang\b", "Day"), (r"\byang\b", "day"),
        (r"\bYin\b", "Night"), (r"\byin\b", "night"),
    ]
    for pattern, replacement in replacements:
        text = re.sub(pattern, replacement, text)
    return text


def dekorne_markdown(output_html: str) -> str:
    subtitle = re.search(r'<p class="subtitle">(.*?)</p>', output_html, re.S)
    parts = []
    if subtitle:
        parts.append(f"*{plain(subtitle.group(1))}*")

    chunks = re.split(r'<section class="major-section">', output_html)
    for chunk in chunks:
        heading = re.search(r"<h2>(.*?)</h2>", chunk, re.S)
        if not heading:
            continue
        heading_text = plain(heading.group(1))
        if heading_text not in BASE_HEADINGS:
            continue
        chunk = re.sub(
            r'<div class="text-row"><div class="translator">(.*?)</div><div class="text">(.*?)</div></div>',
            lambda m: f"\n\n**{plain(m.group(1))}:** {plain(m.group(2))}\n",
            chunk,
            flags=re.S,
        )
        for level in (2, 3, 4):
            chunk = re.sub(
                rf"<h{level}>(.*?)</h{level}>",
                lambda m, level=level: f"\n\n{'#' * (level + 1)} {plain(m.group(1))}\n",
                chunk,
                flags=re.S,
            )
        chunk = re.sub(r"<[^>]+>", "", chunk)
        chunk = html.unescape(chunk)
        chunk = re.sub(r"[ \t]+", " ", chunk)
        chunk = re.sub(r"\n{3,}", "\n\n", chunk).strip()
        parts.append(chunk)
    return normalize_terms("\n\n".join(parts))


def entry_block(entry: dict[str, str], english: str = "", context: str = "") -> str:
    result = f"**ZH:** {entry['zh']}\n**PY:** {entry['py']}"
    if english:
        result += f"\n**EN:** {english}"
    if context:
        result += f"\n**Context:** {context}"
    return result


def assemble(packet: dict, translation: dict, output_html: str) -> str:
    number = packet["number"]
    title = packet["title"]
    lines = [
        f"# {title}",
        "",
        "Status: complete composite edition; 64/64 Forest transformations.",
        "Terminology: yin = night; yang = day; Heaven = Sky; Earth = earth. Trigrams are identified structurally as Sky, earth, Thunder, Wind, Water, Fire, Mountain, and Lake.",
        f"Sources: `{packet['source_file']}`; `{packet['dekorne_output']}`; the four source collections mapped in `hexagram_file_mapping.json`.",
        "",
        "## 1. DeKorne Comparative Edition — Base Translations and Notes",
        "",
        "*Base English is preserved; only Joey's requested term replacements and Markdown formatting are applied. The structural title above replaces the former name-based title.*",
        "",
        dekorne_markdown(output_html),
        "",
        "## 2. Canonical Source Texts — Chinese and Pinyin",
        "",
        "English for the Judgment, Image, and line texts appears in the comparative edition above. Wenyan, where present, is translated entry-by-entry below.",
    ]

    wenyan = translation.get("wenyan", [])
    wenyan_index = 0
    for section in packet["sections"]:
        name = section["section"]
        if name in {"京氏易傳", "周易注"}:
            continue
        lines.extend(["", f"### {SECTION_ENGLISH[name]} ({name})", ""])
        for entry in section["entries"]:
            if name == "文言":
                item = wenyan[wenyan_index]
                wenyan_index += 1
                lines.append(entry_block(entry, item["en"], item.get("context", "")))
            else:
                lines.append(entry_block(entry))
            lines.append("")

    jing_section = next(s for s in packet["sections"] if s["section"] == "京氏易傳")
    jing = translation["jing"]
    lines.extend(["", "## 3. Jing Fang's Yi Tradition (京氏易傳)", ""])
    for entry in jing_section["entries"]:
        lines.append(entry_block(entry, jing["en"], jing.get("context", "")))
        lines.append("")

    wang_section = next(s for s in packet["sections"] if s["section"] == "周易注")
    lines.extend(["", "## 4. Wang Bi's Commentary (周易注)", ""])
    for index, entry in enumerate(wang_section["entries"], 1):
        item = translation["wang_bi"][index - 1]
        lines.extend([f"### Entry {index}", "", entry_block(entry, item["en"], item.get("context", "")), ""])

    lines.extend(["", "## 5. Forest of Fates (焦氏易林) — All 64 Transformations", ""])
    for source, item in zip(packet["forest"], translation["forest"]):
        target = source["target"]
        top, bottom = TRIGRAMS[target]
        lines.extend([
            f"### #{number} → #{target} ({TRIGRAMS[number][0]}/{TRIGRAMS[number][1]} → {top}/{bottom})",
            "",
            f"**ZH (verse):** {source['zh_verse']}",
            f"**PY (verse):** {source['py_verse']}",
            f"**EN (verse):** {item['verse_en']}",
            "",
            f"**ZH (annotation):** {source['zh_annotation']}",
            f"**PY (annotation):** {source['py_annotation']}",
            f"**EN (annotation):** {item['annotation_en']}",
            "",
            f"**Reading key:** {item['reading_key']}",
        ])
        if not source.get("annotation_present", True):
            lines.append("**Source note:** the annotated volume has no separate row for this transformation; only the verse is present. No annotation has been invented.")
        elif source.get("annotation_match_score", 1.0) < 0.35:
            lines.append("**Source variant:** the compiled base verse and the annotated row's verse differ substantially. Both are preserved: EN (verse) follows the base; EN (annotation) follows the annotated row.")
        if item.get("figures_and_terms"):
            lines.append(f"**Figures and terms:** {item['figures_and_terms']}")
        if item.get("uncertain"):
            lines.append(f"**Uncertain:** {item['uncertain']}")
        lines.append("")

    uncertain = [item for item in translation["forest"] if item.get("uncertain")]
    annotations_present = sum(bool(source.get("annotation_present", True)) for source in packet["forest"])
    lines.extend([
        "## Translator's Note",
        "",
        f"- Coverage: 64/64 Forest verses; {annotations_present}/64 annotated rows present in the source (gaps are explicitly marked); {len(translation['wang_bi'])} Wang Bi entries; one complete Jing Fang entry; Wenyan entries: {len(wenyan)}.",
        f"- Forest uncertainty flags: {len(uncertain)}. Each is attached to its transformation rather than silently resolved.",
        "- `○` collation remarks in the Chinese annotation are retained; meaningful variants are represented in the English annotation. The reading key distinguishes trigram-image evidence from historical/cultural explanation and from the translator's uncertainty.",
        "- DeKorne's comparative English remains a separate voice: it is not presented as a translation of Jing Fang, Wang Bi, or Jiao Yanshou.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--numbers", required=True, help="Comma-separated hexagram numbers")
    parser.add_argument("--data-dir", type=Path, default=Path("/tmp/hexagram_translation_data"))
    parser.add_argument("--repo-root", type=Path, default=SCRIPT_DIR.parent)
    args = parser.parse_args()

    output_dir = args.repo_root / "周易" / "en"
    output_dir.mkdir(parents=True, exist_ok=True)
    for token in args.numbers.split(","):
        number = int(token)
        packet = json.loads((args.data_dir / f"hex_{number:02d}.json").read_text(encoding="utf-8"))
        translation = json.loads((args.data_dir / f"en_{number:02d}.json").read_text(encoding="utf-8"))
        output_html = (args.repo_root / packet["dekorne_output"]).read_text(encoding="utf-8")
        text = assemble(packet, translation, output_html)
        path = output_dir / f"hexagram_{number:02d}.en.md"
        path.write_text(text, encoding="utf-8")
        print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
