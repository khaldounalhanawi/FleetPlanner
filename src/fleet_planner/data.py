from pathlib import Path

import pandas as pd
from sklearn.model_selection import KFold, train_test_split

from fleet_planner.config import DATA_PATH, N_FOLDS, RANDOM_STATE, TARGET, TEST_SIZE


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Read the hourly table and parse `datetime`."""
    data = pd.read_csv(path)
    data["datetime"] = pd.to_datetime(data["datetime"])
    return data


def split_train_test(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Random 80/20 split of whole rows, so features and target stay together."""
    return train_test_split(data, test_size=TEST_SIZE, random_state=RANDOM_STATE)


def split_features_target(prepared: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series]:
    """Separate X and y; `datetime` is kept in the prepared frame but not used as a feature."""
    features = prepared.drop(columns=[TARGET, "datetime"])
    target = prepared[TARGET]
    return features, target


def make_folds() -> KFold:
    """The same five shuffled folds for every model, so the comparison is fair."""
    return KFold(n_splits=N_FOLDS, shuffle=True, random_state=RANDOM_STATE)
