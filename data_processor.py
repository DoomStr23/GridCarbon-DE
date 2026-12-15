import pandas as pd


def _col(df, name):
    return df[name].fillna(0) if name in df.columns else 0


def clean_generation_data(df):
    print("Cleaning and grouping the data...")
    df = df.dropna(how='all')
    grouped_df = pd.DataFrame(index=df.index)

    grouped_df['Wind'] = _col(df, 'Wind Offshore') + _col(df, 'Wind Onshore')
    grouped_df['Solar'] = _col(df, 'Solar')
    grouped_df['Coal'] = _col(df, 'Fossil Brown coal/Lignite') + _col(df, 'Fossil Hard coal')
    grouped_df['Gas'] = _col(df, 'Fossil Gas') + _col(df, 'Fossil Coal-derived gas')

    total_generation = df.fillna(0).sum(axis=1)
    grouped_df['Other'] = (total_generation - grouped_df[['Wind', 'Solar', 'Coal', 'Gas']].sum(axis=1)).clip(lower=0)

    return grouped_df.resample('h').mean()


def calculate_co2_intensity(df):
    print("Calculating carbon intensity...")
    df = df.copy()
    factors = {'Coal': 820, 'Gas': 490, 'Other': 100, 'Wind': 11, 'Solar': 48}

    total_emissions = sum(df[tech] * factor for tech, factor in factors.items())
    total_generation = df[list(factors.keys())].sum(axis=1)
    df['CO2_Intensity_g_kWh'] = total_emissions / total_generation.replace(0, pd.NA)

    return df


def add_market_metrics(df, prices):
    df = df.join(prices, how='left')
    valid = df.dropna(subset=['Day_Ahead_Price_EUR_MWh'])

    baseload = valid['Day_Ahead_Price_EUR_MWh'].mean()
    solar_capture = (valid['Solar'] * valid['Day_Ahead_Price_EUR_MWh']).sum() / (valid['Solar'].sum() or float('nan'))
    wind_capture = (valid['Wind'] * valid['Day_Ahead_Price_EUR_MWh']).sum() / (valid['Wind'].sum() or float('nan'))

    metrics = {
        'baseload': baseload,
        'solar_capture': solar_capture,
        'solar_rate': (solar_capture / baseload) * 100,
        'wind_capture': wind_capture,
        'wind_rate': (wind_capture / baseload) * 100,
        'neg_hours': int((valid['Day_Ahead_Price_EUR_MWh'] < 0).sum()),
    }
    return df, metrics