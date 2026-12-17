import pandas as pd
from sklearn.base import BaseEstimator, RegressorMixin


class HourDayTypeBaseline(RegressorMixin, BaseEstimator):
    """Rule baseline: mean rentals of the same hour on the same type of day.

    The learned rule is a 24 x 2 lookup table a person could read by hand.
    As an estimator it works with cross_val_score like any model.
    """

    def fit(self, X: pd.DataFrame, y: pd.Series) -> "HourDayTypeBaseline":
        self.table_ = y.groupby([X["hour"], X["is_working_day"]]).mean()
        return self

    def predict(self, X: pd.DataFrame):
        keys = pd.MultiIndex.from_arrays([X["hour"], X["is_working_day"]])
        return self.table_.reindex(keys).to_numpy()
