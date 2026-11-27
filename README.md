# Day-ahead forecasting of French national electricity consumption

## Problem framing

**Question.** Using only information available the day before, can we forecast the 48 half-hourly values of mainland France's national electricity consumption for the next day with a lower error (MAE, MAPE) than RTE's day-ahead (D-1) forecast? "No" is an acceptable answer: the goal is an honest comparison, not a record.

**Forecast horizon.** On day D, the model forecasts every half-hour of D+1 (00:00 to 23:30), using only what is known at that moment.

**Two model versions.**
- *Fair version*: calendar features (weekday, public holidays, bridge days, school holidays) and consumption lagged by at least 48 h, i.e. only information RTE could also have had. Using anything else would measure an information advantage (data leakage), not model quality.
- *Optimistic bound*: adds the observed temperature of D+1. The project has no historical weather forecasts, so this version uses information nobody has the day before. It is reported only as an upper bound on what perfect weather knowledge would bring.

**Metrics.** MAE (MW) and MAPE (%), computed on exactly the same timestamps as RTE's D-1 forecast.
- MAE is in the physical unit grid operators reason in, and allows a direct comparison with RTE.
- MAPE scales the error to the consumption level: the same 2,000 MW error is 2.5% of an 80,000 MW winter evening but 5.7% of a 35,000 MW summer night.

**Data split (chronological, never random).** Train 2015–2022, validation 2023 (feature and hyperparameter choices), test 2024 (run once, nothing changed afterwards). 2025 is a secondary test on consolidated, not yet definitive, data, and is flagged as less reliable. A random split would leave the neighbouring half-hours of each test point in the training set: the model would interpolate instead of forecasting, and the score would be optimistic. Testing on later years also mirrors production and exposes drift (2020 lockdowns, 2022–2023 energy crisis).
