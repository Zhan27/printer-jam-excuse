"""The funniest one-line excuse your printer gave for jamming again: writes it to /output/entry.txt."""
from pathlib import Path

LINE = (
    "I'm not jammed, I'm on strike — you fed me a 47-page PDF at 8:59 "
    "and called it 'just one quick print,' Kevin."
)


def main():
    out = Path("/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd() / "output"
        out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
