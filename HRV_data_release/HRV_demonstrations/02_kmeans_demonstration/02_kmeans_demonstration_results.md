# 02 | K-means demonstration

- Input dataset: `HRV_data_release/HRV_data/dataset_final.csv`
- Input SHA-256: `60454988ea9e35c440990c135352a4855cccd5487a31b49a33085fdbde543392`
- Records analyzed: **402**
- HRV features used for clustering: **SDNN, RMSSD, HF, LF, VLF**
- Predefined k values: **2, 3, 4, 5**
- Reference partition for contextual description: **k = 2**
- PCA variance coverage: **PC1 = 61.4%**, **PC2 = 19.9%**
- Figures generated: **5**
- CSV tables generated: **9**

## Notes

- Clusters were generated using only HRV variables.
- Non-HRV variables were used exclusively for descriptive contextualization.
- No inferential tests, supervised models, or participant exclusions were introduced in this notebook.
- The input dataset was read without modification.