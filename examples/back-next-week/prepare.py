"""Assemble just the files available to a new conversation. No API calls."""
import argparse
from pathlib import Path
import shutil

EXAMPLE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="A new folder outside this repository")
    parser.add_argument("--start", choices=["field", "plain", "beginning"], default="field",
                        help="Field or plain week-one handoff, or the original week-one inputs")
    args = parser.parse_args()
    output = args.folder.expanduser().resolve()
    if EXAMPLE.parents[1] in [output, *output.parents]:
        parser.error("Use a new folder outside the repository so the answer stays out of view.")
    files = {name: EXAMPLE / "project" / name
             for name in ["meeting-01.md", "times.csv", "paper.md"]}
    if args.start != "beginning":
        handoff = EXAMPLE / "runs" / args.start / "week-1"
        files["paper.md"] = handoff / "paper.md"
        if args.start == "field":
            files["review.md"] = handoff / "review.md"
        for name in ["meeting-02.md", "bookings.csv"]:
            files[name] = EXAMPLE / "week-2" / name
    if any(not p.is_file() or p.is_symlink() for p in files.values()):
        parser.error("Missing input. Start from a clean copy of the example.")
    if output.exists():
        parser.error("The destination already exists. Choose a new folder.")
    output.mkdir(parents=True)
    for name, src in files.items():
        shutil.copyfile(src, output / name)
    print(f"Open {output} in a fresh chat. You have {len(files)} project files.")


if __name__ == "__main__":
    main()
