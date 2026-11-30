# FIN 331 Final Project Proposal

## Team Free Agents

**Team Members:** Lauren Bower and Victor Weiss

---

## 1. Research Question and Motivation

**Research Question:** Do analyst upgrades and downgrades from Goldman Sachs generate larger absolute standardized cumulative abnormal returns than those from Morgan Stanley or JPMorgan, regardless of the direction of the stock price movement?

Goldman Sachs, Morgan Stanley, and JPMorgan are three of the biggest names in finance, but we wanted to see if their analyst recommendations actually have the same influence on stock prices. We were especially interested in Goldman Sachs because of its reputation and whether investors take its recommendations more seriously than those from other major banks.

We thought this would be interesting to study because investors pay attention to what analysts at large financial institutions are saying about stocks. If Goldman Sachs upgrades or downgrades a company, does the stock price react more than it would to a similar recommendation from Morgan Stanley or JPMorgan? We want to see whether the name behind a recommendation really makes a difference.

Our primary focus is the magnitude of the market reaction rather than the direction of the stock price movement. By using absolute standardized cumulative abnormal returns, we can compare the strength of market reactions across the three banks while accounting for differences in stock volatility.

By comparing stock returns around these recommendations, we hope to find out whether Goldman Sachs is associated with stronger market reactions or whether the three banks produce relatively similar results. This could be useful for investors and portfolio managers who use analyst research when making investment decisions.

---

## 2. Data

For our project, we're using data from Financial Modeling Prep (FMP) to look at how stock prices react to analyst upgrades and downgrades. We're focusing on 25 large U.S. companies and comparing recommendations from Goldman Sachs, Morgan Stanley, and JPMorgan.

Our dataset begins in January 2010, with the final end date depending on the latest available data when we run the analysis. Each row represents one stock on a specific trading day. We're looking at daily stock prices, returns, analyst rating changes, and S&P 500 returns. Comparing individual stock returns to the overall market will help us see whether a stock moved more than we would normally expect.

### Main Variables

| Variable | What It Tells Us |
|---|---|
| `ticker` | Which stock we're looking at |
| `date` | The trading day |
| `adj_open`, `adj_close` | Adjusted opening and closing stock prices |
| `ret` | Daily stock return |
| `sp500_ret` | Daily S&P 500 return |
| `gs_change` | Whether Goldman Sachs upgraded or downgraded the stock |
| `ms_change` | Whether Morgan Stanley upgraded or downgraded the stock |
| `jpm_change` | Whether JPMorgan upgraded or downgraded the stock |
| `earnings` | Whether the company reported earnings |
| `other_changes` | Rating changes from other banks |

The most important information for our analysis is the date of each recommendation, which bank issued it, and how the stock performed around that date. We also want to account for earnings announcements and recommendations from other banks because those could influence stock prices at the same time.

### Data Collection

We're using `build_dataset.py` to download and organize the data from FMP. The original downloads are stored in `data/raw/`, and the combined dataset is saved in `data/clean/dataset.csv`.

We then use `build_events.py` to identify the upgrades and downgrades we're interested in studying. This lets us focus on how stocks perform around those recommendations instead of looking at every trading day.

Because FMP restricts sharing data under its free plan, each team member generates the dataset locally rather than uploading the full dataset to GitHub.

To improve reproducibility, we plan to provide permitted sample data and analytical outputs that can be evaluated without requiring access to our personal API keys.

### Sample Data

The dataset is designed to contain one row per stock per trading day, including prices, returns, rating changes, and earnings information.

The final sample period, number of observations, number of recommendation events, and permitted sample rows will be documented after running the complete analysis.

---

## 3. Methodology

### Event Study Approach

For our analysis, we're using an event study to measure how stock prices react when Goldman Sachs, Morgan Stanley, or JPMorgan issues an upgrade or downgrade.

An event study looks at stock returns around a specific event. In our case, the event is the date when an analyst changes their recommendation. We want to see whether the magnitude of the stock-price reaction differs depending on which bank made the recommendation.

We'll look at the stock's return on the day of the recommendation and over a three-day period surrounding the event. This will help us capture both the immediate reaction and any price movement right before or after the recommendation.

### Measuring Abnormal Returns

To measure the market reaction associated with each recommendation, we'll compare the stock's return to the S&P 500 return on the same day.

We'll calculate abnormal returns using:

**Abnormal Return = Stock Return - S&P 500 Return**

For example, if a stock increases by 3% while the S&P 500 increases by 1%, the abnormal return would be 2%.

This helps us account for movements in the overall market when evaluating individual stock performance.

We'll also calculate cumulative abnormal returns (CAR) over the three-day event window, which includes the day before the recommendation, the day of the recommendation, and the day after.

**CAR(-1,+1) = AR(-1) + AR(0) + AR(+1)**

This allows us to measure the cumulative abnormal stock-price movement around each recommendation.

