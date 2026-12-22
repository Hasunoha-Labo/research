"""Recompute reading matches from the development fixture's grouped counts."""
import csv
from pathlib import Path


def check():
    rows = {}
    with Path(__file__).with_name("counts.csv").open(encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            n, rank, auto, count = map(int, (row["errors"], row["reading_rank"],
                                             row["auto_apply"], row["count"]))
            key = n, rank, auto
            if (key in rows or n not in range(4) or rank not in range(9)
                    or auto not in (0, 1) or count <= 0):
                raise ValueError(f"Invalid or duplicate row: {row}")
            rows[key] = count

    def matches(errors):
        counts = [(rank, auto, size) for (n, rank, auto), size in rows.items() if n in errors]
        return (sum(s for _, _, s in counts),
                sum(s for r, _, s in counts if r == 1),
                sum(s for r, _, s in counts if 1 <= r <= 3),
                sum(s for _, a, s in counts if a))

    expected = [(339, 339, 339, 0), (226, 164, 209, 186),
                (226, 139, 170, 208), (226, 105, 142, 223)]
    for n, target in enumerate(expected):
        observed = matches([n])
        if observed != target:
            raise ValueError(f"Mismatch for {n} errors: {observed} vs {target}")
    clean, _, _, changed = matches([0])
    print(f"Clean inputs auto-corrected: {changed}/{clean}")
    total, top1, top3, _ = matches([1, 2, 3])
    print(f"Top 1: {top1}/{total} ({top1/total:.1%})")
    print(f"Top 3: {top3}/{total} ({top3/total:.1%})")


if __name__ == "__main__":
    check()
