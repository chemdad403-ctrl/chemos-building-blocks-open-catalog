#!/usr/bin/env python3
"""Minimal RDKit substructure & Tanimoto similarity search on CHEMOS open building-block CSVs.

Usage:
    python substructure_search.py --smarts "O=C1CCCC(=O)N1"
    python substructure_search.py --smiles "O=C1CCCC(=O)N1" --min-sim 0.4
"""
import argparse
import csv
from pathlib import Path

from rdkit import Chem, DataStructs
from rdkit.Chem import rdFingerprintGenerator


def main() -> None:
    parser = argparse.ArgumentParser(description="Search CHEMOS open building-block catalog with RDKit.")
    parser.add_argument("--dataset", default="chemos-in-stock-97.csv", help="Path to CHEMOS CSV file")
    parser.add_argument("--smarts", help="SMARTS pattern for substructure search")
    parser.add_argument("--smiles", help="Query SMILES for Morgan Tanimoto similarity search")
    parser.add_argument("--min-sim", type=float, default=0.35, help="Minimum Tanimoto similarity (default: 0.35)")
    args = parser.parse_args()

    if not args.smarts and not args.smiles:
        parser.error("Provide at least one of --smarts or --smiles")

    query_sub = Chem.MolFromSmarts(args.smarts) if args.smarts else None
    fp_gen = rdFingerprintGenerator.GetMorganGenerator(radius=2, fpSize=2048)
    query_fp = fp_gen.GetFingerprint(Chem.MolFromSmiles(args.smiles)) if args.smiles else None

    hits = []
    with Path(args.dataset).open("r", encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            smi = (row.get("smiles") or "").strip()
            if not smi:
                continue
            mol = Chem.MolFromSmiles(smi)
            if mol is None:
                continue
            if query_sub is not None and not mol.HasSubstructMatch(query_sub):
                continue
            sim = 1.0
            if query_fp is not None:
                sim = DataStructs.TanimotoSimilarity(query_fp, fp_gen.GetFingerprint(mol))
                if sim < args.min_sim:
                    continue
            hits.append((sim, row))

    hits.sort(key=lambda x: x[0], reverse=True)
    print(f"Found {len(hits)} matching building blocks in {args.dataset}:")
    for sim, row in hits[:25]:
        print(f"  [{sim:.2f}] CAS {row.get('cas', '-'):14s} | {row.get('name', '')} | {row.get('product_url', '')}")


if __name__ == "__main__":
    main()
