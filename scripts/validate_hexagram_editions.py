"""Validate source coverage and structure of composite hexagram editions."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--numbers", required=True)
    parser.add_argument("--data-dir", type=Path, default=Path("/tmp/hexagram_translation_data"))
    parser.add_argument("--repo-root", type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()

    failures = []
    for token in args.numbers.split(","):
        number = int(token)
        packet = json.loads((args.data_dir / f"hex_{number:02d}.json").read_text(encoding="utf-8"))
        translation = json.loads((args.data_dir / f"en_{number:02d}.json").read_text(encoding="utf-8"))
        path = args.repo_root / "周易" / "en" / f"hexagram_{number:02d}.en.md"
        if not path.exists():
            failures.append(f"#{number}: missing output")
            continue
        text = path.read_text(encoding="utf-8")

        if not text.startswith(f"# #{number} "):
            failures.append(f"#{number}: wrong structural title")
        if text.count("## NOTES & PARAPHRASES") != 1:
            failures.append(f"#{number}: DeKorne NOTES & PARAPHRASES missing/duplicated")
        if text.count("### #") < 64:
            failures.append(f"#{number}: fewer than 64 transformation headings")
        for field, expected in [
            ("**ZH (verse):**", 64), ("**PY (verse):**", 64), ("**EN (verse):**", 64),
            ("**ZH (annotation):**", 64), ("**PY (annotation):**", 64),
            ("**EN (annotation):**", 64), ("**Reading key:**", 64),
        ]:
            actual = text.count(field)
            if actual != expected:
                failures.append(f"#{number}: {field} count {actual}, expected {expected}")

        for source, item in zip(packet["forest"], translation["forest"]):
            index = source["index"]
            expected_heading = f"### #{number} → #{source['target']} "
            if expected_heading not in text:
                failures.append(f"#{number} Forest {index}: wrong/missing target heading {expected_heading.strip()}")
            if source["zh_verse"] not in text or source["zh_annotation"] not in text:
                failures.append(f"#{number} Forest {index}: source Chinese missing/changed")
            for key in ("verse_en", "annotation_en", "reading_key"):
                if not item.get(key, "").strip():
                    failures.append(f"#{number} Forest {index}: empty {key}")
            han = len(re.findall(r"[\u4e00-\u9fff]", source["zh_annotation"]))
            words = len(item["annotation_en"].split())
            if han and words / han < 0.35:
                failures.append(f"#{number} Forest {index}: likely abridged annotation ({words} words/{han} Han)")

        for section in packet["sections"]:
            name = section["section"]
            if name == "京氏易傳":
                if not translation["jing"].get("en", "").strip():
                    failures.append(f"#{number}: empty Jing translation")
            elif name == "周易注":
                if len(translation["wang_bi"]) != len(section["entries"]):
                    failures.append(f"#{number}: Wang Bi count mismatch")
                if any(not item.get("en", "").strip() for item in translation["wang_bi"]):
                    failures.append(f"#{number}: empty Wang Bi translation")
            elif name == "文言":
                if len(translation["wenyan"]) != len(section["entries"]):
                    failures.append(f"#{number}: Wenyan count mismatch")
            for entry in section["entries"]:
                if entry["zh"] not in text or entry["py"] not in text:
                    failures.append(f"#{number} {name}: source/pinyin missing")

        english_json = json.dumps(translation, ensure_ascii=False)
        for pattern, label in [
            (r"\bHeaven\b|\bheaven\b", "Heaven/heaven"),
            (r"\bEarth\b", "Earth"),
        ]:
            if re.search(pattern, english_json):
                failures.append(f"#{number}: unnormalized term: {label}")
        print(f"#{number}: checked 64 Forest transformations, {len(packet['sections'])} source sections")

    if failures:
        print("FAILURES:")
        for failure in failures:
            print(" -", failure)
        return 1
    print("ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
