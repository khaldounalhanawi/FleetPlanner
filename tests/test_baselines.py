import numpy as np
import pandas as pd

from fleet_planner.baselines import HourDayTypeBaseline


def test_rule_baseline_predicts_the_group_mean():
    X = pd.DataFrame({"hour": [8, 8, 8, 17], "is_working_day": [1, 1, 0, 1]})
    y = pd.Series([100, 200, 50, 400])
    model = HourDayTypeBaseline().fit(X, y)

    X_new = pd.DataFrame({"hour": [17, 8, 8], "is_working_day": [1, 1, 0]})
    np.testing.assert_allclose(model.predict(X_new), [400, 150, 50])


def test_rule_baseline_returns_nan_for_unseen_groups():
    X = pd.DataFrame({"hour": [8], "is_working_day": [1]})
    model = HourDayTypeBaseline().fit(X, pd.Series([100]))
    unseen = pd.DataFrame({"hour": [3], "is_working_day": [0]})
    assert np.isnan(model.predict(unseen)[0])
