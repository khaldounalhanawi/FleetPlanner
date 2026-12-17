import pandas as pd

from fleet_planner.config import DROPPED_COLUMNS
from fleet_planner.features import add_hour_daytype, prepare


def make_raw(timestamps: list[str], holidays: list) -> pd.DataFrame:
    n = len(timestamps)
    return pd.DataFrame({
        "datetime": pd.to_datetime(timestamps),
        "casual": [1] * n,
        "member": [2] * n,
        "rentals": [3] * n,
        "temperature": [20.0] * n,
        "feels_like": [21.0] * n,
        "weather_code": [0] * n,
        "holiday": holidays,
    })


def test_prepare_drops_only_the_spring_forward_hour():
    raw = make_raw(
        ["2025-03-09 01:00", "2025-03-09 02:00", "2025-03-09 03:00", "2025-03-02 02:00"],
        [None] * 4,
    )
    prepared = prepare(raw)
    kept = prepared["datetime"].dt.strftime("%Y-%m-%d %H:%M").tolist()
    assert kept == ["2025-03-09 01:00", "2025-03-09 03:00", "2025-03-02 02:00"]


def test_prepare_builds_calendar_flags_and_drops_leaking_columns():
    # Wednesday, Saturday, and Christmas Day 2025 (a Thursday)
    raw = make_raw(
        ["2025-06-18 08:00", "2025-06-21 08:00", "2025-12-25 08:00"],
        [None, None, "Christmas Day"],
    )
    prepared = prepare(raw)
    assert prepared["is_working_day"].tolist() == [1, 0, 0]
    assert prepared["is_holiday"].tolist() == [0, 0, 1]
    assert prepared["weekday"].tolist() == [2, 5, 3]
    assert not set(DROPPED_COLUMNS) & set(prepared.columns)


def test_prepare_does_not_modify_its_input():
    raw = make_raw(["2025-03-09 02:00"], [None])
    prepare(raw)
    assert len(raw) == 1
    assert "hour" not in raw.columns


def test_add_hour_daytype_combines_hour_and_day_type():
    features = pd.DataFrame({"hour": [17, 8], "is_working_day": [1, 0]})
    assert add_hour_daytype(features)["hour_daytype"].tolist() == ["17_1", "8_0"]
