"""Build source-aligned translation work packets for composite hexagram editions.

The packets contain verbatim Chinese, generated pinyin, structural titles, and
existing English commentary drafts where available. They are intermediate JSON
files; the final editions are assembled separately from human/agent translations.
"""

from __future__ import annotations

import argparse
import difflib
import html
import json
from pathlib import Path
import re
import sys

from pypinyin import pinyin, Style

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from config import REPO_ROOT, load_hexagram_mapping, resolve_source_file
from forest_of_fates_commentary import _canonical_name, load_forest_commentaries
from html_extractor import extract_hexagram_from_html
from hexagram_structure import TRIGRAMS, structural_title as title


def py(text: str) -> str:
    result = " ".join(item[0] for item in pinyin(text, style=Style.TONE, neutral_tone_with_five=True))
    return re.sub(r" ([。，；：？！、「」…—《》（）])", r"\1", result)


def plain(fragment: str) -> str:
    return " ".join(html.unescape(re.sub(r"<[^>]+>", "", fragment)).split())


def verse_similarity(verse: str, annotation: str) -> float:
    verse_han = "".join(re.findall(r"[\u4e00-\u9fff]", verse))
    annotation_han = "".join(re.findall(r"[\u4e00-\u9fff]", annotation))
    # The verse opens the annotated row; collation and image commentary follow.
    prefix = annotation_han[: len(verse_han) + 8]
    return difflib.SequenceMatcher(None, verse_han, prefix).ratio() if verse_han else 0.0


def align_forest_rows(items, raw_rows, expected_names):
    """Preserve target labels first; use verse evidence only for missing labels."""
    assignments = [None] * len(items)
    used_rows = set()

    # A labeled annotation is primary evidence, even when its verse differs
    # from the compiled base text. Such variants must be flagged, not "fixed".
    for i, item in enumerate(items):
        candidates = []
        for j, (label, annotation) in enumerate(raw_rows):
            if j not in used_rows and label == expected_names[i]:
                candidates.append((verse_similarity(item.text, annotation), j))
        if candidates:
            similarity, j = max(candidates)
            assignments[i] = (j, similarity)
            used_rows.add(j)

    # A missing or demonstrably wrong label may be recovered only by a strong
    # verse match among rows not already claimed by their own labeled target.
    for i, item in enumerate(items):
        if assignments[i] is not None:
            continue
        candidates = []
        for j, (_, annotation) in enumerate(raw_rows):
            if j not in used_rows:
                similarity = verse_similarity(item.text, annotation)
                if similarity >= 0.55:
                    candidates.append((similarity, j))
        if candidates:
            similarity, j = max(candidates)
            assignments[i] = (j, similarity)
            used_rows.add(j)

    unmatched = [
        {"row": j + 1, "label": raw_rows[j][0], "text": raw_rows[j][1]}
        for j in range(len(raw_rows))
        if j not in used_rows and raw_rows[j][0] is not None
    ]
    return assignments, unmatched


def existing_rows(fragment: str) -> dict[str, str]:
    result = {}
    for role, text in re.findall(
        r'<div class="text-row"><div class="translator">(.*?)</div><div class="text">(.*?)</div></div>',
        fragment,
        re.S,
    ):
        result[plain(role)] = plain(text)
    return result


def existing_topic_drafts(output_html: str, marker: str) -> list[dict[str, object]]:
    start = output_html.find(f"<h2>{marker}")
    if start < 0:
        return []
    end = output_html.find("<h2>", start + 4)
    if end < 0:
        end = len(output_html)
    section = output_html[start:end]
    drafts = []
    for match in re.finditer(r"<h3>(.*?)</h3>(.*?)(?=<h3>|\Z)", section, re.S):
        drafts.append({"heading": plain(match.group(1)), **existing_rows(match.group(2))})
    return drafts


