# Real Herbicides End-to-End Check

- molecules: `57`
- moa_accuracy: `0.912`
- moa_top3_accuracy: `0.965`
- inside_ad: `47`
- outside_ad: `10`
- mean_herbicide_likeness_score: `0.947`
- mean_target_support_score: `0.615`

## Top 20 By Ranking

| rank | Name at www.hraclist | true_moa | predicted_moa | moa_correct | moa_probability | target_support_score | in_ad |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Atrazine | C1 | C1 | True | 0.979 | 0.991 | True |
| 2 | Atraton | C1 | C1 | True | 0.968 | 0.999 | True |
| 3 | Diuron | C2 | C2 | True | 0.965 | 0.943 | True |
| 4 | Simazine | C1 | C1 | True | 0.964 | 0.909 | True |
| 5 | Monuron | C2 | C2 | True | 0.964 | 0.308 | True |
| 6 | Monolinuron | C2 | C2 | True | 0.933 | 0.292 | True |
| 7 | Dipropetryn | C1 | C1 | True | 0.884 | 0.973 | True |
| 8 | MCPB | O | O | True | 0.881 | 0.658 | True |
| 9 | Difenoxuron | C2 | C2 | True | 0.871 | 0.846 | True |
| 10 | Butylate | N | N | True | 0.822 | 0.376 | True |
| 11 | Quinclorac | O | O | True | 0.791 | 0.598 | True |
| 12 | Aminopyralid | O | O | True | 0.782 | 0.515 | True |
| 13 | Pebulate | N | N | True | 0.778 | 0.450 | True |
| 14 | Imazaquin | B | B | True | 0.777 | 0.075 | True |
| 15 | Isocil | C1 | C1 | True | 0.743 | 0.372 | True |
| 16 | Propachlor | K3 | K3 | True | 0.741 | 0.404 | True |
| 17 | Chlorbufam | K2 | K2 | True | 0.740 | 0.368 | True |
| 18 | Fenthiaprop | A | A | True | 0.731 | 0.746 | True |
| 19 | Cycloxydim | A | A | True | 0.701 | 0.627 | True |
| 20 | Azafenidin | E | E | True | 0.681 | 0.650 | True |