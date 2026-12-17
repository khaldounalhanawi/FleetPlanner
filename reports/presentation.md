---
marp: true
size: 16:9
paginate: true
footer: "Fleet Planner"
title: Fleet Planner
description: Predicting hourly bike-share demand in Washington, D.C.
style: |
  @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;700&family=Inter:wght@400;600&display=swap');

  :root {
    --paper: #faf8f4;
    --ink: #191919;
    --muted: #5f5f5f;
    --rule: #cfcac0;
    --navy: #0e2a47;
    --accent: #f47230;
    --bar: 18px;
  }

  /* signature motif: an orange bar down the left edge of every slide.
     A solid border, not a gradient, so it stays crisp in PDF exports. */
  section {
    box-sizing: border-box;
    background: var(--paper);
    border-left: var(--bar) solid var(--accent);
    color: var(--ink);
    font-family: 'Inter', Helvetica, Arial, sans-serif;
    font-size: 24px;
    line-height: 1.45;
    padding: 104px 80px 64px 78px;
    justify-content: flex-start;
  }

  section h1, section h2 {
    font-family: 'Space Grotesk', 'Inter', sans-serif;
    font-weight: 700;
    letter-spacing: -0.035em;
    line-height: 1.02;
    color: inherit;
    margin: 0 0 28px 0;
  }
  section h2 { font-size: 50px; max-width: 860px; }
  section p, section li { color: var(--muted); }
  section > p { max-width: 900px; }
  section > p:has(img[alt~="wide"]) { max-width: none; margin: 0; }
  section strong { color: var(--ink); font-weight: 600; }
  section code { background: rgba(0,0,0,0.06); color: inherit; }

  /* the header is a spaced uppercase kicker naming the section */
  header {
    position: absolute; top: 44px; left: 78px;
    font-family: 'Space Grotesk', sans-serif; font-weight: 500;
    font-size: 16px; letter-spacing: 0.22em; text-transform: uppercase;
    color: var(--accent);
  }
  footer { left: 78px; bottom: 26px; font-size: 13px; letter-spacing: 0.1em; color: var(--muted); }
  section::after { right: 80px; bottom: 26px; font-size: 13px; color: var(--muted); }

  section.split h2 { font-size: 40px; }

  /* navy slides keep the bar */
  section.cover, section.dark {
    background: var(--navy);
    color: var(--paper);
  }
  section.cover p, section.dark p, section.dark li { color: #c9d4e0; }
  section.dark strong { color: var(--paper); }
  section.dark code { background: rgba(255,255,255,0.12); }
  section.cover footer, section.dark footer, section.dark::after { color: #9fb2c8; }

  /* cover */
  section.cover { justify-content: flex-end; padding-bottom: 80px; }
  section.cover h1 { font-size: 168px; line-height: 0.88; letter-spacing: -0.045em; max-width: 6ch; margin-bottom: 40px; }
  section.cover p { font-size: 28px; max-width: 720px; margin: 0; }
  section.cover p:nth-of-type(2) { font-size: 16px; letter-spacing: 0.1em; margin-top: 44px; color: #9fb2c8; }

  /* hero metric: the number is the headline */
  section.hero {
    display: grid; grid-template-columns: 5fr 5fr; column-gap: 56px;
    align-content: center;
  }
  section.hero h1 {
    grid-column: 1; grid-row: 1 / span 4; align-self: center;
    font-size: 230px; color: var(--accent); letter-spacing: -0.06em; line-height: 1; margin: 0;
  }
  section.hero h2, section.hero p, section.hero ul, section.hero blockquote { grid-column: 2; margin-top: 0; }
  section.hero h2 { font-size: 42px; }
  section.hero.long h1 { font-size: 180px; }
  /* label under a hero number: what it measures and in which unit */
  section.hero h1::after {
    display: block; margin-top: 14px;
    font-family: 'Space Grotesk', sans-serif; font-weight: 500;
    font-size: 20px; letter-spacing: 0.2em; line-height: 1.35; text-transform: uppercase;
    color: var(--muted);
  }
  section.hero.cv-error h1::after { content: 'Cross-validated RMSE · rentals per hour'; }
  section.hero.test-error h1::after { content: 'Test RMSE · rentals per hour'; }

  /* cards of unequal size */
  section.cards ul {
    list-style: none; padding: 0; margin-top: 12px;
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; align-items: start;
  }
  section.cards li { border-top: 4px solid var(--accent); padding: 18px 4px 0 0; margin: 0 !important; font-size: 21px; }
  section.cards li strong { display: block; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 30px; letter-spacing: -0.02em; margin-bottom: 8px; }

  /* horizontal process track */
  section.track ol {
    list-style: none; padding: 0; margin-top: 64px; position: relative;
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px;
  }
  section.track ol::before { content: ''; position: absolute; top: 7px; left: 0; right: 0; height: 2px; background: var(--rule); }
  section.track li { position: relative; padding-top: 40px; margin: 0 !important; font-size: 20px; }
  section.track li::before {
    content: ''; position: absolute; top: 0; left: 0;
    width: 16px; height: 16px; background: var(--ink);
  }
  section.track li:last-child::before { background: var(--accent); }
  section.track li strong { display: block; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 50px; letter-spacing: -0.04em; line-height: 1; margin: 4px 0 6px; }

  /* tables without grid lines */
  table { border-collapse: collapse; font-size: 22px; margin-top: 8px; }
  th { font-family: 'Space Grotesk', sans-serif; font-weight: 700; text-align: left; border-bottom: 2px solid var(--ink); padding: 10px 28px 10px 0; background: none; }
  td { padding: 10px 28px 10px 0; border: none; color: var(--muted); background: none; }
  tr { background: none !important; }
  tr:nth-child(even) td { background: #f1ede5; }

  img[alt~="figure"] { border: 1px solid #ebe6dc; }

  /* compact table for the data preview slide */
  section.datatable h2 { font-size: 38px; margin-bottom: 18px; }
  section.datatable table { font-size: 16px; margin-top: 0; }
  section.datatable th { padding: 6px 32px 6px 0; }
  section.datatable td { padding: 4px 32px 4px 0; }
  section.datatable td:first-child code { background: none; padding: 0; color: var(--ink); font-weight: 600; }
  blockquote { border: none; padding: 0; margin: 28px 0 0 0; font-size: 16px; color: var(--muted); }
  blockquote p { color: inherit; }
  section.dark blockquote, section.dark blockquote p { color: #9fb2c8; }
  section.track blockquote { margin-top: 48px; }

  /* small line illustrations, placed absolutely so they never push the text */
  img[alt~="illo"] { position: absolute; }
  img[alt~="bike"] { right: 110px; top: 90px; width: 320px; }
  img[alt~="calendar"] { right: 110px; top: 120px; width: 190px; }
---

<!-- _class: cover -->
<!-- _header: "Supervised machine learning" -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Fleet Planner

Predicting hourly bike-share demand in Washington, D.C. from the calendar and the weather.

Khaldoun Alhanawi · AGENTIC MACHINE LEARNING NEUEFISCHE · 2026

![illo bike](illustrations/bike.svg)

---

<!-- _header: "The problem" -->

## The operations team plans every hour, and no two hours are alike

Bikes at stations, rebalancing trucks and staff on duty are all planned **hour by hour**. A summer Tuesday at 17:00 and a rainy Sunday morning in January need completely different plans.

**The question:** given the time, the type of day, the season and the weather, how many bikes will be rented in that hour?

**The yardstick:** RMSE in bikes per hour. It is in the unit the team plans in, and it punishes a big miss at rush hour more than many small misses at night.

---

<!-- _class: hero long -->
<!-- _header: "The data" -->

# 17,520

## hours of data, two full years

**Oct 2024 – Sep 2026**, one row per hour: Capital Bikeshare trip counts, Open-Meteo hourly weather and D.C. public holidays.

Random **80/20 split**. The test hours stay locked until the very end; every decision before that uses 5-fold cross-validation on the training set.

---

<!-- _class: datatable -->
<!-- _header: "The data" -->

## One row per hour: the calendar, the weather and the count

| Column | Summer rush hour | Christmas evening | In the model |
|---|---:|---:|---|
| `datetime` | 2025-07-15 17:00 | 2025-12-25 17:00 | split into hour, weekday, month, year |
| `rentals` | **2,704** | **296** | **target** |
| `casual` | 727 | 120 | dropped: part of the target |
| `member` | 1,977 | 176 | dropped: part of the target |
| `temperature` (°C) | 30.2 | 12.7 | feature |
| `feels_like` (°C) | 34.1 | 10.0 | dropped: duplicate of temperature |
| `humidity` (%) | 61 | 65 | feature |
| `precipitation` (mm) | 0.1 | 0.0 | feature |
| `snowfall` (cm) | 0.0 | 0.0 | feature |
| `wind_speed` (km/h) | 6.6 | 11.8 | feature |
| `cloud_cover` (%) | 32 | 86 | feature |
| `weather_code` (WMO) | 51 | 3 | dropped: binned copy of rain, snow, clouds |
| `holiday` | | Christmas Day | turned into an `is_holiday` flag |

---

<!-- _class: split -->
<!-- _header: "Exploration" -->

![bg right:62% contain figure](figures/daily_pattern.png)

## Working days have two peaks. Weekends have one.

**8:00 and 17:00** commuter peaks on working days, up to 2,000 rentals an hour.

A slow **afternoon hump** on weekends and holidays.

The day type changes the **shape** of the day, not just its level.

---

<!-- _header: "Exploration" -->

## Warmer means busier up to 31 °C. Rain cuts rentals. Humidity just follows the clock.

![figure wide w:1104](figures/weather_effects.png)

> Temperature and rain use daytime hours only (7:00–20:00), so the time of day does not distort the comparison. Humidity is highest at night, when rentals are low anyway.

---

<!-- _class: split -->
<!-- _header: "Data quality" -->

![bg right:50% contain figure](figures/correlations.png)

## The correlation matrix pointed straight at the problems

**temperature ↔ feels_like: 0.99.** The same column twice, so `feels_like` goes.

**casual and member** track rentals almost perfectly, because they add up to it.

**Precipitation ≈ 0**, yet rain lowers rentals: correlation only sees straight lines.

---

<!-- _class: dark cards -->
<!-- _header: "Data quality" -->

## Two traps caught before any model was trained

- **Target leakage.** `casual + member = rentals` in 100 % of hours. Both columns are the answer in disguise, so they were dropped.
- **Daylight saving.** The skipped spring hour exists, with 0 rentals. It is removed by date and time, never by the target.
- **Redundancy.** `feels_like` has r = 0.99 with temperature; `weather_code` is a binned copy of rain, snow and clouds.

---

<!-- _class: hero cv-error -->
<!-- _header: "Baseline" -->

# 350

## A simple lookup table misses by 350 rentals an hour. Every model has to beat that.

The rule: **predict the mean rentals for the same hour on the same type of day**, a table anyone could build by hand.

It already halves the error of always predicting the overall mean (636). Hour and day type explain most of the pattern.

---

<!-- _class: split -->
<!-- _header: "Simple models" -->

![bg right:55% contain figure](figures/cv_simple_models.png)

## A single tree learns the daily shape that Ridge can't

Ridge adds up one effect per feature, so 17:00 means the same on every day: **304**.

Building the hour × day-type interaction by hand helps: **244**.

A decision tree finds the interactions on its own, including "warm *and* dry *and* rush hour": **202**.

---

<!-- _class: track -->
<!-- _header: "Ensembles" -->

## Three ensembles tuned with Optuna, then stacked

1. Random forest
   **164.5**
   8 tries · depth limit matters most
2. XGBoost
   **135.1**
   30 tries · widened depth range
3. CatBoost
   **128.4**
   5 tries · deep symmetric trees
4. Stacking
   **127.3**
   Ridge on out-of-fold predictions

> Cross-validated RMSE. Optuna's TPE sampler learns from earlier tries instead of drawing at random.

---

<!-- _class: hero test-error -->
<!-- _header: "Final model" -->

# 122

## On hours it has never seen, the final model misses by 122 rentals an hour.

**R² 0.963** · typical miss (MAE) **73 rentals**

**64 % lower** than the hand-built lookup table, **81 % lower** than predicting the mean.

Cross-validation and test agree for every model, so the score holds on unseen hours.

---

<!-- _class: split -->
<!-- _header: "Results" -->

![bg right:58% contain figure](figures/test_rmse_all_models.png)

## Each step paid off until the ensembles; combining them added one point

The big jumps: **linear → tree** (−54) and **one tree → forest** (−31).

Boosting takes off another 31.

Voting and stacking on top: **−1**.

---

<!-- _header: "Model choice" -->

## Stacking wins by 1.1, inside the noise. CatBoost alone is the practical pick.

| | Stacking | CatBoost |
|---|---:|---:|
| CV RMSE | 127.3 | 128.4 |
| Test RMSE | **121.7** | 122.9 |
| Models to train and maintain | 3 + meta-model | **1** |
| Share of the stacking weight | | **0.77** |

The stacking Ridge leans on CatBoost (0.77) and XGBoost (0.36) and gives the forest a negative weight (−0.12): the forest adds nothing new.

---

<!-- _header: "Error analysis" -->

## On average, the model reproduces the day within ±34 rentals per hour

![figure wide w:1104](figures/actual_vs_predicted.png)

---

<!-- _header: "Error analysis" -->

## Errors grow with demand and are widest at rush hour

![figure wide w:1000](figures/residuals.png)

> Left: the funnel widens as demand grows. Right: near zero at night, widest at 8:00 and 16:00–19:00.

---

<!-- _class: cards -->
<!-- _header: "Error analysis" -->

## The biggest misses come from what the data can't see

- **📅 Special days.** The day before Thanksgiving: 1,090 rentals vs. 2,165 predicted. Juneteenth on a Thursday: 756 vs. 2,007. Only official holidays are flagged.
- **🎉 Events.** 1 July 2026, 22:00: 1,546 vs. 701, likely 4th-of-July events.
- **🌧️ Showers.** The model sees rain only in the same hour, not the downpour just before.

Errors also grow with demand: ≈ 26 rentals below 250 predicted, ≈ 147 above 2,000. **Rush hours need a buffer.**

---

<!-- _class: dark -->
<!-- _header: "Next steps" -->

![illo calendar](illustrations/calendar.svg)

## What I'd build next

**Flag special days** that are not public holidays, and add an **events calendar**.

Use **last hour's rain** as a feature.

**Validate by time** (train on the past, test on the latest months) before forecasting future dates.

**Widen CatBoost's depth range**: the best value sits at its upper limit.

> Code, notebooks and full results: github.com/khaldounalhanawi/fleet_planner
