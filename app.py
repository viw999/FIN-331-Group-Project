import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="Analyst Rating Impact",
    page_icon="📈",
    layout="wide"
)

from run_all import run_pipeline
import os

BASE = Path(__file__).resolve().parent

if os.environ.get("FMP_API_KEY"):
    if not (BASE / "outputs" / "table_1_bank_comparison.csv").exists():
        with st.spinner("Generating research results..."):
            try:
                run_pipeline()
            except Exception:
                st.error("Pipeline failed. Check the private app logs.")
                st.stop()
OUTPUTS = BASE / "dashboard_results"

if not OUTPUTS.exists():
    OUTPUTS = BASE / "outputs"


def load_table(filename):
    path = OUTPUTS / filename
    if path.exists():
        return pd.read_csv(path)
    return pd.DataFrame()


comparison = load_table("table_1_bank_comparison.csv")
tests = load_table("table_2_bank_tests.csv")
regression = load_table("table_3_regression.csv")
direction = load_table("table_4_direction.csv")
profile = load_table("table_5_bank_profile.csv")

st.title("Analyst Rating Impact Dashboard")
st.caption("FIN 331 Final Project | Team Free Agents")
st.caption("Lauren Bower and Victor Weiss")

st.sidebar.title("Team Free Agents")

page = st.sidebar.radio(
    "Navigation",
    [
        "Introduction",
        "Methodology",
        "Results",
        "Explore",
        "Limitations"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Data Source: Financial Modeling Prep")
st.sidebar.caption("Benchmark: S&P 500")


if page == "Introduction":

    st.header("Research Question")

    st.info(
        "Do analyst upgrades and downgrades from Goldman Sachs "
        "generate larger absolute standardized cumulative "
        "abnormal returns than those from Morgan Stanley or "
        "JPMorgan, regardless of the direction of the stock "
        "price movement?"
    )

    st.header("Why This Matters")

    st.write(
        "Investors use analyst recommendations when making "
        "investment decisions. Our project examines whether "
        "recommendations from different financial institutions "
        "are associated with different magnitudes of stock "
        "price reactions."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Investment Banks", "3")
    col2.metric("Selected Companies", "25")
    col3.metric("Main Event Window", "3 Days")

    st.subheader("Investment Banks")

    a, b, c = st.columns(3)

    a.info("Goldman Sachs")
    b.info("Morgan Stanley")
    c.info("JPMorgan")

    st.header("Our Hypothesis")

    st.write(
        "We hypothesize that Goldman Sachs recommendations "
        "are associated with larger absolute standardized "
        "cumulative abnormal returns because investors may "
        "place greater weight on its analyst recommendations."
    )

    st.subheader("Null Hypothesis")

    st.write(
        "The average absolute standardized cumulative abnormal "
        "return is equal across the three investment banks."
    )

    st.subheader("Project Objectives")

    st.markdown("""
    - Compare the magnitude of market reactions across banks.
    - Compare recommendation events with ordinary trading days.
    - Examine differences between upgrades and downgrades.
    - Test whether differences are statistically significant.
    - Evaluate the robustness of our findings.
    """)


elif page == "Methodology":

    st.header("Research Methodology")

    st.subheader("1. Data Collection")

    st.write(
        "Our study uses historical stock prices, analyst "
        "recommendations, earnings dates, and S&P 500 returns "
        "from Financial Modeling Prep."
    )

    st.subheader("2. Abnormal Returns")

    st.latex(r"AR_{i,t} = R_{i,t} - R_{m,t}")

    st.write(
        "Abnormal returns measure the difference between "
        "an individual stock's return and the market return."
    )

    st.subheader("3. Cumulative Abnormal Returns")

    st.latex(r"CAR_{i} = \sum_{t=-1}^{+1} AR_{i,t}")

    st.write(
        "Our main event window includes the trading day before "
        "the recommendation, the recommendation day, and the "
        "following trading day."
    )

    c1, c2, c3 = st.columns(3)

    c1.info("Day -1: Before")
    c2.success("Day 0: Recommendation")
    c3.info("Day +1: After")

    st.subheader("4. Standardized Returns")

    st.write(
        "Cumulative abnormal returns are standardized relative "
        "to historical abnormal-return volatility so that "
        "stocks with different volatility levels can be compared."
    )

    st.latex(r"\text{Reaction Magnitude} = |SCAR|")

    st.write(
        "Taking the absolute value allows us to measure "
        "the magnitude of the reaction regardless of direction."
    )

    st.subheader("5. Clean Events")

    st.write(
        "The primary analysis focuses on events without nearby "
        "earnings announcements or overlapping rating changes "
        "from the three banks being studied."
    )

    st.subheader("6. Statistical Analysis")

    st.markdown("""
    - Average and median absolute standardized returns
    - Matched ordinary trading day comparisons
    - Stock-level bootstrap confidence intervals
    - Stock-clustered statistical tests
    - Welch t-tests
    - Mann-Whitney tests
    - Regression with year and recommendation-type controls
    - Alternative event windows and robustness checks
    """)


elif page == "Results":

    st.header("Research Results")

    if comparison.empty:

        st.warning(
            "The analytical results have not been made "
            "available to this dashboard yet."
        )

        st.write(
            "The research pipeline generates the statistical "
            "tables and figures. Results will appear here "
            "when authorized output files are available."
        )

    else:

        main = comparison[
            (comparison["events_included"] == "clean events")
            & (comparison["window"] == "days -1..+1")
            & (comparison["calls"] == "All calls")
            & (comparison["bank"] != "All banks")
        ].copy()

        main = main.dropna(subset=["mean_size"])

        st.subheader("Main Bank Comparison")

        st.caption(
            "Three-day event window, clean events, "
            "upgrades and downgrades combined."
        )

        if not main.empty:

            columns = st.columns(len(main))

            for col, (_, row) in zip(columns, main.iterrows()):
                col.metric(
                    row["bank"],
                    f'{row["mean_size"]:.3f}',
                    help="Average absolute standardized CAR"
                )

            chart = main.set_index("bank")[
                ["mean_size", "ordinary_mean_size"]
            ].rename(columns={
                "mean_size": "Rating Changes",
                "ordinary_mean_size": "Ordinary Days"
            })

            st.bar_chart(chart, stack=False)

            st.caption(
                "Larger values indicate larger standardized "
                "stock-price reactions, regardless of direction."
            )

            st.subheader("Summary Statistics")

            st.dataframe(
                main[[
                    "bank",
                    "events",
                    "stocks",
                    "mean_size",
                    "ci_low",
                    "ci_high",
                    "median_size",
                    "ordinary_mean_size",
                    "times_ordinary"
                ]].round(3),
                use_container_width=True,
                hide_index=True
            )

            largest = main.loc[main["mean_size"].idxmax()]

            st.info(
                f'{largest["bank"]} has the largest observed '
                f'average reaction magnitude '
                f'({largest["mean_size"]:.3f}). '
                "This descriptive result does not establish "
                "statistical significance."
            )

        else:
            st.info("No usable primary comparison rows found.")

    st.subheader("Statistical Significance")

    if not tests.empty:

        main_tests = tests[
            (tests["version"] ==
             "MAIN: days -1..+1, clean events")
            & tests["question"].str.startswith(
                "Goldman Sachs vs", na=False
            )
        ].copy()

        st.dataframe(
            main_tests[[
                "question",
                "gap",
                "gap_low",
                "gap_high",
                "p_clustered"
            ]].round(6),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "The primary pairwise comparisons use a "
            "0.025 significance threshold to account for "
            "two comparisons with Goldman Sachs."
        )

        for _, row in main_tests.iterrows():

            p = row["p_clustered"]

            if pd.isna(p):
                st.info(
                    f'{row["question"]}: '
                    "Insufficient statistical information."
                )

            elif p < 0.025:
                st.success(
                    f'{row["question"]}: statistically '
                    f'significant difference (p = {p:.6f}).'
                )

            else:
                st.info(
                    f'{row["question"]}: insufficient '
                    f'evidence of a difference (p = {p:.6f}).'
                )

    else:
        st.info("Statistical test results are not available.")

    st.subheader("Regression Analysis")

    if not regression.empty:

        main_regression = regression[
            regression["regression"] ==
            "MAIN: size, days -1..+1, clean events"
        ]

        st.dataframe(
            main_regression[[
                "term",
                "coefficient",
                "std_error",
                "ci_low",
                "ci_high",
                "p_value",
                "r_squared"
            ]].round(6),
            use_container_width=True,
            hide_index=True
        )

        st.caption(
            "Goldman Sachs is the reference bank. "
            "Bank coefficients measure differences in reaction "
            "magnitude relative to Goldman Sachs, holding "
            "the included controls constant."
        )

    else:
        st.info("Regression results are not available.")

    st.subheader("Research Figures")

    images = sorted(OUTPUTS.glob("*.png"))

    if images:
        for image in images:
            st.image(
                str(image),
                caption=image.stem.replace("_", " ").title()
            )
    else:
        st.info("Research figures are not available yet.")
    st.subheader("Final Conclusion")

    st.write("""
    Our findings do not support the hypothesis that Goldman Sachs
    rating changes are associated with larger standardized abnormal
    price movements than Morgan Stanley or JP Morgan.

    JP Morgan had the largest observed average movement, but
    neither comparison with Goldman Sachs was statistically
    significant. This conclusion remained consistent across
    seven alternative robustness checks.
    """)

    st.warning("""
    Only 10 of the 228 usable events met our clean-event criteria,
    including just one downgrade. Incomplete earnings data and
    limited statistical power prevent strong conclusions about
    relative bank influence or causality.
    """)

    report = OUTPUTS / "report.txt"

    if report.exists():
        with st.expander("Read Full Research Report"):
            st.text(report.read_text(encoding="utf-8"))


elif page == "Explore":

    st.header("Explore the Data")

    st.write(
        "Use the filters below to compare reaction magnitudes "
        "across banks, recommendation types, and event windows."
    )

    if comparison.empty:

        st.warning(
            "Interactive results will become available "
            "when the analytical output files are provided."
        )

    else:

        col1, col2 = st.columns(2)

        banks = [
            bank for bank in comparison["bank"].dropna().unique()
            if bank != "All banks"
        ]

        with col1:

            selected_banks = st.multiselect(
                "Select Investment Banks",
                banks,
                default=banks
            )

            calls = st.selectbox(
                "Recommendation Type",
                ["All calls", "Upgrades", "Downgrades"]
            )

        with col2:

            window = st.selectbox(
                "Event Window",
                ["days -1..+1", "day 0"]
            )

            sample = st.selectbox(
                "Event Sample",
                ["clean events", "all used events"]
            )

        filtered = comparison[
            comparison["bank"].isin(selected_banks)
            & (comparison["calls"] == calls)
            & (comparison["window"] == window)
            & (comparison["events_included"] == sample)
        ].copy()

        filtered = filtered.dropna(subset=["mean_size"])

        if not filtered.empty:

            st.subheader("Reaction Magnitude")

            chart = filtered.set_index("bank")[
                ["mean_size", "ordinary_mean_size"]
            ].rename(columns={
                "mean_size": "Rating Changes",
                "ordinary_mean_size": "Ordinary Days"
            })

            st.bar_chart(chart)

            st.dataframe(
                filtered.round(4),
                use_container_width=True,
                hide_index=True
            )

        else:
            st.warning("No results match the selected filters.")

        if not direction.empty:

            st.subheader("Directional Market Reactions")

            days = [
                "day -3",
                "day -2",
                "day -1",
                "day 0",
                "day +1",
                "day +2",
                "day +3"
            ]

            directional = direction[
                direction["bank"].isin(selected_banks)
                & (direction["calls"] == calls)
                & (direction["events_included"] == sample)
                & direction["window"].isin(days)
            ]

            if not directional.empty:

                chart = directional.pivot_table(
                    index="window",
                    columns="bank",
                    values="mean_move_pct"
                ).reindex(days)

                st.line_chart(chart)

                st.caption(
                    "Positive values indicate movement in "
                    "the direction of the recommendation. "
                    "Downgrade returns are sign-adjusted. "
                    "Values are expressed as percentages."
                )

        if not profile.empty:

            st.subheader("Bank and Sample Characteristics")

            st.dataframe(
                profile[
                    profile["bank"].isin(selected_banks)
                ],
                use_container_width=True,
                hide_index=True
            )


elif page == "Limitations":

    st.header("Research Limitations")

    st.subheader("Recommendation Timing")

    st.write(
        "The data contains recommendation dates but does not "
        "consistently provide precise announcement timestamps. "
        "The three-day event window helps address this issue "
        "but does not eliminate it."
    )

    st.subheader("Selection and Survivorship Bias")

    st.write(
        "The study applies a selection of 25 large U.S. "
        "companies to historical data. This may exclude "
        "companies that were previously prominent but later "
        "declined or ceased trading."
    )

    st.subheader("Earnings and Overlapping Events")

    st.write(
        "Other financial news and analyst recommendations "
        "may influence stock prices around the same time. "
        "Clean-event screening reduces some of this concern "
        "but cannot eliminate all confounding information."
    )

    st.subheader("Market Benchmark")

    st.write(
        "The S&P 500 price index excludes dividend "
        "reinvestment, which may create inconsistencies "
        "when compared with adjusted individual stock returns."
    )

    st.subheader("Data Access and Reproducibility")

    st.write(
        "Financial Modeling Prep data is subject to licensing "
        "restrictions. The full research pipeline can be "
        "rebuilt locally with authorized data access. "
        "Only permitted results should be published."
    )

    st.subheader("Statistical Limitations")

    st.write(
        "The number of stocks and recommendation events "
        "limits statistical power. A statistically insignificant "
        "result does not prove that the banks have identical "
        "effects."
    )

    st.subheader("Correlation vs. Causation")

    st.write(
        "Differences in market reactions do not establish "
        "that a bank's reputation caused those differences. "
        "Other factors may influence the results."
    )


st.divider()

st.caption(
    "FIN 331 | Lehigh University | Team Free Agents"
)

