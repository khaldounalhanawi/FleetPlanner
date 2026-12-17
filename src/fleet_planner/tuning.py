import time

import optuna
import pandas as pd
from sklearn.model_selection import KFold, cross_val_score

from fleet_planner.config import RANDOM_STATE
from fleet_planner.models import SCORING, build_ensemble_model, suggest_params


def cv_rmse(model, X: pd.DataFrame, y: pd.Series, kfold: KFold) -> float:
    """Mean RMSE over the cross-validation folds."""
    return -cross_val_score(model, X, y, cv=kfold, scoring=SCORING).mean()


def tune_ensemble_model(name: str, X: pd.DataFrame, y: pd.Series, kfold: KFold,
                        n_trials: int) -> optuna.Study:
    """Run an Optuna TPE study for one ensemble model and print the best result."""
    def objective(trial: optuna.Trial) -> float:
        model = build_ensemble_model(name, suggest_params(name, trial))
        return cv_rmse(model, X, y, kfold)

    start = time.time()
    # 3 random start-up tries instead of the default 10, which would eat the small budgets
    sampler = optuna.samplers.TPESampler(seed=RANDOM_STATE, n_startup_trials=3)
    study = optuna.create_study(direction="minimize", sampler=sampler)
    study.optimize(objective, n_trials=n_trials)

    minutes = (time.time() - start) / 60
    print(f"{name}: best CV RMSE {study.best_value:.1f} after {n_trials} tries ({minutes:.1f} min)")
    best = {k: round(v, 3) if isinstance(v, float) else v for k, v in study.best_params.items()}
    print("best parameters:", best)
    return study
