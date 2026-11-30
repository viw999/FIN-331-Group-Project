FIN 331 group project by Team Free Agents.

**Research Question:** Do analyst upgrades and downgrades from Goldman Sachs generate larger absolute standardized cumulative abnormal returns (SCAR) than those from Morgan Stanley or JPMorgan, regardless of the direction of the stock price movement?

This research is motivated by Womack (1996). The research question was refined following instructor feedback to align with the implemented methodology.

## The pipeline: one command

```bash
python run_all.py
```

rebuilds everything from scratch, in four steps. Each step is its own script and can also be run on its own.
After changing a setting or pulling new code, run `python run_all.py`: a single step re-uses the files the earlier steps made.

| Step | Script | What it does | What it writes |
|---|---|---|---|
| 1 | `build_dataset.py` | Downloads prices, analyst ratings and earnings dates from FMP and merges them | `data/raw/` (the downloads, saved as tables) and `data/clean/dataset.csv` |
| 2 | `build_events.py` | Lists every upgrade and downgrade by the three banks and measures the stock's move around it | `data/clean/events.csv`, `event_days.csv`, `ordinary_days.csv` |
| 3 | `analyze_events.py` | Compares the banks: averages, confidence intervals, tests, a regression | `outputs/table_1` ... `table_5` (.csv) |
| 4 | `make_report.py` | Draws the figures and writes the findings in plain words | `outputs/report.txt`, `outputs/figure_1_event_study.png`, `outputs/figure_2_bank_comparison.png` |

**Read `outputs/report.txt` first.** It starts with the caveats, then answers the project's questions in plain
sentences, then shows the tables, and ends with a paper trail of every place where data was left out, changed or
flagged (also saved as `logs/data_changes.csv`).

* Every run deletes the `.csv`, `.png` and `.txt` files in `data/clean/`, `outputs/` and `logs/` and builds them
  again. Do not keep hand-made files there.
