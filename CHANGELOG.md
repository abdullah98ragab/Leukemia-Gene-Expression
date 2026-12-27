# Portfolio edition — December 2026

Source: Abdallah Yasser Ragab's Spring 2026 BIOT 5206 submitted notebook.

- Removed student identifiers and original notebook metadata; curated the source into self-contained, sequential analysis cells.
- Standardized effect and t-statistic direction to AML minus ALL. Original numeric differences and two-sided p-values are not changed by correcting inconsistent direction labels; the original 72 positive and 38 negative candidates are interpreted accordingly.
- Distinguished probe-level results from gene-level mappings and raw-p screening from BH-adjusted results.
- Preserved the original QC, clustering, PCA, Welch tests, candidate selection, visualizations, top-probe check, and GO analysis methods.
- Simplified BH implementation to one reusable routine and added explicit handling for non-finite test p-values.
- Revised probe suffix handling, unambiguous accession-to-symbol mapping, conflicting-direction gene handling, background definition, and BH correction across all testable GO terms before filtering for display. Revised GO results may differ from the original run.
- Removed misleading claims of confirmed normalization, per-probe normality, diagnostic performance, and biological validation.
- Added dependency list, local-input fallback, generated-output directory, and three archived original figures.
- No full-dataset rerun performed in the curator's environment; the core cells and statistical helpers were checked with synthetic inputs. Full online execution and annotation remain to be verified.
