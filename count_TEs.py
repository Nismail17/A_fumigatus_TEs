#!/usr/bin/env python3
"""
Count transposable elements in EDTA GFF3 annotation files.

Usage:
    python count_TEs.py genome1.EDTA.TEanno.gff3 [genome2.EDTA.TEanno.gff3 ...]

Counts repeat_region features (top-level TE annotations) by Classification.
Works on both final EDTA output and intermediate raw GFF3 files.
"""

import sys
import os
from collections import defaultdict


def parse_attributes(attr_str):
    attrs = {}
    for field in attr_str.strip().split(";"):
        if "=" in field:
            key, val = field.split("=", 1)
            attrs[key] = val
    return attrs


def count_tes_in_gff3(filepath):
    counts = defaultdict(int)
    total = 0
    with open(filepath) as fh:
        for line in fh:
            if line.startswith("#"):
                continue
            parts = line.rstrip("\n").split("\t")
            if len(parts) < 9:
                continue
            feature_type = parts[2]
            # Only count top-level TE annotations, not sub-features
            if feature_type != "repeat_region":
                continue
            attrs = parse_attributes(parts[8])
            classification = attrs.get("Classification", "Unknown")
            counts[classification] += 1
            total += 1
    return counts, total


def print_table(genome_name, counts, total):
    print(f"\n{'=' * 60}")
    print(f"Genome: {genome_name}")
    print(f"{'=' * 60}")
    print(f"{'Classification':<30} {'Count':>8} {'% Total':>8}")
    print(f"{'-' * 50}")

    # Group by class (e.g., LTR, TIR, LINE) for subtotals
    class_totals = defaultdict(int)
    for classification, count in counts.items():
        top_class = classification.split("/")[0] if "/" in classification else classification
        class_totals[top_class] += count

    # Print sorted by class then superfamily
    for classification in sorted(counts.keys()):
        pct = counts[classification] / total * 100 if total > 0 else 0
        print(f"  {classification:<28} {counts[classification]:>8} {pct:>7.1f}%")

    print(f"{'-' * 50}")
    print(f"\nSubtotals by class:")
    for cls in sorted(class_totals.keys()):
        pct = class_totals[cls] / total * 100 if total > 0 else 0
        print(f"  {cls:<28} {class_totals[cls]:>8} {pct:>7.1f}%")

    print(f"{'-' * 50}")
    print(f"  {'TOTAL':<28} {total:>8}")


def main():
    if len(sys.argv) < 2:
        print("Usage: python count_TEs.py <file1.gff3> [file2.gff3 ...]")
        sys.exit(1)

    all_results = []
    for filepath in sys.argv[1:]:
        if not os.path.isfile(filepath):
            print(f"WARNING: File not found: {filepath}", file=sys.stderr)
            continue
        genome_name = os.path.basename(filepath)
        counts, total = count_tes_in_gff3(filepath)
        all_results.append((genome_name, counts, total))
        print_table(genome_name, counts, total)

    # Cross-genome comparison table if multiple files given
    if len(all_results) > 1:
        all_classes = sorted(set(c for _, counts, _ in all_results for c in counts))
        print(f"\n{'=' * 60}")
        print("Cross-genome comparison")
        print(f"{'=' * 60}")
        header = f"{'Classification':<30}" + "".join(f"{name[:12]:>14}" for name, _, _ in all_results)
        print(header)
        print("-" * len(header))
        for cls in all_classes:
            row = f"{cls:<30}" + "".join(f"{counts.get(cls, 0):>14}" for _, counts, _ in all_results)
            print(row)
        print("-" * len(header))
        totals_row = f"{'TOTAL':<30}" + "".join(f"{total:>14}" for _, _, total in all_results)
        print(totals_row)


if __name__ == "__main__":
    main()
