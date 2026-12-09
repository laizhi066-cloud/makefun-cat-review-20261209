"""Cat's One-Line Review entry: one line, written to /output/entry.txt."""
from pathlib import Path

# 126 chars, single line.
ENTRY = "He calls it a career. I call it leaving the warm laptop for eight hours to earn the salmon he hands me. Generous. Wrong. Mine."

def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