### Standardized Cumulative Abnormal Returns

Different stocks have different levels of volatility. A large price movement for one stock might be relatively normal for another stock.

To account for these differences, we'll use standardized cumulative abnormal returns (SCAR), which scale cumulative abnormal returns relative to historical abnormal-return volatility.

Our primary measure will be the absolute standardized cumulative abnormal return, or |SCAR|.

Taking the absolute value allows us to measure the magnitude of the market reaction regardless of whether the abnormal return is positive or negative.

For example, a standardized cumulative abnormal return of -2.5 and one of +2.5 would both have an absolute value of 2.5. Although the stocks moved in different directions, the magnitude of their standardized reactions was the same.

### Comparing the Three Banks

Once we calculate standardized cumulative abnormal returns, we'll group the results by bank and recommendation type.

Our primary analysis will compare the average absolute standardized cumulative abnormal returns across Goldman Sachs, Morgan Stanley, and JPMorgan.

Rather than focusing on whether stock prices increase or decrease, we want to determine which bank's recommendations are associated with the largest market reactions relative to normal stock volatility.

We'll also compare recommendation-related reactions with a benchmark of ordinary trading days to help determine whether rating changes are associated with unusually large market movements.

We'll use statistical tests and regression analysis to examine whether differences in the magnitude of market reactions across the three banks are statistically significant.

As a secondary analysis, we'll examine upgrades and downgrades separately to determine whether stock prices move in the direction implied by the recommendation.

Our main goal is to determine whether Goldman Sachs recommendations are associated with stronger market reactions, rather than assuming its reputation automatically gives it more influence.

---

## 4. Potential Limitations and Robustness Checks

There are a few limitations we need to consider when interpreting our results.

### Earnings Announcements

One issue is that companies sometimes release earnings around the same time an analyst changes a recommendation.

If a stock moves significantly after an earnings announcement, we wouldn't necessarily know whether the movement was caused by the earnings news or the analyst recommendation.

To address this, we plan to identify recommendations that occur close to earnings announcements and examine how excluding these events affects our results.

### Other Analyst Recommendations

Another issue is that multiple banks might change their recommendations for the same stock around the same time.

If Goldman Sachs upgrades a company and another bank issues an upgrade that day, it becomes harder to determine which recommendation influenced the stock price.

We'll flag overlapping recommendations where the available data allows and compare our results with and without them.

### Recommendation Timing

Financial Modeling Prep provides recommendation dates, but precise announcement times may not be available.

This creates uncertainty about whether a recommendation was released before, during, or after market hours. For example, a recommendation released after the market closes may not affect the stock price until the following trading day.

Using a three-day event window helps reduce this issue, although it does not completely eliminate the limitation. Where possible, recommendation dates should be checked against timestamped sources.

### Stock Selection and Survivorship Bias

Our analysis focuses on 25 large U.S. companies selected based on their more recent market prominence.

Because we apply this selection to historical data beginning in 2010, our sample may introduce selection and survivorship bias. Companies that were previously large but later declined, merged, or ceased trading may not be represented.

As a result, our findings should be interpreted within the context of the selected companies rather than generalized to the entire stock market.

### Market Return Limitations

Our stock returns use adjusted stock prices, while the S&P 500 price index does not include dividend reinvestment.

This creates a potential inconsistency between individual stock returns and the market benchmark. We acknowledge that this could affect the abnormal-return calculations.

A dividend-adjusted market benchmark would provide a useful robustness check.

### Data Quality

Our data comes from Financial Modeling Prep, which may have missing information, duplicate recommendations, or incorrect dates.

We plan to check for duplicate observations, missing values, and inconsistencies when merging stock prices, market returns, and analyst recommendation data.

We also recognize that the number of available analyst recommendation events may differ across banks and stocks, which could affect the statistical power of our analysis.

Finally, even if we find that Goldman Sachs recommendations are associated with larger stock-price reactions, we can't prove that its reputation alone caused the difference. Other factors, such as the information contained in the recommendation or the companies being covered, could also matter.

---

## 5. Expected Results and Hypothesis

### Primary Hypothesis

Our main hypothesis is that Goldman Sachs analyst upgrades and downgrades will be associated with larger absolute standardized cumulative abnormal returns than similar recommendations from Morgan Stanley or JPMorgan.

We think this could happen because Goldman Sachs has a strong reputation in investment banking and equity research. Investors may place more weight on its recommendations, which could lead to larger market reactions regardless of direction.

### Null Hypothesis

Our null hypothesis is that the average absolute standardized cumulative abnormal return is equal across Goldman Sachs, Morgan Stanley, and JPMorgan.

### Secondary Analysis

As a secondary analysis, we will examine whether stock prices move in the expected direction following analyst upgrades and downgrades.

For upgrades, we would generally expect positive abnormal returns. For downgrades, we would generally expect negative abnormal returns.

