import optuna
import pandas as pd
from catboost import CatBoostRegressor
from scipy.stats import loguniform
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestRegressor, StackingRegressor, VotingRegressor
from sklearn.linear_model import Ridge
from sklearn.model_selection import GridSearchCV, KFold, RandomizedSearchCV
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import FunctionTransformer, OneHotEncoder, StandardScaler
from sklearn.tree import DecisionTreeRegressor
from xgboost import XGBRegressor

from fleet_planner.config import CATEGORICAL_FEATURES, RANDOM_STATE
from fleet_planner.features import add_hour_daytype

SCORING = "neg_root_mean_squared_error"


def build_ridge(features: pd.DataFrame, with_interaction: bool = False) -> Pipeline:
    """Ridge with scaled numbers and one-hot categories, optionally with hour x day type."""
    numeric = [col for col in features.columns if col not in CATEGORICAL_FEATURES]
    categorical = list(CATEGORICAL_FEATURES)
    steps = []
    if with_interaction:
        steps.append(("interaction", FunctionTransformer(add_hour_daytype)))
        categorical.append("hour_daytype")
    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), numeric),
        ("cat", OneHotEncoder(handle_unknown="ignore"), categorical),
    ])
    steps += [("prep", preprocessor), ("model", Ridge())]
    return Pipeline(steps)


def tune_ridge(pipeline: Pipeline, X: pd.DataFrame, y: pd.Series,
               kfold: KFold) -> RandomizedSearchCV:
    """Search alpha on a log scale, 20 tries."""
    search = RandomizedSearchCV(
        pipeline,
        param_distributions={"model__alpha": loguniform(1e-3, 1e3)},
        n_iter=20,
        cv=kfold,
        scoring=SCORING,
        random_state=RANDOM_STATE,
        n_jobs=-1,
    )
    return search.fit(X, y)


def tune_tree(X: pd.DataFrame, y: pd.Series, kfold: KFold) -> GridSearchCV:
    """Grid search over depth and leaf size of a single decision tree."""
    search = GridSearchCV(
        DecisionTreeRegressor(random_state=RANDOM_STATE),
        {"max_depth": [6, 8, 10, 12, 15, None], "min_samples_leaf": [1, 3, 5, 10, 20]},
        cv=kfold,
        scoring=SCORING,
        n_jobs=-1,
    )
    return search.fit(X, y)


def suggest_params(name: str, trial: optuna.Trial) -> dict:
    """The Optuna search space of each ensemble model."""
    if name == "Random forest":
        return {
            "max_features": trial.suggest_float("max_features", 0.3, 1.0),
            "min_samples_leaf": trial.suggest_int("min_samples_leaf", 1, 9),
            "max_depth": trial.suggest_categorical("max_depth", [None, 15, 25]),
        }
    if name == "XGBoost":
        return {
            "n_estimators": trial.suggest_int("n_estimators", 500, 999),
            "learning_rate": trial.suggest_float("learning_rate", 0.02, 0.2, log=True),
            "max_depth": trial.suggest_int("max_depth", 7, 16),
            "subsample": trial.suggest_float("subsample", 0.6, 1.0),
            "colsample_bytree": trial.suggest_float("colsample_bytree", 0.6, 1.0),
            "min_child_weight": trial.suggest_int("min_child_weight", 1, 9),
        }
    return {
        "depth": trial.suggest_int("depth", 4, 10),
        "learning_rate": trial.suggest_float("learning_rate", 0.02, 0.3, log=True),
        "l2_leaf_reg": trial.suggest_float("l2_leaf_reg", 1, 10, log=True),
    }


def build_ensemble_model(name: str, params: dict):
    """An ensemble model with its fixed settings plus the tuned `params`."""
    if name == "Random forest":
        return RandomForestRegressor(
            n_estimators=200, random_state=RANDOM_STATE, n_jobs=-1, **params)
    if name == "XGBoost":
        return XGBRegressor(random_state=RANDOM_STATE, n_jobs=-1, **params)
    return CatBoostRegressor(
        iterations=1000, random_seed=RANDOM_STATE, verbose=0,
        allow_writing_files=False, **params)


def build_combinations(base_models: list, kfold: KFold) -> tuple[VotingRegressor,
                                                                   StackingRegressor]:
    """Equal-weight voting and a Ridge stacked on out-of-fold predictions."""
    voting = VotingRegressor(base_models)
    stacking = StackingRegressor(base_models, final_estimator=Ridge(), cv=kfold)
    return voting, stacking
