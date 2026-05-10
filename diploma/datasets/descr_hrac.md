# HRAC dataset notes

В папке `datasets/` лежат исходные файлы из статьи
`Comprehensive machine learning based study of the chemical space of herbicides`.

## Что есть

- `supplementary_table_s1_with_smiles_final.xlsx`
- `supplementary_table_s2_with_smiles_final.xlsx`

## Как использовать в проекте

### Table S1

Это основной рабочий датасет

В нем есть:

- `SMILES`
- `HRAC2020_class`
- `HRAC2020_MODELLING_SETS`

- всего строк данных: `509`
- размеченных `MoA`-классов: `27`
- строки с `HRAC2020_train`: `257`
- строки с `HRAC2020_test`: `57`

Часть строк относится к `HRAC_REST` или не имеет `MoA`-метки

### Table S2

- внешний набор природных соединений;
- демонстрация ранжирования кандидатов;
- анализ химического пространства относительно обучающего HRAC-набора.