However, these directional effects are separate from our primary hypothesis, which focuses on the magnitude of market reactions.

It's also possible that the three banks will produce similar results because they're all well-established financial institutions.

We won't know whether our hypothesis is supported until we complete the analysis and compare the results.

---

## 6. Dashboard and Presentation Plan

We plan to use Streamlit to create an interactive dashboard that makes our findings easier to understand.

The dashboard will focus on comparing the magnitude of market reactions to recommendations from Goldman Sachs, Morgan Stanley, and JPMorgan.

### Planned Dashboard Features

**1. Bank Comparison**

A chart comparing average absolute standardized cumulative abnormal returns across the three banks. This will help us see whether one bank's recommendations are associated with larger stock-price movements relative to normal stock volatility.

**2. Upgrades vs. Downgrades**

A comparison showing how stocks react to positive and negative recommendation changes. This will serve as a secondary analysis of whether market reactions are consistent with the direction of analyst recommendations.

**3. Event Study Chart**

A graph showing abnormal returns around the recommendation date, where the available analytical outputs support it. This will help us visualize when stock prices react and whether the effects continue after the event.

**4. Statistical Results**

A table showing average absolute standardized cumulative abnormal returns, sample sizes, confidence intervals, and statistical tests comparing the banks.

**5. Ordinary Trading Day Benchmark**

A comparison between market reactions surrounding analyst recommendations and ordinary trading days without nearby recommendation events.

**6. Regression Results**

A summary of the regression results examining whether the bank issuing a recommendation is associated with the magnitude of the market reaction.

**7. Interactive Filters**

Where supported by the available data, we'll include filters that allow users to select a bank, recommendation type, or individual stock.

### Intended Audience

Our dashboard is intended for investors, portfolio managers, and students interested in how analyst research affects financial markets.

The goal is to make the results understandable without requiring someone to read through all the underlying Python code or statistical output.

We think the dashboard could be useful for investors who want to understand whether recommendations from certain financial institutions are associated with stronger stock-price reactions.

We plan to deploy the dashboard using Streamlit Community Cloud and provide a working URL in our GitHub repository.

---

## 7. Project Workflow

Our team is using Python and GitHub to organize the project.

The analysis is divided into four main steps:

| Step | Script | Purpose |
|---|---|---|
| 1 | `build_dataset.py` | Download and organize stock and analyst data |
| 2 | `build_events.py` | Identify upgrades, downgrades, and event windows |
| 3 | `analyze_events.py` | Calculate abnormal returns, standardized returns, and statistical comparisons |
| 4 | `make_report.py` | Generate tables, figures, and a written summary |

The full analysis pipeline is designed to run using:

`python run_all.py`

After the analysis is complete, we'll use the generated tables and figures to populate our Streamlit dashboard in `app.py`.

Keeping the data analysis and dashboard separate should make it easier to update the results if we make changes to the dataset or methodology.

We also plan to improve reproducibility by documenting the required dependencies, data inputs, and instructions for running the project. Where licensing permits, we'll provide sample data and analytical outputs that can be evaluated without an FMP API key.

---

## 8. References

Financial Modeling Prep. (n.d.). *Financial market data and APIs*. https://financialmodelingprep.com/

Streamlit. (n.d.). *Streamlit documentation*. https://docs.streamlit.io/

Womack, K. L. (1996). Do brokerage analysts' recommendations have investment value? *The Journal of Finance, 51*(1), 137–167. https://doi.org/10.1111/j.1540-6261.1996.tb05205.x

---

## 9. Conclusion

Overall, our project focuses on whether the financial institution behind an analyst recommendation is associated with differences in how strongly the stock market reacts.

We're particularly interested in Goldman Sachs because of its reputation and whether its recommendations are associated with larger absolute standardized cumulative abnormal returns compared to Morgan Stanley and JPMorgan.

By using stock-price data, an event study, and statistical comparisons, we hope to better understand whether the magnitude of market reactions differs across major financial institutions.

Our primary analysis focuses on the magnitude of market reactions regardless of direction, while our secondary analysis examines whether stock prices move in the direction implied by analyst recommendations.

Our goal is to present the findings in a way that's accessible to investors, portfolio managers, and students through an interactive Streamlit dashboard.

---

## 10. Proposal Revision

Following the Checkpoint 2 instructor audit, we revised our research question and methodology to align with the primary measure used in our analysis.

The original proposal emphasized larger positive abnormal returns following upgrades and larger negative abnormal returns following downgrades. The revised proposal instead focuses on absolute standardized cumulative abnormal returns as the primary measure of market reaction magnitude.

Directional abnormal returns remain part of our secondary analysis.

This revision maintains our original motivation of comparing Goldman Sachs, Morgan Stanley, and JPMorgan while making the research question consistent with the intended analytical approach.

We also expanded our discussion of data limitations and reproducibility in response to the instructor's feedback.
