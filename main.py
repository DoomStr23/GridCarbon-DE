from data_fetcher import fetch_entsoe_data, fetch_day_ahead_prices
from data_processor import clean_generation_data, calculate_co2_intensity, add_market_metrics
from visualiser import create_dashboard


def main():
    try:
        raw_df = fetch_entsoe_data(days=100)
        prices = fetch_day_ahead_prices(days=100)

        clean_df = clean_generation_data(raw_df)
        co2_df = calculate_co2_intensity(clean_df)
        final_df, metrics = add_market_metrics(co2_df, prices)

        print(f"\nBaseload: €{metrics['baseload']:.2f}/MWh | Solar Capture: €{metrics['solar_capture']:.2f} ({metrics['solar_rate']:.1f}%) | Wind Capture: €{metrics['wind_capture']:.2f} ({metrics['wind_rate']:.1f}%) | Negative Hours: {metrics['neg_hours']}")
        print("\nLast 5 hours:\n", final_df.tail())

        create_dashboard(final_df, metrics)
        final_df.to_csv("generation_data.csv")
        print("\nData saved to 'generation_data.csv'")

    except Exception as e:
        print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()