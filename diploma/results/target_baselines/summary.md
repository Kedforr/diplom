# Target Baseline Summary

Selected targets:

- `als_plant_wide`
- `protox_ppo_plant_wide`
- `psii_d1_plant_wide`

## Best Per Target

### als_plant_wide

- Rows: `71`
- Actives / Inactives: `39` / `32`
- Best model: `rf` on `maccs`
- MCC: `0.835`
- F1: `0.927`
- ROC-AUC: `0.948`

### psii_d1_plant_wide

- Rows: `94`
- Actives / Inactives: `28` / `66`
- Best model: `logreg` on `morgan`
- MCC: `0.778`
- F1: `0.842`
- ROC-AUC: `0.935`

### protox_ppo_plant_wide

- Rows: `164`
- Actives / Inactives: `100` / `64`
- Best model: `logreg` on `morgan`
- MCC: `0.622`
- F1: `0.847`
- ROC-AUC: `0.921`

## Full Comparison

### als_plant_wide

| feature_set | model | accuracy_mean | f1_mean | mcc_mean | roc_auc_mean |
| --- | --- | --- | --- | --- | --- |
| maccs | rf | 0.915 | 0.927 | 0.835 | 0.948 |
| morgan | rf | 0.900 | 0.910 | 0.799 | 0.945 |
| maccs | logreg | 0.873 | 0.890 | 0.757 | 0.927 |
| morgan | logreg | 0.873 | 0.886 | 0.745 | 0.925 |

### protox_ppo_plant_wide

| feature_set | model | accuracy_mean | f1_mean | mcc_mean | roc_auc_mean |
| --- | --- | --- | --- | --- | --- |
| morgan | logreg | 0.817 | 0.847 | 0.622 | 0.921 |
| morgan | rf | 0.798 | 0.840 | 0.573 | 0.888 |
| maccs | logreg | 0.713 | 0.753 | 0.415 | 0.793 |
| maccs | rf | 0.695 | 0.752 | 0.357 | 0.792 |

### psii_d1_plant_wide

| feature_set | model | accuracy_mean | f1_mean | mcc_mean | roc_auc_mean |
| --- | --- | --- | --- | --- | --- |
| morgan | logreg | 0.905 | 0.842 | 0.778 | 0.935 |
| morgan | rf | 0.894 | 0.821 | 0.750 | 0.929 |
| maccs | logreg | 0.841 | 0.745 | 0.636 | 0.916 |
| maccs | rf | 0.841 | 0.724 | 0.623 | 0.897 |
