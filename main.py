from src.data_loader import load_flight_data
from src.preprocessing import clean_flight_data
from src.feature_engineering import engineer_features
from src.eda import perform_eda
from src.visualization import create_dashboard
from src.database import load_to_db
from src.insights import generate_insights


def main():
    print("✈️ Airline Performance Analytics System")
    print("=" * 50)

    # File path
    path = "data/Airline_Operations_Revenue_Intelligence.csv"

    # 1. Load Data
    df = load_flight_data(path)

    # 2. Preprocess Data
    df = clean_flight_data(df)

    # 3. Feature Engineering
    df = engineer_features(df)

    # 4. Exploratory Data Analysis
    route_delay, aircraft_load, route_revenue, delay_distribution = perform_eda(df)

    # 5. Database Integration (Optional)
    db_result = load_to_db(df)

    if db_result is not None:
        print("\n📊 Top Delay Routes (SQL):")
        print(db_result)

    # 6. Business Insights
    insights, low_load = generate_insights(df)

    print("\nKey Insights:")
    print(insights)

    print("\nLow Load Flights Count:", low_load)

    # 7. Visualization Dashboard
    create_dashboard(df, route_delay, aircraft_load, route_revenue, delay_distribution)


if __name__ == "__main__":
    main()