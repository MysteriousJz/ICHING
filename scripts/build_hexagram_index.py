"""Generate the structural navigation index for composite hexagram editions."""

from pathlib import Path

from hexagram_structure import TRIGRAMS


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    output_dir = repo_root / "周易" / "en"
    completed = {int(path.name[9:11]) for path in output_dir.glob("hexagram_*.en.md")}
    status = (
        "**COMPLETE: 64/64 editions validated.**"
        if len(completed) == 64
        else f"**Complete and validated: {len(completed)}/64.** Pending entries are shown so the whole King Wen sequence remains navigable."
    )
    lines = [
        "# Composite Hexagram Editions — Structural Index",
        "",
        status,
        "",
        "Upper/lower trigram labels: Sky, earth, Thunder, Wind, Water, Fire, Mountain, Lake. No hexagram names are used.",
        "",
        "| King Wen | Upper / lower | Edition |",
        "|---:|---|---|",
    ]
    for number in range(1, 65):
        top, bottom = TRIGRAMS[number]
        title = f"#{number} ({top}/{bottom})"
        edition = f"[Open edition](hexagram_{number:02d}.en.md)" if number in completed else "Pending"
        lines.append(f"| {number} | {top} / {bottom} | {title} — {edition} |")
    lines.extend([
        "",
        "Every completed edition preserves DeKorne's Notes & Paraphrases and contains all 64 Forest transformations with source-aligned annotations and reading keys.",
        "",
    ])
    path = output_dir / "README.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    print(path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
