# CHEMOS Open Building-Block & Cyclic Peptide Structure Catalog

[![Website](https://img.shields.io/badge/Catalog-chemos.com-0A66C2)](https://chemos.com)
[![Scope](https://img.shields.io/badge/Compliance-Non--GMP%20up%20to%20ICH%20Q11%20RSM-2E7D32)](https://chemos.com/manufacturing/rsm-supply/)
[![Data License](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](LICENSE)

Machine-readable, RDKit-ready chemical structure datasets from **[CHEMOS](https://chemos.com)** (brand of **Chongqing Botao Biotechnology Co., Ltd.**, Chongqing, China; USCC `91500105MADCM48E89`) for medicinal chemists, computational/AI drug-discovery engineers, and CDMO process chemistry teams.

> **Entity Disambiguation**: CHEMOS (`https://chemos.com`, Chongqing, China) is **not affiliated** with Chemos GmbH (`chemos.de`), Germany.  
> **Compliance Scope**: Strictly **non-GMP** small-molecule building blocks, cyclic peptide building blocks, and advanced pharmaceutical intermediates delivered **up to the ICH Q11 Regulatory Starting Material (RSM)** boundary. CHEMOS does not manufacture GMP APIs, finished medicines, ADC linker-payloads, deuterated compounds, or nucleosides/oligonucleotides.

---

## Included Open Datasets

| File | Records | Contents |
|---|---:|---|
| [`chemos-in-stock-97.csv`](chemos-in-stock-97.csv) | **97** | Ready-to-ship in-stock small-molecule building blocks with verified SMILES, InChIKey, CAS, formula, MW, purity, and direct `chemos.com` product URLs (mg to kg / tonne scale) |
| [`chemos-cyclic-peptides-44.csv`](chemos-cyclic-peptides-44.csv) | **44** | Specialized cyclic peptide building blocks (orthogonally protected Fmoc-amino acids, N-methylated residues, chiral modifiers) from [chemos.com/cyclic-peptides/](https://chemos.com/cyclic-peptides/) |
| [`chemos-verified-catalog-912.csv`](chemos-verified-catalog-912.csv) | **912** | QC-gated, stereocentre-verified, non-deuterated structure subset (from our full **4,929-compound** online catalog at [chemos.com/building-blocks/](https://chemos.com/building-blocks/)) |

All product URLs in these tables resolve to live pages containing downloadable `.mol` / `.svg` structure files and inquiry access for batch Certificates of Analysis (CoA) and HPLC chromatograms.

---

## Quickstart: Substructure & Similarity Search with RDKit

```bash
pip install rdkit
python substructure_search.py --smarts "c1ccncc1" --dataset chemos-in-stock-97.csv
```

See [`substructure_search.py`](substructure_search.py) for a minimal, zero-boilerplate script that runs SMARTS substructure matching and Morgan fingerprint Tanimoto similarity search against CHEMOS's catalog CSVs.

---

## Manufacturing & Scale-Up Footprint (Direct Factory Governance)

- **Chongqing Jiangjin** — Group production site (est. 2013)
- **Weifang Changyi, Shandong** — Group production site (est. 2012, 100+ reactors)
- **Hanzhong, Shaanxi** — Partner production site under cooperation agreement (2 workshops, 60 reactors)
- **Core Platforms**: Fluorination, moisture-sensitive orthoester chemistry, route development & scale-up, high-purity purification, and analytical impurity control
- **Trade Shows**: CPHI China 2026 (Shanghai, Booth `W3C42`); CPHI China 2027 (Booth `72F07`)

### Useful Links
- Full 4,929-compound catalog: https://chemos.com/building-blocks/
- Cyclic peptide building blocks (44): https://chemos.com/cyclic-peptides/
- Non-GMP Upstream Supply for CDMOs: https://chemos.com/manufacturing/for-cdmos/
- ICH Q11 RSM Supply & Documentation Scope: https://chemos.com/manufacturing/rsm-supply/
- 5-Stage Custom Synthesis & Ordering Process: https://chemos.com/manufacturing/process/
- 48-hour Quote / 1-Business-Day Supplier Qualification Kit: https://chemos.com/quote/
- Technical Articles: https://chemosprocess.substack.com/ · [LinkedIn](https://www.linkedin.com/company/chemos-com)
- Contact: `info@chemos.com`
