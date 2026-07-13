import os
import pandas as pd
from entsoe import EntsoePandasClient
from dotenv import load_dotenv

def fetch_entsoe_data(days=100, country_code='DE_LU'):
    """
    Connects to the ENTSO-E API and downloads raw generation data.
    """
    # Load the secret API key from the .env file
    load_dotenv()
    api_key = os.getenv('ENTSOE_API_KEY')
    
    if not api_key:
        raise ValueError(" API key not found. Please check your .env file.")
    
    # Initialize the ENTSO-E client
    client = EntsoePandasClient(api_key=api_key)
    
    # Define the time range
    tz = 'Europe/Berlin'
    end = pd.Timestamp.now(tz=tz)
    start = end - pd.Timedelta(days=days)
    
    print(f" Fetching generation data for {country_code} from {start.strftime('%Y-%m-%d')} to {end.strftime('%Y-%m-%d')}...")
    
    # Fetch the data from the API
    df = client.query_generation(country_code, start=start, end=end)
    
    # ENTSO-E sometimes returns complex "MultiIndex" columns. Flatten them.
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.droplevel(1)
        
    return df