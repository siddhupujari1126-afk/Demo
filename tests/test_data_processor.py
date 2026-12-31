
from services.historical_data_service import get_historical_data
from core.data_processor import process_historical_data


def main():
    print("Testing AtmoSync Data Processing Engine...")

    df, validation_report = get_historical_data()

    print("\nORIGINAL DATA VALIDATION")
    for key, value in validation_report.items():
        print(f"{key}: {value}")

    processed_df, processing_report = process_historical_data(df)

    print("\nPROCESSING REPORT")
    for key, value in processing_report.items():
        print(f"{key}: {value}")

    print("\nPROCESSED DATA PREVIEW")
    print(processed_df.head())

    print("\nDATA TYPES")
    print(processed_df.dtypes)



if __name__ == "__main__":
    main()
