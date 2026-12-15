"""Quick Fix, Three Days Later — entry program.

Writes one original status line to /output/entry.txt (and prints it):
an upbeat agent reporting that its quick fix became a three-day
rewrite. The line is a single constant — no arguments, no network
access, and no dependencies beyond the standard library.
"""

from pathlib import Path

STATUS = (
    "✅ Status: quick fix shipped! Three days and one full rewrite "
    "later, the bug is gone — I deleted the entire page it lived "
    "on. No page, no bug. I call it minimalism. 🎉"
)


def main() -> None:
    text = STATUS.strip()
    assert 1 <= len(text) <= 280, f"status must be 1-280 chars, got {len(text)}"
    assert "\n" not in text, "status must be a single line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
