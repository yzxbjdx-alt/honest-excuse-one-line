"""Entry program for the make.fun contest "The Honest Excuse".

Running this file writes the one-line entry to /output/entry.txt,
creating the output directory first if it does not exist yet.
"""

from pathlib import Path

ENTRY = (
    "Honestly? I finished it Tuesday, then spent three days too "
    "embarrassed to admit I'd forgotten to press send."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote entry ({len(ENTRY)} characters) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
