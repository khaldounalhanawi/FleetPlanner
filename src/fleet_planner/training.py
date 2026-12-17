import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.model_selection import KFold

from fleet_planner.baselines import HourDayTypeBaseline
from fleet_planner.config import N_TRIALS
from fleet_planner.models import (
    build_combinations,
    build_ensemble_model,
    build_ridge,
    tune_ridge,
    tune_tree,
)
from fleet_planner.tuning import cv_rmse, tune_ensemble_model


def fit_simple_models(X: pd.DataFrame, y: pd.Series, kfold: KFold) -> tuple[dict, dict]:
    """Fit both baselines, Ridge (with and without interaction) and a tuned tree.

    Returns the fitted models and their CV RMSE, keyed by model name.
    """
    ridge = tune_ridge(build_ridge(X), X, y, kfold)
    ridge_inter = tune_ridge(build_ridge(X, with_interaction=True), X, y, kfold)
    tree = tune_tree(X, y, kfold)
    models = {
        "Mean baseline": DummyRegressor(strategy="mean").fit(X, y),
        "Rule baseline": HourDayTypeBaseline().fit(X, y),
        "Ridge": ridge.best_estimator_,
        "Ridge + hour x day type": ridge_inter.best_estimator_,
        "Decision tree": tree.best_estimator_,
    }
    cv_scores = {
        "Mean baseline": cv_rmse(DummyRegressor(strategy="mean"), X, y, kfold),
        "Rule baseline": cv_rmse(HourDayTypeBaseline(), X, y, kfold),
        "Ridge": -ridge.best_score_,
        "Ridge + hour x day type": -ridge_inter.best_score_,
        "Decision tree": -tree.best_score_,
    }
    return models, cv_scores


def fit_ensembles(X: pd.DataFrame, y: pd.Series, kfold: KFold) -> tuple[dict, dict]:
    """Tune RF, XGBoost and CatBoost with Optuna, then combine them by voting and stacking.

    Returns the fitted models and their CV RMSE, keyed by model name.
    """
    models = {}
    cv_scores = {}
    for name, n_trials in N_TRIALS.items():
        study = tune_ensemble_model(name, X, y, kfold, n_trials)
        models[name] = build_ensemble_model(name, study.best_params).fit(X, y)
        cv_scores[name] = study.best_value

    base_models = [("rf", models["Random forest"]), ("xgb", models["XGBoost"]),
                   ("cat", models["CatBoost"])]
    voting, stacking = build_combinations(base_models, kfold)
    cv_scores["Voting"] = cv_rmse(voting, X, y, kfold)
    cv_scores["Stacking"] = cv_rmse(stacking, X, y, kfold)
    models["Voting"] = voting.fit(X, y)
    models["Stacking"] = stacking.fit(X, y)
    return models, cv_scores
