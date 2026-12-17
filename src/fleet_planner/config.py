from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_PATH = PROJECT_ROOT / "data" / "raw" / "bike_sharing.csv"
REPORTS_DIR = PROJECT_ROOT / "reports"
FIGURES_DIR = REPORTS_DIR / "figures"

RANDOM_STATE = 42
TEST_SIZE = 0.2
N_FOLDS = 5

TARGET = "rentals"

# replaced by a flag, redundant, or leaking the target (see notebook 01)
DROPPED_COLUMNS = ["holiday", "feels_like", "weather_code", "casual", "member"]

# one-hot encoded for Ridge; trees use them as numbers
CATEGORICAL_FEATURES = ["hour", "weekday", "month"]

# Optuna budget per ensemble model
N_TRIALS = {"Random forest": 8, "XGBoost": 30, "CatBoost": 5}
