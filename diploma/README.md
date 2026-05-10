# Практическая часть

Проект содержит только практическую часть: notebook, данные, код запуска и результаты вычислительных экспериментов.

## Проект

По химической структуре молекулы проект строит интерпретируемый вычислительный прогноз:

- оценивает физико-химическое herbicide-likeness;
- предсказывает HRAC-класс механизма действия;
- строит вспомогательную гипотезу о молекулярной мишени по данным ChEMBL;
- проверяет область применимости через структурное сходство;
- ранжирует природные соединения как кандидаты для дальнейшей проверки.

Главный файл: `main_notebook.ipynb`.

## Структура

- `main_notebook.ipynb` - основной notebook практической части.
- `run_project.py` - запуск всех кодовых ячеек notebook из командной строки.
- `requirements.txt` - Python-зависимости.
- `datasets/` - исходные таблицы и краткие описания источников.
- `data/processed/` - подготовленные CSV, используемые notebook.
- `results/` - метрики, графики, таблицы предсказаний и screening-результаты.

## Источник данных

### HRAC / herbicide MoA

Основной набор для классификации механизма действия собран из опубликованных дополнительных таблиц к статье:

Orsolic D. et al. `Comprehensive machine learning based study of the chemical space of herbicides`, Scientific Reports, 2021.

В проекте используются файлы:

- `datasets/supplementary_table_s1_with_smiles_final.xlsx`
- `datasets/supplementary_table_s2_with_smiles_final.xlsx`

Из них формируется:

- `data/processed/hrac_moa.csv`

В подготовленной таблице оставлены валидные SMILES, HRAC-классы, train/test-разметка, канонические SMILES, Murcko scaffolds и физико-химические признаки.

### Природные соединения для screening

Внешний набор природных соединений также подготовлен из опубликованных материалов Orsolic et al. и используется как демонстрационный набор для ранжирования потенциальных кандидатов.

Подготовленный файл:

- `data/processed/np_screening_candidates.csv`

### ChEMBL target datasets

Для слоя молекулярных мишеней используются открытые данные ChEMBL по растительным белкам. В проект включены уже подготовленные CSV-выгрузки:

- `data/processed/chembl_targets/als_plant_wide.csv`
- `data/processed/chembl_targets/psii_d1_plant_wide.csv`
- `data/processed/chembl_targets/protox_ppo_plant_wide.csv`
- `data/processed/chembl_targets/chembl_target_summary.csv`

Активность переведена в бинарную метку по практическому порогу `pChEMBL >= 6`. Повторные измерения по молекуле агрегированы на этапе подготовки данных.

## Как запустить с нуля

Рекомендуется Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_project.py
```

После запуска обновятся файлы в `results/`.

Также можно открыть и выполнить `main_notebook.ipynb` в Jupyter / VS Code.

## Основные результаты после запуска

- `results/dataset_reports/hrac_train_test_class_distribution.png` - распределение HRAC-классов.
- `results/moa_baseline/metrics.csv` - сравнение обученных MoA-моделей.
- `results/moa_baseline/model_comparison.png` - график сравнения моделей по Macro-F1.
- `results/moa_baseline/confusion_matrix.png` - матрица ошибок лучшей модели.
- `results/moa_baseline/summary.json` - итоговые метрики HRAC-классификатора.
- `results/target_baselines/summary.json` - метрики моделей ChEMBL-мишеней.
- `results/screening/np_screening_ranking.csv` - ранжирование природных соединений.
- `results/screening/real_herbicides_summary.json` - сквозная проверка на реальных гербицидах.

## Ожидаемые ключевые метрики

Для основной HRAC-задачи лучшая конфигурация выбирается по Macro-F1:

- модель: `soft_voting_ensemble`;
- признаки: `Morgan/ECFP4`;
- Accuracy: около `0.912`;
- Macro-F1: около `0.827`;
- MCC: около `0.904`;
- Top-3 Accuracy: около `0.965`.

При scaffold-aware проверке качество ниже, что отражает более строгую оценку переноса на новые химические каркасы.

## Примечание

Результаты проекта являются вычислительными гипотезами. Они не доказывают гербицидную активность или ингибирование конкретной мишени без дальнейшей биологической проверки.
