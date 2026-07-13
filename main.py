import os
import pandas as pd
from entsoe import EntsoePandasClient
from dotenv import load_dotenv

def main():
    # 1. Load the secret API key from the .env file
    load_dotenv()
    api_key = os.getenv('ENTSOE_API_KEY')

    # 2. Initialize the ENTSO-E client
    client = EntsoePandasClient(api_key=api_key)

    # 3. Define the time range and location
    # ENTSO-E requires timezone-aware timestamps (Europe/Berlin for Germany)
    tz = 'Europe/Berlin'
    end = pd.Timestamp.now(tz=tz)
    start = end - pd.Timedelta(days=100) # Fetch exactly the last 100 days
    
    country_code = 'DE_LU'  # The official bidding zone for Germany-Luxembourg

    print(f" Fetching generation data for {country_code} from {start.strftime('%Y-%m-%d %H:%M')} to {end.strftime('%Y-%m-%d %H:%M')}...\n")

    try:
        # 4. Fetch the data from the API
        df = client.query_generation(country_code, start=start, end=end)
        
        # ENTSO-E sometimes returns complex "MultiIndex" columns. 
        # We flatten them here to make the data easier to read.
        if isinstance(df.columns, pd.MultiIndex):
            df.columns = df.columns.droplevel(1)

        # 5. Display the results
        print("Successfully fetched data! Here are the last 5 hours:\n")
        print(df.tail()) # .tail() shows the last 5 rows of the DataFrame
        
        # 6. Save the data to a CSV file for future analysis
        df.to_csv("generation_data.csv")
        print("\n Data saved to 'generation_data.csv'")
        
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()