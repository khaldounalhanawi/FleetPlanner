import pandas as pd

from fleet_planner.config import DROPPED_COLUMNS


def prepare(data: pd.DataFrame) -> pd.DataFrame:
    """All manual changes to the data, applied the same way to train and test."""
    data = data.copy()
    dt = data["datetime"]

    # 1. the hour 02:00 on the second Sunday of March does not exist (clocks go forward)
    spring_forward = dt.dt.month == 3
    spring_forward &= dt.dt.day_of_week == 6
    spring_forward &= dt.dt.day.between(8, 14)
    spring_forward &= dt.dt.hour == 2
    data = data[~spring_forward]
    dt = data["datetime"]

    # 2. calendar features
    data["hour"] = dt.dt.hour
    data["weekday"] = dt.dt.day_of_week
    data["month"] = dt.dt.month
    data["year"] = dt.dt.year

    # 3. + 4. flags for holidays and working days
    data["is_holiday"] = data["holiday"].notna().astype(int)
    is_weekday = data["weekday"] < 5
    data["is_working_day"] = (is_weekday & (data["is_holiday"] == 0)).astype(int)

    # 5. drop replaced, redundant and leaking columns
    return data.drop(columns=DROPPED_COLUMNS)


def add_hour_daytype(features: pd.DataFrame) -> pd.DataFrame:
    """Add the hour x day-type interaction (e.g. "17_1") that only Ridge needs."""
    features = features.copy()
    hour = features["hour"].astype(str)
    day_type = features["is_working_day"].astype(str)
    features["hour_daytype"] = hour + "_" + day_type
    return features
