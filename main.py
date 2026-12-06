"""Write the abandoned slice's single line to the entry file."""
from pathlib import Path as FilePath

ENTRY_LINE = (
    "Seven pizza slices vanished in minutes; then four adults held a summit over me,"
    " whispered 'don't be greedy,' and gave the job to the lid."
)  # one line, 138 characters


def write_entry() -> None:
    destination = FilePath("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":  # direct run writes the entry
    write_entry()
