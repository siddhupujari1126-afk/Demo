
import pandas as pd


def generate_environmental_insights(df):
    insights = []

    if df.empty:
        return ["No data available for generating insights."]

    data = df.copy()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["AQI"] = pd.to_numeric(data["AQI"], errors="coerce")

    data = data.dropna(subset=["date", "AQI"])

    if data.empty:
        return ["No valid AQI records available."]

    # 1. Overall AQI
    average_aqi = data["AQI"].mean()

    insights.append(
        f"The average AQI across the selected period is "
        f"{average_aqi:.2f}."
    )

    # 2. Highest AQI
    highest_record = data.loc[data["AQI"].idxmax()]

    insights.append(
        f"The highest recorded AQI was "
        f"{highest_record['AQI']:.0f} on "
        f"{highest_record['date'].strftime('%d %B %Y')}."
    )

    # 3. Dominant pollutant
    if "AQI_main_pollutant" in data.columns:
        pollutant = (
            data["AQI_main_pollutant"]
            .dropna()
            .value_counts()
        )

        if not pollutant.empty:
            insights.append(
                f"{pollutant.index[0]} was the most frequently "
                f"recorded dominant pollutant."
            )

    # 4. Yearly AQI comparison
    data["year"] = data["date"].dt.year

    yearly = data.groupby("year")["AQI"].mean()

    if len(yearly) >= 2:
        latest_year = yearly.index.max()
        previous_year = latest_year - 1

        if previous_year in yearly.index:
            latest = yearly.loc[latest_year]
            previous = yearly.loc[previous_year]

            change = latest - previous

            if change > 0:
                message = "increased"
            elif change < 0:
                message = "decreased"
            else:
                message = "remained unchanged"

            insights.append(
                f"Average AQI {message} by "
                f"{abs(change):.2f} points in {latest_year} "
                f"compared with {previous_year}."
            )

    # 5. Temperature and AQI relationship
    if "temp_mean_C" in data.columns:
        temperature = pd.to_numeric(
            data["temp_mean_C"],
            errors="coerce",
        )

        correlation_data = pd.DataFrame({
            "AQI": data["AQI"],
            "temperature": temperature,
        }).dropna()

        if len(correlation_data) >= 3:
            correlation = correlation_data.corr().iloc[0, 1]

            if pd.notna(correlation):
                insights.append(
                    f"The correlation between temperature and "
                    f"AQI is {correlation:.2f}."
                )

    # 6. Highest AQI category
    if "AQI_category" in data.columns:
        categories = data["AQI_category"].dropna().value_counts()

        if not categories.empty:
            insights.append(
                f"{categories.index[0]} is the most frequently "
                f"recorded AQI category."
            )

    return insights
