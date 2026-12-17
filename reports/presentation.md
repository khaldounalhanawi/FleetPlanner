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

  /* signature motif: an orange bar down the left edge of every slide */
  section {
    background: linear-gradient(90deg, var(--accent) 0 var(--bar), var(--paper) var(--bar));
    color: var(--ink);
    font-family: 'Inter', Helvetica, Arial, sans-serif;
    font-size: 24px;
    line-height: 1.45;
    padding: 104px 80px 64px 96px;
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
  section strong { color: var(--ink); font-weight: 600; }
  section code { background: rgba(0,0,0,0.06); color: inherit; }

  /* the header is a spaced uppercase kicker naming the section */
  header {
    position: absolute; top: 44px; left: 96px;
    font-family: 'Space Grotesk', sans-serif; font-weight: 500;
    font-size: 16px; letter-spacing: 0.22em; text-transform: uppercase;
    color: var(--accent);
  }
  footer { left: 96px; bottom: 26px; font-size: 13px; letter-spacing: 0.1em; color: var(--muted); }
  section::after { right: 80px; bottom: 26px; font-size: 13px; color: var(--muted); }

  section.split h2 { font-size: 40px; }

  /* navy slides keep the bar */
  section.cover, section.dark {
    background: linear-gradient(90deg, var(--accent) 0 var(--bar), var(--navy) var(--bar));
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

  /* cards of unequal size */
  section.cards ul {
    list-style: none; padding: 0; margin-top: 12px;
    display: grid; grid-template-columns: 1.5fr 1fr 1fr; gap: 24px;
  }
  section.cards li { border-top: 4px solid var(--accent); padding: 18px 4px 0 0; font-size: 21px; }
  section.cards li:first-child { font-size: 23px; }
  section.cards li strong { display: block; font-family: 'Space Grotesk', sans-serif; font-weight: 700; font-size: 30px; letter-spacing: -0.02em; margin-bottom: 8px; }

  /* horizontal process track */
  section.track ol {
    list-style: none; padding: 0; margin-top: 64px; position: relative;
    display: grid; grid-template-columns: repeat(4, 1fr); gap: 24px;
  }
  section.track ol::before { content: ''; position: absolute; top: 8px; left: 0; right: 0; height: 2px; background: var(--rule); }
  section.track li { position: relative; padding-top: 40px; font-size: 20px; }
  section.track li::before {
    content: ''; position: absolute; top: 1px; left: 0;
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
  blockquote { border: none; padding: 0; margin: 28px 0 0 0; font-size: 16px; color: var(--muted); }
  blockquote p { color: inherit; }
  section.dark blockquote, section.dark blockquote p { color: #9fb2c8; }
  section.track blockquote { margin-top: 48px; }

  /* small line illustrations, placed absolutely so they never push the text */
  img[alt~="illo"] { position: absolute; }
  img[alt~="bike"] { right: 110px; bottom: 96px; width: 330px; }
  img[alt~="clock"] { right: 90px; top: 92px; width: 170px; }
  img[alt~="rain"] { right: 96px; top: 70px; width: 150px; }
  img[alt~="calendar"] { right: 110px; top: 120px; width: 190px; }
---

<!-- _class: cover -->
<!-- _header: "Portfolio project · 2026" -->
<!-- _paginate: false -->
<!-- _footer: "" -->

# Fleet Planner

Predicting hourly bike-share demand in Washington, D.C. from the calendar and the weather.

KHALDOUN ALHANAWI · AI & ML ENGINEERING BOOTCAMP · 2026

![illo bike](illustrations/bike.svg)

---

<!-- _header: "The problem" -->

![illo clock](illustrations/clock.svg)

## The operations team plans every hour, and no two hours are alike

Bikes at stations, rebalancing trucks and staff on duty are all planned **hour by hour**. A summer Tuesday at 17:00 and a rainy Sunday morning in January need completely different plans.

**The question:** given the time, the type of day, the season and the weather, how many bikes will be rented in that hour?

**The yardstick:** RMSE in bikes per hour. It is in the unit the team plans in, and it punishes a big miss at rush hour more than many small misses at night.

---

<!-- _class: hero -->
<!-- _header: "The data" -->

# 17,520

## hours of data, two full years

**Oct 2024 – Sep 2026**, one row per hour: Capital Bikeshare trip counts, Open-Meteo hourly weather and D.C. public holidays.

Random **80/20 split**. The test hours stay locked until the very end; every decision before that uses 5-fold cross-validation on the training set.

---

<!-- _class: split -->
<!-- _header: "Exploration" -->

![bg right:62% contain figure](figures/daily_pattern.png)

## Working days have two peaks. Weekends have one.

**8:00 and 17:00** commuter peaks on working days, up to 2,000 rentals an hour.

A slow **afternoon hump** on weekends and holidays.

The day type changes the **shape** of the day, not just its level.

---

<!-- _class: dark cards -->
<!-- _header: "Data quality" -->

## Two traps caught before any model was trained

- **Target leakage.** `casual + member = rentals` in 100 % of hours. Both columns are the answer in disguise, so they were dropped.
- **Daylight saving.** The skipped spring hour exists, with 0 rentals. It is removed by date and time, never by the target.
- **Redundancy.** `feels_like` has r = 0.99 with temperature; `weather_code` is a binned copy of rain, snow and clouds.

---

<!-- _class: hero -->
<!-- _header: "Baseline" -->

# 350

## the bar every model has to beat

A lookup table anyone could build by hand: **mean rentals for the same hour on the same type of day.**

It already cuts the error of predicting the overall mean (636) almost in half. Hour and day type explain most of the pattern.

> Cross-validated RMSE, rentals per hour

---

<!-- _class: split -->
<!-- _header: "Simple models" -->

![bg left:55% contain figure](figures/cv_simple_models.png)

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

<!-- _class: hero -->
<!-- _header: "Final model" -->

# 122

## rentals per hour: the test error of the final model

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

![figure w:1120](figures/actual_vs_predicted.png)

---

<!-- _class: cards -->
<!-- _header: "Error analysis" -->

![illo rain](illustrations/rain.svg)

## The biggest misses come from what the data can't see

- **Special days.** The day before Thanksgiving: 1,090 rentals vs. 2,165 predicted. Juneteenth on a Thursday: 756 vs. 2,007. Only official holidays are flagged.
- **Events.** 1 July 2026, 22:00: 1,546 vs. 701, likely 4th-of-July events.
- **Showers.** The model sees rain only in the same hour, not the downpour just before.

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

> Code, notebooks and full results: github.com/khaldounalhanawi/fleet-planner
