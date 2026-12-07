"""Validate the frozen source, batch manifest, and translation overlays."""
import csv
import hashlib
import json
from pathlib import Path
import re
import sys


BASELINE_HASH = "ce9fefa374737b0d40af7dca586100feae3feba870fe4b2f4b134572d0f81088"
# shortcut: recognizes observed directives and format specifiers; extend against a new extraction.
CONTROL = re.compile(
    r"\r|\n|\\n|#n|#FontColorB|#(?:Font\w+|Icon)\[[^\]\r\n]*\]"
    r"|%%|%\d*(?:\.\d+)?[sduf]"
)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_tsv(path, header):
    with path.open(encoding="utf-8", newline="") as stream:
        reader = csv.reader(stream, delimiter="\t", strict=True)
        require(next(reader, None) == header, f"{path}: unexpected header")
        for row in reader:
            require(len(row) == len(header), f"{path}:{reader.line_num}: wrong column count")
            yield row


def verify():
    source = Path("nv_all_text_jp_zh.json").read_bytes()
    require(hashlib.sha256(source).hexdigest() == BASELINE_HASH, "Source baseline SHA-256 changed")
    entries = json.loads(source)["entries"]
    positions = {entry["stable_id"]: index for index, entry in enumerate(entries, start=1)}
    require(len(entries) == len(positions) == 27295, "Unexpected source or unique ID count")
    controls = {}
    for entry in entries:
        stable_id = entry["stable_id"]
        tokens = CONTROL.findall(entry["jp"])
        require([token for token in tokens if token != "%%"] == entry["controls"],
                f"{stable_id}: source controls differ from scanner")
        controls[stable_id] = tokens

    batches = {}
    cursor = 1
    manifest = Path("analysis/batches.tsv")
    for batch, first, last, count, label, state in read_tsv(
        manifest, ["batch_id", "start", "end", "count", "source", "state"]
    ):
        start, end = int(first), int(last)
        require(re.fullmatch(r"[A-Z]+-\d{3}", batch) and batch not in batches,
                f"{batch}: invalid or duplicate batch ID")
        require(start == cursor and start <= end <= len(entries) and end - start + 1 == int(count),
                f"{batch}: invalid range or count, expected start at {cursor}")
        require(label.strip() and state in {"pilot", "translate", "inspect"},
                f"{batch}: missing source or invalid state")
        batches[batch] = (start, end, state)
        cursor = end + 1
    require(cursor == len(entries) + 1, "Batch manifest does not cover the complete corpus")

    translated = 0
    for path in sorted(Path("tsv").glob("*.tsv")):
        require(path.stem in batches, f"{path}: unknown batch")
        start, end, state = batches[path.stem]
        require(state != "inspect", f"{path}: batch mapping is pending inspection")
        previous = start - 1
        for stable_id, target in read_tsv(path, ["stable_id", "zh"]):
            position = positions.get(stable_id, 0)
            require(start <= position <= end, f"{path}: {stable_id} is outside the batch")
            require(previous < position, f"{path}: duplicate or out-of-order ID {stable_id}")
            require(target.strip() and "\x00" not in target,
                    f"{path}: blank translation or NUL at {stable_id}")
            require(CONTROL.findall(target) == controls[stable_id],
                    f"{path}: changed control sequence at {stable_id}")
            previous = position
            translated += 1
    print(f"Verified {len(entries):,} source positions, {len(batches)} batches, "
          f"and {translated:,} submitted translations.")


if __name__ == "__main__":
    try:
        verify()
    except (csv.Error, OSError, ValueError) as error:
        sys.exit(str(error))
