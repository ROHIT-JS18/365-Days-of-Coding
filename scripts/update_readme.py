#!/usr/bin/env python3
"""Update the daily progress section in the repository README."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DAILY_DIR = ROOT / "Daily-Solutions"
README = ROOT / "README.md"

START = "<!-- DAILY_PROGRESS_START -->"
END = "<!-- DAILY_PROGRESS_END -->"
DAILY_TARGET = 5
YEARLY_TARGET = 365 * DAILY_TARGET

# Add or remove extensions here as your practice expands.
CODE_EXTENSIONS = {
    ".py", ".pyw", ".ipynb",
    ".sql",
    ".js", ".jsx", ".mjs", ".cjs",
    ".ts", ".tsx",
    ".java", ".c", ".h", ".cpp", ".hpp", ".cc",
    ".cs", ".go", ".rs", ".php", ".rb",
    ".swift", ".kt", ".kts",
    ".r", ".R", ".sh", ".bash",
    ".html", ".css",
    ".scala", ".pl", ".lua", ".dart",
}


def day_number(folder_name: str):
    match = re.fullmatch(r"Day-(\d{1,3})", folder_name, flags=re.IGNORECASE)
    return int(match.group(1)) if match else None


def count_solutions(day_folder: Path) -> int:
    """Count supported solution files, including files in nested folders."""
    return sum(
        1
        for path in day_folder.rglob("*")
        if path.is_file()
        and path.suffix in CODE_EXTENSIONS
        and not any(part.startswith(".") for part in path.relative_to(day_folder).parts)
    )


def build_progress_block() -> str:
    days = []
    if DAILY_DIR.exists():
        for folder in DAILY_DIR.iterdir():
            number = day_number(folder.name)
            if folder.is_dir() and number is not None:
                days.append((number, folder, count_solutions(folder)))

    days.sort(key=lambda item: item[0])
    total_questions = sum(count for _, _, count in days)
    completed_days = sum(1 for _, _, count in days if count >= DAILY_TARGET)
    started_days = sum(1 for _, _, count in days if count > 0)
    remaining_days = max(0, 365 - completed_days)

    question_pct = min(100, total_questions / YEARLY_TARGET * 100)
    day_pct = min(100, completed_days / 365 * 100)

    lines = [
        f"**Days completed:** {completed_days}/365  ",
        f"**Days started:** {started_days}  ",
        f"**Questions uploaded:** {total_questions}/{YEARLY_TARGET}  ",
        f"**Days remaining:** {remaining_days}  ",
        f"**Question target progress:** {question_pct:.1f}%  ",
        f"**Completed-day progress:** {day_pct:.1f}%",
        "",
        "| Day | Questions | Status | Solutions |",
        "|---|---:|---|---|",
    ]

    if not days:
        lines.append("| No daily folders yet | 0 | Waiting for Day-001 | — |")
    else:
        for number, folder, count in days:
            if count >= DAILY_TARGET:
                status = "✅ Completed"
            elif count > 0:
                status = "🔄 In progress"
            else:
                status = "⏳ Started — add solutions"
            relative_folder = folder.relative_to(ROOT).as_posix()
            link = f"[Day {number:03d}]({relative_folder}/)"
            # Link to the folder; GitHub will display its contents.
            lines.append(f"| {link} | {count}/5 | {status} | [Open folder]({relative_folder}/) |")

    lines.extend([
        "",
        f"> A day is counted as complete when it contains at least **{DAILY_TARGET} supported solution files**.",
    ])
    return "\n".join(lines)


def main() -> None:
    if not README.exists():
        raise FileNotFoundError(f"README not found: {README}")

    content = README.read_text(encoding="utf-8")
    if START not in content or END not in content:
        raise ValueError("README progress markers are missing. Keep both marker comments in README.md.")

    before, remainder = content.split(START, 1)
    _, after = remainder.split(END, 1)
    updated = before + START + "\n" + build_progress_block() + "\n" + END + after

    if updated != content:
        README.write_text(updated, encoding="utf-8")
        print("README.md progress section updated.")
    else:
        print("README.md is already up to date.")


if __name__ == "__main__":
    main()
