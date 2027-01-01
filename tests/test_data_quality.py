
print("AtmoSync Data Quality Test Started!")

from services.historical_data_service import get_historical_data
from core.data_normalizer import normalize_historical_data
from core.data_quality import check_data_quality

print("Imports successful!")

def main():
    print("\nLoading historical dataset...")

    df, _ = get_historical_data()

    print("Dataset loaded:", len(df), "records")

    df = normalize_historical_data(df)

    print("Normalization completed!")

    report = check_data_quality(df)

    print("\n========== DATA QUALITY REPORT ==========")

    for key, value in report.items():
        print(f"{key}: {value}")

    print("\n========== TEST COMPLETED ==========")

if __name__ == "__main__":
    main()
