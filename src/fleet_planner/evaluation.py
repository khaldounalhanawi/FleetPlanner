import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error


def score_models(models: dict, cv_scores: dict, train: tuple[pd.DataFrame, pd.Series],
                 test: tuple[pd.DataFrame, pd.Series]) -> pd.DataFrame:
    """One row per model: train, CV and test RMSE, plus test MAE and R², sorted by CV RMSE."""
    X_train, y_train = train
    X_test, y_test = test
    rows = []
    for name, model in models.items():
        pred_test = model.predict(X_test)
        rows.append({
            "Model": name,
            "Train RMSE": root_mean_squared_error(y_train, model.predict(X_train)),
            "CV RMSE": cv_scores[name],
            "Test RMSE": root_mean_squared_error(y_test, pred_test),
            "Test MAE": mean_absolute_error(y_test, pred_test),
            "Test R²": r2_score(y_test, pred_test),
        })
    return pd.DataFrame(rows).set_index("Model").sort_values("CV RMSE")


def build_residual_frame(test_prepared: pd.DataFrame, test_raw: pd.DataFrame,
                         predictions: np.ndarray) -> pd.DataFrame:
    """Test hours with prediction, residual (actual − predicted), day type and holiday name."""
    analysis = test_prepared.copy()
    analysis["predicted"] = predictions
    analysis["residual"] = analysis["rentals"] - predictions
    is_working_day = analysis["is_working_day"] == 1
    analysis["day_type"] = np.where(is_working_day, "working day", "weekend/holiday")
    analysis["holiday"] = test_raw.loc[analysis.index, "holiday"]
    return analysis


def summarize_errors_by_size(analysis: pd.DataFrame) -> pd.DataFrame:
    """Mean and mean absolute residual per range of predicted rentals."""
    size_range = pd.cut(
        analysis["predicted"],
        [-np.inf, 250, 500, 1000, 1500, 2000, np.inf],
        labels=["< 250", "250–500", "500–1000", "1000–1500", "1500–2000", "> 2000"],
    )
    grouped = analysis.groupby(size_range, observed=True)["residual"]
    return grouped.agg(hours="size", mean_error="mean",
                       mean_abs_error=lambda r: r.abs().mean()).round(1)
