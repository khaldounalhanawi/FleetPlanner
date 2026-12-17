"""Run the whole Fleet Planner pipeline end to end and write the results table.

Usage:
    uv run python scripts/train.py
"""

import numpy as np
import optuna
from sklearn.metrics import root_mean_squared_error

from fleet_planner.config import REPORTS_DIR
from fleet_planner.data import load_data, make_folds, split_features_target, split_train_test
from fleet_planner.evaluation import score_models
from fleet_planner.features import prepare
from fleet_planner.training import fit_ensembles, fit_simple_models


def main() -> None:
    optuna.logging.set_verbosity(optuna.logging.WARNING)
    df_train, df_test = split_train_test(load_data())
    X_train, y_train = split_features_target(prepare(df_train))
    X_test, y_test = split_features_target(prepare(df_test))
    kfold = make_folds()

    print("Fitting baselines, Ridge and the decision tree ...")
    models, cv_scores = fit_simple_models(X_train, y_train, kfold)
    print("Tuning and fitting the ensembles (about 10 minutes) ...")
    ensembles, ensemble_scores = fit_ensembles(X_train, y_train, kfold)
    models.update(ensembles)
    cv_scores.update(ensemble_scores)

    results = score_models(models, cv_scores, (X_train, y_train), (X_test, y_test))
    REPORTS_DIR.mkdir(exist_ok=True)
    results.round(3).to_csv(REPORTS_DIR / "results.csv")
    print(results.round({"Train RMSE": 1, "CV RMSE": 1, "Test RMSE": 1,
                         "Test MAE": 1, "Test R²": 3}).to_string())

    best_name = results.index[0]
    clipped = np.clip(models[best_name].predict(X_test), 0, None)
    rmse = root_mean_squared_error(y_test, clipped)
    print(f"\nFinal model: {best_name}, test RMSE with predictions clipped at 0: {rmse:.1f}")


if __name__ == "__main__":
    main()
