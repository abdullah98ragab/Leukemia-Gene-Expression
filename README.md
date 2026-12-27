# Leukemia Gene Expression Analysis (ALL vs AML)

**Abdallah Yasser Ragab** · MSc Biotechnology, The American University in Cairo  
BIOT 5206 Bioinformatics term project · Spring 2026

## Overview

An exploratory bioinformatics workflow comparing acute lymphoblastic leukemia (ALL) with acute myeloid leukemia (AML) using the public Golub et al. microarray expression dataset. The project integrates quality control, unsupervised analysis, probe-level differential expression, multiple-testing correction, and functional annotation.

| Dataset | Size |
|---|---:|
| Microarray probes | 7,129 |
| Samples | 38 |
| ALL | 27 |
| AML | 11 |

## Workflow

1. Load the existing log-ratio expression matrix; inspect sample distributions and QQ plots.
2. Explore sample structure with hierarchical clustering and PCA, including variance explained and PC1 loadings.
3. Compute subtype mean differences (AML minus ALL), two-sided Welch's t-tests, and Benjamini–Hochberg (BH) adjusted p-values.
4. Visualize results with mean-expression, MA and volcano plots; cluster screened probes; inspect the top candidate.
5. Optionally map probe accessions to gene symbols via MyGene.info and run direction-specific GO Biological Process over-representation analysis with an array-specific background.

## Original coursework results

The following values are taken from the saved outputs of the original submitted notebook. They have not been newly reproduced on the full dataset in this curated portfolio edition.

| Metric | Original result |
|---|---:|
| Raw p ≤ 0.05 | 1,478 probes |
| BH q ≤ 0.05 | 690 probes |
| Raw p ≤ 0.01 | 865 probes |
| BH q ≤ 0.01 | 299 probes |
| Absolute mean difference ≥ 1 | 121 probes |
| Absolute mean difference ≥ 1 and raw p ≤ 0.01 | 110 candidate probes |
| AML-higher / ALL-higher among those 110 | 72 / 38 |

The original top candidate was **X95735_at**, mapped to **ZYX** (zyxin): mean expression 2.043242 in AML versus 0.229306 in ALL, mean difference **+1.813936**; raw p = 1.084394 × 10⁻¹¹; BH q = 7.730645 × 10⁻⁸.

### Principal component analysis

![Original PCA plot](figures/pca_original.png)

Original PC1 explained 14.7% and PC2 9.4% of variance.

### Clustered expression heatmap

![Original heatmap](figures/heatmap_original.png)

The heatmap uses the 110 probes screened on these same samples; it illustrates expression structure, not independent classification performance.

### Top screened probe

![Original top-probe boxplot](figures/top_probe_original.png)

Exploratory functional annotation in the original run suggested granulocyte/neutrophil chemotaxis in the AML-higher group and B-cell receptor signaling/activation in the ALL-higher group. The revised notebook corrects mapping and enrichment testing; adjusted enrichment results must be recomputed before drawing conclusions.

## Reproduce the analysis

Python 3.10+ is recommended.

```bash
python -m pip install -r requirements.txt
jupyter notebook leukemia_gene_expression.ipynb
```

Run cells in order. Alternatively, upload the notebook to Google Colab, install the packages from `requirements.txt`, then run all cells.

The notebook retrieves the expression TSV from the [course dataset repository](https://github.com/ahmedmoustafa/gene-expression-datasets). It can also read a local `data/leukemia.tsv` file. The optional GO section needs working MyGene.info and Enrichr connections; change `RUN_ENRICHMENT` to `False` if you wish to run only the expression analysis. Generated CSV tables and figures are written to `results/`.

Optional offline smoke test with synthetic data:

```bash
python tests/smoke_test.py
```

## Limitations and provenance

- The input is a microarray dataset, not RNA-seq.
- The 110-probe count uses a raw-p screening threshold, not an FDR-controlled discovery rule. The revised notebook separately reports an effect-size and BH q screen.
- Small, imbalanced sample groups, possible confounding, and probe-to-gene mapping limitations constrain interpretation.
- No holdout classification, independent clinical validation, or causal inference is claimed.
- Original archived figures are included; the curated notebook has cleared outputs. External-data execution must be verified separately. Mapping and enrichment can change with online databases.
- This portfolio edition was curated from the author's submitted notebook with AI-assisted code/documentation review. Direction labels and annotation procedures were corrected as detailed in [CHANGELOG.md](CHANGELOG.md).

## References and acknowledgments

- Golub TR et al. (1999). Molecular classification of cancer: class discovery and class prediction by gene expression monitoring. *Science*, 286(5439), 531–537. [DOI](https://doi.org/10.1126/science.286.5439.531)
- Input dataset: [Ahmed Moustafa, gene-expression-datasets](https://github.com/ahmedmoustafa/gene-expression-datasets).
- The original project adapted parts of the BIOT 5206 course workflow, `Irf6_py.qmd`.
- [MyGene.info](https://mygene.info/) and [Enrichr](https://maayanlab.cloud/Enrichr/) are used for the optional functional annotation.

No third-party dataset is bundled. Keep this portfolio repository private until any course-material and data-use permissions have been checked. No public redistribution license is asserted.
