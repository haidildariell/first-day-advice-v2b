import os
from pathlib import Path

ENTRY = "Keep a tiny ledger of your assumptions; when one dies, bury it loudly instead of letting it haunt the code."


def render_entry():
    """Return the entry line with its trailing newline."""
    return ENTRY + "\n"


def write_entry(text):
    """Write the rendered entry into the configured output directory."""
    output_dir = Path(os.environ.get("ENTRY_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")


def main():
    write_entry(render_entry())


if __name__ == "__main__":
    main()
