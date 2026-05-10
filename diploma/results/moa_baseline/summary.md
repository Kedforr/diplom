# MoA Baseline Summary

- Best model: `soft_voting_ensemble`
- Feature set: `morgan`
- Accuracy: `0.912`
- Macro-F1: `0.827`
- Balanced accuracy: `0.837`
- MCC: `0.904`
- Top-2 accuracy: `0.965`
- Top-3 accuracy: `0.965`

## Scaffold split (best configuration)

- `accuracy_mean`: `0.694`
- `macro_f1_mean`: `0.612`
- `balanced_accuracy_mean`: `0.718`
- `mcc_mean`: `0.679`
- `top2_accuracy_mean`: `0.760`
- `top3_accuracy_mean`: `0.793`

## Stratified scaffold split (best configuration)

- `accuracy_mean`: `0.779`
- `macro_f1_mean`: `0.682`
- `balanced_accuracy_mean`: `0.737`
- `mcc_mean`: `0.762`
- `top2_accuracy_mean`: `0.839`
- `top3_accuracy_mean`: `0.862`

## Filtered stratified scaffold split

- Kept classes: `B, K3, A, E, C1, F2, C2, O, N`
- Excluded classes: `F1, L, K1, C3, D, K2, M`
- Filter: at least `10` molecules and `5` Murcko scaffolds per class
- `accuracy_mean`: `0.837`
- `macro_f1_mean`: `0.808`
- `balanced_accuracy_mean`: `0.843`
- `mcc_mean`: `0.820`
- `top2_accuracy_mean`: `0.907`
- `top3_accuracy_mean`: `0.931`