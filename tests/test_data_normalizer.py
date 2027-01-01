
from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data

def main():
    print("Testing AtmoSync Data Normalizer...")

    df, report = get_historical_data()

    normalized_df = normalize_historical_data(df)

    print("\nBEFORE NORMALIZATION")
    print("Records:", len(df))

    print("\nAFTER NORMALIZATION")
    print("Records:", len(normalized_df))
    print("Columns:", len(normalized_df.columns))
    print("Missing values:", normalized_df.isnull().sum().sum())
    print("Duplicate rows:", normalized_df.duplicated().sum())

    print("\nDATA TYPES")
    print(normalized_df.dtypes)

    print("\nNORMALIZATION SUCCESSFUL!")

if __name__ == "__main__":
    main()
