import os
import pandas as pd
from entsoe import EntsoePandasClient
from dotenv import load_dotenv


def _get_client(days):
    load_dotenv()
    api_key = os.getenv('ENTSOE_API_KEY')
    if not api_key:
        raise ValueError("API key not found. Please check your .env file.")

    end = pd.Timestamp.now(tz='Europe/Berlin')
    start = end - pd.Timedelta(days=days)
    return EntsoePandasClient(api_key=api_key), start, end


def fetch_entsoe_data(days=100, country_code='DE_LU'):
    client, start, end = _get_client(days)
    print(f"Fetching generation data for {country_code} from {start.strftime('%Y-%m-%d')} to {end.strftime('%Y-%m-%d')}...")

    df = client.query_generation(country_code, start=start, end=end)
    if isinstance(df.columns, pd.MultiIndex):
        df = df.xs('Actual Aggregated', level=1, axis=1)

    return df


def fetch_day_ahead_prices(days=100, country_code='DE_LU'):
    client, start, end = _get_client(days)
    print(f"Fetching day-ahead prices for {country_code}...")

    prices = client.query_day_ahead_prices(country_code, start=start, end=end)
    return prices.resample('h').mean().rename('Day_Ahead_Price_EUR_MWh')