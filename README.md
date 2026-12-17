> 📊 **For presentation format, please [click here](presentation.pdf).**

# Fleet Planner

**Predicting hourly bike-share demand in Washington, D.C. from the calendar and the weather.**

A bike-share operations team plans bikes, rebalancing trucks and staff hour by hour. Fleet Planner predicts how many bikes will be rented in an hour under given conditions (time of day, type of day, season, weather), so the team can plan ahead and knows when the forecast can be trusted.

| | Test RMSE | Test MAE | Test R² |
|---|---:|---:|---:|
| Mean baseline | 629 | 521 | 0.00 |
| Rule baseline (hour × day type lookup) | 343 | 232 | 0.70 |
| **Final model: stacking ensemble** | **122** | **73** | **0.963** |

The final model cuts the error of a hand-built lookup table by **64 %** and is typically off by about 73 rentals in an hour where demand ranges from 0 to over 3,000.

📑 **[Slide deck (PDF)](presentation.pdf)**: the whole project in 18 slides, from the business problem to the error analysis.

![Mean rentals per hour of the day for working days, weekends and holidays](reports/figures/daily_pattern.png)

---

## The problem

- **Target:** `rentals`, the number of bikes rented in one hour.
- **Data:** two years of hourly data (October 2024 – September 2026, 17,520 hours) combining Capital Bikeshare trip records, Open-Meteo historical weather and D.C. public holidays. See [data/README.md](data/README.md).
- **Metric:** RMSE in bikes per hour. It is in the same unit the team plans in, and it weighs a big miss at rush hour more than several small misses at night. MAE and R² are reported for context.
- **Validation:** a random 80/20 train/test split. The model describes *typical* hours under given conditions; it is not a time-series forecast, so the test hours can be drawn from the whole period. All model selection uses 5-fold cross-validation on the training set; the test set is touched once, at the end.

## Approach

**1. Exploration and cleaning ([notebook 01](notebooks/01_data_exploration.ipynb))**
- Found that `casual + member == rentals` in every row, so both columns **leak the target** and were dropped.
- Found that the data handles **daylight saving time** with a fixed 24-hour grid: the spring-forward hour exists with 0 rentals. Those rows are removed by date and time, never by `rentals == 0`, because the target is unknown on new data.
- Dropped `feels_like` (r = 0.99 with `temperature`) and `weather_code` (a binned copy of precipitation, snowfall and cloud cover); turned `holiday` into a flag.
- All manual changes live in one function, [`prepare()`](src/fleet_planner/features.py), applied identically to train and test.

**2. Baselines and simple models ([notebook 02](notebooks/02_baselines_and_simple_models.ipynb))**
- A mean baseline and a **rule baseline**: the mean rentals for the same hour and type of day, a 24 × 2 table anyone could compute by hand.
- Ridge with one-hot encoded calendar features, then Ridge with an **hour × day-type interaction**, because working days (two commute peaks) and weekends (one afternoon hump) have different shapes, which an additive model cannot learn on its own.
- A single decision tree that learns those interactions by itself.

**3. Ensembles, evaluation and error analysis ([notebook 03](notebooks/03_ensembles_and_evaluation.ipynb))**
- Random forest, XGBoost and CatBoost tuned with **Optuna** (TPE sampler), then combined by **voting** and **stacking** (Ridge on out-of-fold predictions).
- Every model scored once on the test set in one table; negative predictions clipped at 0.
- Residual analysis: where and when the final model makes its biggest mistakes.

## Results

| Model | CV RMSE | Test RMSE | Test MAE | Test R² |
|---|---:|---:|---:|---:|
| Mean baseline | 636.2 | 628.7 | 521.0 | 0.000 |
| Rule baseline | 350.4 | 342.8 | 232.3 | 0.703 |
| Ridge | 304.4 | 293.5 | 223.0 | 0.782 |
| Ridge + hour × day type | 244.0 | 239.3 | 178.5 | 0.855 |
| Decision tree | 202.0 | 184.9 | 114.2 | 0.913 |
| Random forest | 164.5 | 154.3 | 94.7 | 0.940 |
| Voting | 135.3 | 127.8 | 75.7 | 0.959 |
| XGBoost | 135.1 | 127.1 | 76.1 | 0.959 |
| CatBoost | 128.4 | 122.9 | 73.9 | 0.962 |
| **Stacking** | **127.3** | **121.7** | **72.9** | **0.963** |