* The downloads in `data/raw/` are re-used if they exist, so a second run does not call FMP and gives exactly the
  same numbers. On a new computer `data/raw/` is empty, so the first run downloads everything (76 requests;
  FMP's free plan allows 250 a day).
* `python run_all.py --fresh` deletes the saved downloads too and downloads everything again. The numbers can
  then change, because FMP adds new days and sometimes revises its ratings history.
* Everything you might want to change is in the SETTINGS block at the top of each script.

## Set up

Needs Python 3.12 or newer (check with `python --version`).

```bash
python -m venv .venv
.venv\Scripts\activate            # Mac/Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Every teammate needs their own free FMP key (sign up at financialmodelingprep.com). Copy `.env.example`
to a new file called `.env` next to the scripts and paste your key in (never share it or commit it):

```
FMP_API_KEY=your_key_here
```

Make `.env` by copying `.env.example`. Do not create it with `echo ... > .env` in PowerShell: that saves it in an
encoding Python cannot read.

## The dataset (step 1)

`build_dataset.py` builds **one table**, `data/clean/dataset.csv`: a row for every trading day of 25 large stocks,
with the stock's prices, the S&P 500's prices, the days when **Goldman Sachs, Morgan Stanley or JPMorgan changed
their rating** of that stock, the days the company announced earnings, and how many rating changes by other
brokers FMP lists that day. It prints how many rating changes each bank made and stops if any went missing.

## The columns

| Column | Meaning |
|---|---|
| `ticker`, `date` | stock and trading day |
| `adj_open`, `adj_close`, `volume` | open, close and volume. Prices are corrected for splits and dividends |
| `ret` | the stock's return: today's close / yesterday's close - 1 |
| `sp500_open`, `sp500_close`, `sp500_ret` | the same for the S&P 500 index |
| `gs_change`, `ms_change`, `jpm_change` | `Upgrade` or `Downgrade` if that bank changed its rating of the stock that day, blank otherwise |
| `gs_from` / `gs_to` (and `ms_`, `jpm_`) | the rating before and after, in the bank's own words |
| `earnings` | `Yes` on a day the company announced quarterly earnings, blank otherwise |
| `other_changes` | how many upgrades or downgrades by brokers other than the three banks FMP lists for the stock that day (0 = none). FMP often lists one change twice, under two spellings of the broker's name, so 2 does not always mean two brokers |

## What to change

Everything you might edit is in the SETTINGS block at the top of each script. In `build_dataset.py`:
the `STOCKS` list, the first date, and the word-to-level table that decides what counts as an upgrade or
downgrade (Positive > Neutral > Negative; Buy to Strong Buy is not a change). To go further back than the saved
downloads, change `START` and run `python run_all.py --fresh`. In `build_events.py`: the rules for repeats,
overlaps and earnings, and the run-up and drift days. The number of banks (three) and the two main windows
(day 0 and days -1..+1) are fixed: the report is worded for them, and the scripts stop with a message if the number
of banks or a main window is changed.

## Things to know about the data

* **Dates only.** FMP gives the day of each rating, not the time. Most ratings come out before the open,
  so the change normally shows up in that day's return. A rating dated on a weekend or holiday is moved to
  the next trading day (the script counts these).
* **FMP can list a change twice** on consecutive days. The dataset keeps what FMP lists; step 2 counts such a pair
  once and keeps the later date.
* **Other brokers change ratings too.** In our final sample, none of the 10 clean rating changes had another broker's upgrade or downgrade within one trading day. Step 2 flags these events, and Step 3 includes a robustness check excluding them.
* **A few earnings dates are wrong.** FMP lists Wells Fargo's January 2017 and January 2018 announcements on 1 March,
  and Walmart's February 2010 and February 2011 announcements on 30 March. Step 2 notices a missing earnings date
  (none in the 100 trading days before a rating change) but cannot notice a wrong one.
* **Some changes are missing from FMP.** A "from" rating sometimes does not match the bank's previous "to" rating.
* **Earnings dates have no time of day either.** Many companies report after the close, so the stock reacts on the
  next trading day. Step 2 therefore treats a rating change dated from 1 trading day before to 2 after an earnings
  date as "near earnings" and keeps it out of the main results.
* **Terms of use.** FMP's free plan is for personal use and bars sharing the data. That is why `data/` and `.env`
  are not in this repo: each teammate builds their own `dataset.csv` with their own key. Do not commit or post the data.
  `outputs/` is not in the repo either: the tables, figures and report are built from the same data, and
  `report.txt` names a few single events. Run `python run_all.py` to make your own copy.
## Research Findings and Conclusion

### Summary of Results

The following results represent the three-day event window using clean events, with upgrades and downgrades combined.

| Investment Bank | Mean Absolute SCAR | Clean Events | Relative to Ordinary Days |
|---|---:|---:|---:|
| Goldman Sachs | 0.851 | 3 | 1.201x |
| Morgan Stanley | 0.929 | 3 | 0.958x |
| JPMorgan | 1.840 | 4 | 2.073x |

### Statistical Significance

| Comparison | P-Value | Statistically Significant |
|---|---:|---|
| Goldman Sachs vs. Morgan Stanley | 0.8959 | No |
| Goldman Sachs vs. JPMorgan | 0.4505 | No |

Neither comparison meets the adjusted significance threshold of 0.025.

### Conclusion

Our results do not support our original hypothesis that Goldman Sachs analyst recommendations generate larger market reactions than those of Morgan Stanley or JPMorgan.

JPMorgan produced the largest average absolute standardized cumulative abnormal return, followed by Morgan Stanley and Goldman Sachs. JPMorgan's average reaction magnitude was approximately 2.07 times its ordinary trading-day benchmark.

However, neither comparison involving Goldman Sachs was statistically significant. Therefore, we fail to reject the null hypotheses for both comparisons.

### Limitations

- The primary clean-event sample contains only 10 observations, limiting statistical power.
- Recommendation dates do not consistently include exact announcement timestamps.
- Using a selection of large contemporary companies introduces potential survivorship and selection bias.
- Other market news may influence stock returns around recommendation events.
- The observed relationships do not establish causation.
- Financial Modeling Prep data is subject to licensing and redistribution restrictions.

Although JPMorgan exhibited the largest observed reaction magnitude, further research with a larger sample is necessary to determine whether these differences are systematic.

### Interactive Dashboard

The Streamlit dashboard includes:

- Research question and hypothesis
- Research methodology
- Bank comparison charts
- Statistical significance tests
- Regression analysis
- Interactive research filters
- Research limitations

The dashboard generates results using the research pipeline and authorized FMP API access. Hosted access and sharing remain subject to applicable data licensing restrictions.
### Dashboard Access and Reproducibility

The interactive dashboard is deployed using Streamlit Community Cloud.

Dashboard URL: https://fin-331-group-project-uh6womkhqewed8gadt4os3.streamlit.app

Access is subject to applicable data licensing and sharing permissions.

To launch the dashboard locally after configuring authorized FMP API access, run:

```bash
python run_all.py
streamlit run app.py
```

The final analysis includes 228 usable rating changes across 24 stocks, of which 10 satisfy the clean-event criteria. Historical earnings coverage could not be verified for 216 events.

The repository contains the research code and methodology required to regenerate the analysis. Raw data and generated output files are excluded because of data licensing restrictions. Full local reproduction requires authorized FMP API access or an authorized local data cache.
