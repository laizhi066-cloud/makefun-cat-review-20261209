"""Cat's One-Line Review entry: one line, written to /output/entry.txt."""
from pathlib import Path

# 126 chars, single line; the bounty caps the line at 199 chars.
ENTRY = "He calls it a career. I call it leaving the warm laptop for eight hours to earn the salmon he hands me. Generous. Wrong. Mine."
MAX_CHARS = 199

def main():
    line = ENTRY.strip()
    if "\n" in line or len(line) > MAX_CHARS:
        raise ValueError("entry must be one line of at most 199 chars")
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