![Test RMSE of every model](reports/figures/test_rmse_all_models.png)

**What the numbers say**
- The biggest gains come from moving from a linear model to trees, and from one tree to an ensemble. Combining the ensembles adds only about 1 point.
- **CV and test agree** for every model, and the ranking holds, so the cross-validation is a reliable guide.
- Stacking beats CatBoost alone by 1.1 RMSE, which is within fold-to-fold noise. The stacking weights (CatBoost 0.77, XGBoost 0.36, random forest −0.12) show that CatBoost carries the ensemble. **CatBoost alone is the simpler production choice** at almost the same accuracy.

## Where the model goes wrong

![Mean actual vs. predicted rentals per hour, working days and weekends](reports/figures/actual_vs_predicted.png)

- The model reproduces the daily pattern almost exactly; the mean error per hour stays within ±34 rentals.
- Errors grow with demand: ≈ 26 rentals when it predicts under 250, ≈ 147 above 2,000. **Rush hours (8:00, 16:00–19:00) need a buffer.**
- The biggest single misses are hours the data cannot explain:
  - **Special days that are not official holidays** (day before Thanksgiving, New Year's Eve) and **holidays on weekdays** (Juneteenth 2025): predicted far too high.
  - **Events** (early-July evenings around Independence Day): predicted far too low.
  - **Showers just before the hour:** the model only sees the weather within the same hour.

## Project structure

```
FleetPlanner/
├── presentation.pdf              slide deck, exported from reports/presentation.md
├── data/
│   ├── README.md                 sources, licenses, column descriptions
│   └── raw/bike_sharing.csv
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_baselines_and_simple_models.ipynb
│   └── 03_ensembles_and_evaluation.ipynb
├── src/fleet_planner/
│   ├── config.py                 paths, random seed, split and tuning settings
│   ├── data.py                   loading, train/test split, X/y, CV folds
│   ├── features.py               prepare() and the hour × day-type interaction
│   ├── baselines.py              rule baseline as a scikit-learn estimator
│   ├── models.py                 Ridge pipelines, tree search, Optuna search spaces, ensembles
│   ├── tuning.py                 cross-validated RMSE and Optuna studies
│   ├── training.py               fit all simple models / all ensembles in one call
│   ├── evaluation.py             results table and residual analysis
│   └── plots.py                  every figure in the notebooks
├── scripts/train.py              full pipeline from the command line
├── tests/                        unit tests for prepare() and the rule baseline
├── reports/
│   ├── figures/                  figures written by the notebooks
│   └── presentation.md           slide deck source (Marp)
└── assets/                       workflow diagram and its Mermaid source
```

## How to run

Requires [uv](https://docs.astral.sh/uv/) and Python 3.13.

```bash
git clone git@github.com:khaldounalhanawi/FleetPlanner.git
cd FleetPlanner
uv sync
```

> **macOS:** XGBoost needs the OpenMP runtime. If `import xgboost` fails with a `libomp` error, run `brew install libomp`.

**Notebooks:** open the folder in VS Code (or run `uv run jupyter lab`), pick the `.venv` kernel, and run the notebooks in order. Notebook 03 takes about 6 minutes, most of it Optuna tuning.

**Command line:** reproduce the full results table without the notebooks:

```bash
uv run python scripts/train.py      # writes reports/results.csv
```

**Tests and linting:**

```bash
uv run pytest
uv run ruff check .
```

All random steps use a fixed seed (`RANDOM_STATE = 42`), so the numbers above are reproducible.

## Next steps

- Flags for special days that are not public holidays, and an events calendar.
- The previous hour's rain as a feature.
- A time-based validation (train on the past, test on the most recent months) before using the model to forecast future dates.
- Widen CatBoost's `depth` range: the best value sits at the upper limit of the search.

## Data credits

Rentals data © Capital Bikeshare, used under the [Capital Bikeshare Data License Agreement](https://capitalbikeshare.com/data-license-agreement). Weather data by [Open-Meteo.com](https://open-meteo.com/), licensed [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

Slide-deck bicycle icon from [Phosphor Icons](https://phosphoricons.com) (MIT License).

Built during the AI & Machine Learning Engineering bootcamp at neuefische.

## License

Code released under the [MIT License](LICENSE). The data keeps the licenses of its sources (see above).
