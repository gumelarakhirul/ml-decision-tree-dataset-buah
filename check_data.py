"""Check the input data without fitting models or changing files."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_rows(filename, required):
    with (ROOT / filename).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = set(required).difference(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{filename}: missing columns {sorted(missing)}")
        rows = list(reader)
    if not rows:
        raise ValueError(f"{filename}: empty dataset")
    for number, row in enumerate(rows, 2):
        if None in row or any(not (row[key] or "").strip() for key in required):
            raise ValueError(f"{filename}: incomplete record {number}")
    return rows


def main():
    features = ["kulit_buah", "warna", "ukuran", "tekstur"]
    rows = read_rows("dataset_buah_klasifikasi.csv", features + ["no", "kelas"])
    groups = {}
    ids = set()
    labels = set()
    for row in rows:
        if row["no"] in ids:
            raise ValueError("Duplicate record number")
        ids.add(row["no"])
        key = tuple(row[f].strip().casefold() for f in features)
        groups.setdefault(key, set()).add(row["kelas"])
        labels.add(row["kelas"])
    if labels != {"Aman", "Berbahaya"}:
        raise ValueError("Expected both fruit classes")
    print("Distinct feature vectors:", len(groups))
    print("Conflicting vectors:", sum(len(v) > 1 for v in groups.values()))


if __name__ == "__main__":
    main()
