# Import our new module!
from data_fetcher import fetch_entsoe_data
from data_processor import clean_generation_data, calculate_co2_intensity
from visualiser import create_dashboard

def main():
    try:
        # 1. Use our function to get the data
        raw_df = fetch_entsoe_data(days=100)
        
        # 2. Clean the data and calculate CO2
        clean_df = clean_generation_data(raw_df)
        final_df = calculate_co2_intensity(clean_df)
        
        # 3. Display the results
        print("\n Successfully processed data! Here are the last 5 hours:\n")
        print(final_df.tail())
        
        # 4. Generate the dashboard
        create_dashboard(final_df)
        
        # 5. Save it
        final_df.to_csv("generation_data.csv")
        print("\n Data saved to 'generation_data.csv'")
        
    except Exception as e:
        print(f" An error occurred: {e}")

if __name__ == "__main__":
    main()