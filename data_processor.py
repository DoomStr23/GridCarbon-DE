import pandas as pd

def clean_generation_data(df):
    """
    Groups raw ENTSO-E technologies into broader categories and averages into hourly data.
    """
    print(" Cleaning and grouping the data...")
    # Drop rows where absolutely every column is empty
    df = df.dropna(how='all')
    grouped_df = pd.DataFrame(index=df.index)

    # Use .get() to safely grab columns even if they don't exist in that specific timeframe
    grouped_df['Wind'] = df.get('Wind Offshore', 0) + df.get('Wind Onshore', 0)
    grouped_df['Solar'] = df.get('Solar', 0)
    grouped_df['Coal'] = df.get('Fossil Brown coal/Lignite', 0) + df.get('Fossil Hard coal', 0)
    grouped_df['Gas'] = df.get('Fossil Gas', 0) + df.get('Fossil Coal-derived gas', 0)
    
    total_generation = df.sum(axis=1)
    grouped_df['Other'] = total_generation - (grouped_df['Wind'] + grouped_df['Solar'] + grouped_df['Coal'] + grouped_df['Gas'])

    # Resample from 15-minute intervals to Hourly (H) to smooth out the data
    hourly_df = grouped_df.resample('H').mean()
    return hourly_df

def calculate_co2_intensity(df):
    """
    Calculates the hourly carbon intensity of the grid (gCO2eq/kWh).
    """
    print("Calculating carbon intensity...")
    
    # Approximate life-cycle emission factors (gCO2eq/kWh)
    factors = {
        'Coal': 820,
        'Gas': 490,
        'Other': 100,
        'Wind': 11,
        'Solar': 48
    }
    
    total_emissions = (
        (df['Coal'] * factors['Coal']) +
        (df['Gas'] * factors['Gas']) +
        (df['Other'] * factors['Other'])
    )
    
    total_generation = df['Wind'] + df['Solar'] + df['Coal'] + df['Gas'] + df['Other']
    
    df['CO2_Intensity_g_kWh'] = total_emissions / total_generation
    
    return df