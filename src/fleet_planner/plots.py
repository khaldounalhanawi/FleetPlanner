import matplotlib.pyplot as plt
import numpy as np
import optuna
import pandas as pd
import seaborn as sns
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator

# validated categorical order (first three slots are colour-blind safe as a set)
BLUE = "#257de0"
ORANGE = "#f47230"
AQUA = "#00b894"
GRAY = "#9c9c9c"
TEXT = "#191919"
TEXT_MUTED = "#666666"
DAY_TYPE_COLORS = {"working day": BLUE, "weekend": ORANGE, "holiday": AQUA}
DIVERGING = LinearSegmentedColormap.from_list("blue_gray_red", [BLUE, "#efefef", "#ec4647"])


def set_style() -> None:
    """Recessive grid and axes, thin marks, consistent text colours."""
    plt.rcParams.update({
        "figure.dpi": 110,
        "savefig.dpi": 150,
        "savefig.bbox": "tight",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.edgecolor": GRAY,
        "axes.labelcolor": TEXT_MUTED,
        "axes.titlecolor": TEXT,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.grid": True,
        "axes.axisbelow": True,
        "grid.color": "#e6e6e6",
        "grid.linewidth": 0.8,
        "xtick.color": TEXT_MUTED,
        "ytick.color": TEXT_MUTED,
        "lines.linewidth": 2,
        "lines.markersize": 5,
        "legend.frameon": False,
    })


def plot_daily_pattern(eda: pd.DataFrame) -> Figure:
    """Mean rentals per hour of the day, one line per type of day."""
    fig, ax = plt.subplots(figsize=(11, 5))
    sns.lineplot(data=eda, x="hour", y="rentals", hue="day_type",
                 hue_order=list(DAY_TYPE_COLORS), palette=DAY_TYPE_COLORS, ax=ax)
    ax.set_title("Mean rentals per hour of the day (training set)")
    ax.set_xticks(range(24))
    ax.set_xlabel("hour of the day")
    ax.set_ylabel("rentals per hour")
    ax.legend(title=None)
    return fig


def plot_weather_effects(eda: pd.DataFrame) -> Figure:
    """Temperature and rain in daytime hours, and humidity over the day."""
    day = eda[eda["hour"].between(7, 20)].copy()
    fig, axes = plt.subplots(1, 3, figsize=(17, 4.5))

    day["temp_bin"] = pd.cut(day["temperature"], bins=range(-16, 42, 2))
    temp = day.groupby("temp_bin", observed=True)["rentals"].median()
    axes[0].plot([b.mid for b in temp.index], temp.values, marker="o", color=BLUE)
    axes[0].set(title="Temperature (7:00–20:00)", xlabel="temperature (°C)",
                ylabel="median rentals per hour")

    day["wet"] = np.where(day["precipitation"] > 0, "rain or snow", "dry")
    sns.boxplot(data=day, x="wet", y="rentals", ax=axes[1], color=BLUE, fliersize=1)
    axes[1].set(title="Precipitation (7:00–20:00)", xlabel="", ylabel="rentals per hour")

    eda.groupby("hour")["humidity"].mean().plot(ax=axes[2], marker="o", color=BLUE)
    axes[2].set(title="Mean humidity per hour of the day (all hours)",
                xlabel="hour of the day", ylabel="humidity (%)")
    fig.tight_layout()
    return fig


def plot_correlations(data: pd.DataFrame) -> Figure:
    """Lower-triangle correlation heatmap of the numeric columns."""
    corr = data.select_dtypes("number").corr()
    mask = np.triu(np.ones_like(corr, dtype=bool))
    fig, ax = plt.subplots(figsize=(10, 8))
    sns.heatmap(corr, mask=mask, annot=True, fmt=".2f", cmap=DIVERGING,
                vmin=-1, vmax=1, linewidths=2, linecolor="white", ax=ax)
    ax.set_title("Correlations between the columns (training set)")
    ax.grid(False)
    fig.tight_layout()
    return fig


def plot_search_history(studies: dict[str, optuna.Study]) -> Figure:
    """CV RMSE of every Optuna try and the best value so far, one panel per model."""
    fig, axes = plt.subplots(1, len(studies), figsize=(17, 4.5))
    for ax, (name, study) in zip(axes, studies.items(), strict=True):
        values = np.array([t.value for t in study.trials])
        tries = np.arange(1, len(values) + 1)
        ax.plot(tries, values, "o", color=BLUE, alpha=0.4, label="each try")
        ax.plot(tries, np.minimum.accumulate(values), color=ORANGE, label="best so far")
        # zoom in on the good region; a few bad early tries may lie above it
        ax.set_ylim(values.min() - 2, np.percentile(values, 90) + 5)
        ax.set(title=f"{name}: CV RMSE per try", xlabel="try", ylabel="CV RMSE")
        ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        ax.legend()
    fig.tight_layout()
    return fig


def plot_model_comparison(scores: pd.Series, title: str) -> Figure:
    """Horizontal bars of one RMSE per model, best at the top, value at each bar end."""
    ordered = scores.sort_values(ascending=False)
    fig, ax = plt.subplots(figsize=(9, 0.45 * len(ordered) + 1.2))
    bars = ax.barh(ordered.index, ordered.values, color=BLUE, height=0.6)
    ax.bar_label(bars, fmt="%.0f", padding=4, color=TEXT)
    ax.set_title(title)
    ax.set_xlabel("RMSE (rentals per hour, lower is better)")
    ax.grid(axis="y", visible=False)
    ax.margins(x=0.1)
    fig.tight_layout()
    return fig


def plot_residuals(analysis: pd.DataFrame) -> Figure:
    """Residuals against the prediction, and their spread by hour of the day."""
    fig, axes = plt.subplots(1, 2, figsize=(17, 5.5))
    axes[0].scatter(analysis["predicted"], analysis["residual"], alpha=0.25, s=8, color=BLUE)
    axes[0].axhline(0, color=ORANGE, linestyle="--")
    axes[0].set(title="Residuals vs. predicted rentals (test set)",
                xlabel="predicted rentals", ylabel="residual (actual − predicted)")

    sns.boxplot(data=analysis, x="hour", y="residual", ax=axes[1], color=BLUE, fliersize=2)
    axes[1].axhline(0, color=ORANGE, linestyle="--")
    axes[1].set(title="Residuals by hour of the day (test set)",
                xlabel="hour of the day", ylabel="residual (actual − predicted)")
    fig.tight_layout()
    return fig


def plot_actual_vs_predicted(analysis: pd.DataFrame) -> Figure:
    """Mean actual and predicted rentals per hour, for working days and the rest."""
    by_hour = analysis.groupby(["day_type", "hour"])[["rentals", "predicted"]].mean()
    fig, axes = plt.subplots(1, 2, figsize=(17, 5), sharey=True)
    for ax, day_type in zip(axes, ["working day", "weekend/holiday"], strict=True):
        hours = by_hour.loc[day_type]
        ax.plot(hours.index, hours["rentals"], marker="o", color=BLUE, label="actual")
        ax.plot(hours.index, hours["predicted"], marker="o", color=ORANGE,
                linestyle="--", label="predicted")
        ax.set_title(f"Mean actual vs. predicted rentals – {day_type} (test set)")
        ax.set_xticks(range(24))
        ax.set(xlabel="hour of the day", ylabel="rentals per hour")
        ax.legend()
    fig.tight_layout()
    return fig