def existing_forest_drafts(output_html: str) -> list[dict[str, str]]:
    start = output_html.find("<h2>焦氏易林")
    if start < 0:
        return []
    section = output_html[start:]
    drafts = []
    for match in re.finditer(
        r'<div class="line-block"><h4>(.*?)</h4>(.*?)(?=<div class="line-block">|</section>)',
        section,
        re.S,
    ):
        drafts.append({"heading": plain(match.group(1)), **existing_rows(match.group(2))})
    return drafts


def build_packet(repo_root: Path, number: int, commentaries) -> dict[str, object]:
    source_path = resolve_source_file(repo_root, number)
    extracted = extract_hexagram_from_html(source_path, number)
    raw_rows = commentaries[number]
    if len(extracted.transformations) != 64:
        raise ValueError(f"Hexagram {number}: expected 64 Forest verses")

    mapping = load_hexagram_mapping(repo_root)["hexagrams"]
    name_to_number = {
        _canonical_name(entry["chinese_name"]): int(key)
        for key, entry in mapping.items()
    }
    source_name = _canonical_name(extracted.name)
    # The verse sequence is self first, then the other hexagrams in King Wen
    # order. The compiled HTML titles do not reliably follow this sequence.
    expected_names = [source_name] + [
        _canonical_name(mapping[str(target)]["chinese_name"])
        for target in range(1, 65)
        if target != number
    ]

    output_candidates = [
        path for path in (repo_root / "output").glob(f"hexagram_{number:02d}_*.html")
        if path.suffix == ".html"
    ]
    output_html = output_candidates[0].read_text(encoding="utf-8") if output_candidates else ""
    forest_drafts = existing_forest_drafts(output_html)

    sections = []
    for section, lines in extracted.sections.items():
        if lines:
            sections.append({
                "section": section,
                "entries": [{"zh": line, "py": py(line)} for line in lines],
            })

    transformations = []
    assignments, unmatched_annotations = align_forest_rows(
        extracted.transformations, raw_rows, expected_names
    )
    for index, (item, target_name, assignment) in enumerate(
        zip(extracted.transformations, expected_names, assignments), 1
    ):
        annotation_present = assignment is not None
        if annotation_present:
            raw_index, score = assignment
            annotation = raw_rows[raw_index][1]
        else:
            score = 0.0
            annotation = item.text
        target = name_to_number[target_name]
        draft = forest_drafts[index - 1] if index <= len(forest_drafts) else {}
        transformations.append({
            "index": index,
            "target": target,
            "target_title": title(target),
            "zh_verse": item.text,
            "py_verse": py(item.text),
            "zh_annotation": annotation,
            "py_annotation": py(annotation),
            "annotation_present": annotation_present,
            "annotation_match_score": round(score, 4),
            "existing_translation": draft.get("Philologist", ""),
            "existing_summary": draft.get("Commentator", ""),
        })

    return {
        "number": number,
        "title": title(number),
        "symbol": extracted.symbol,
        "source_file": str(source_path.relative_to(repo_root)),
        "dekorne_output": str(output_candidates[0].relative_to(repo_root)) if output_candidates else "",
        "sections": sections,
        "existing_wenyan": existing_topic_drafts(output_html, "文言"),
        "existing_jing": existing_topic_drafts(output_html, "京氏易傳"),
        "forest": transformations,
        "unmatched_annotations": unmatched_annotations,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--numbers", default="1-64", help="Range such as 1-8 or list such as 1,3,5")
    parser.add_argument("--output", type=Path, default=Path("/tmp/hexagram_translation_data"))
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    args = parser.parse_args()

    if "-" in args.numbers:
        first, last = (int(value) for value in args.numbers.split("-", 1))
        numbers = list(range(first, last + 1))
    else:
        numbers = [int(value) for value in args.numbers.split(",") if value]

    args.output.mkdir(parents=True, exist_ok=True)
    commentaries = load_forest_commentaries(args.repo_root)
    for number in numbers:
        packet = build_packet(args.repo_root, number, commentaries)
        path = args.output / f"hex_{number:02d}.json"
        path.write_text(json.dumps(packet, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"{path}: {len(packet['sections'])} source sections, 64 Forest transformations")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
