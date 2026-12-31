from services.historical_data_service import (
    get_historical_data,
    get_dataset_summary,
)


def main():
    print("\nTesting AtmoSync Historical Data Engine...")

    df, report = get_historical_data()

    print("\nDATASET VALIDATION")
    for key, value in report.items():
        print(f"{key}: {value}")

    print("\nDATASET SUMMARY")
    summary = get_dataset_summary(df)

    for key, value in summary.items():
        print(f"{key}: {value}")

    print("\nFIRST FIVE RECORDS")
    print(df.head())


if __name__ == "__main__":
    main()