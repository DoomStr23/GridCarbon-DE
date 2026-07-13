from data_fetcher import fetch_entsoe_data

def main():
    try:
        # 1. Use our modular function to get the data
        raw_df = fetch_entsoe_data(days=100)
        
        # 2. Display the results
        print("\n Successfully fetched data! Here are the last 5 hours:\n")
        print(raw_df.tail())
        
        # 3. Save it
        raw_df.to_csv("generation_data.csv")
        print("\n Data saved to 'generation_data.csv'")
        
    except Exception as e:
        print(f" An error occurred: {e}")

if __name__ == "__main__":
    main()