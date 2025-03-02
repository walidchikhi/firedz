import pandas as pd
import numpy as np

def calculate_ffmc(temp, humidity, wind, prev_ffmc=85):
    mo = 147.2 * (101 - prev_ffmc) / (59.5 + prev_ffmc)
    if humidity > 10:
        ed = 0.942 * (humidity ** 0.679) + 11 * np.exp((humidity - 100) / 10) + 0.18 * (21.1 - temp) * (1 - np.exp(-0.115 * humidity))
    else:
        ed = 0.618 * (humidity ** 0.753) + 10 * np.exp((humidity - 100) / 10) + 0.18 * (21.1 - temp) * (1 - np.exp(-0.115 * humidity))
    
    ko = 0.424 * (1 - (humidity / 100) ** 1.7) + 0.0694 * (wind ** 0.5) * (1 - (humidity / 100) ** 8)
    kd = ko * 0.581 * np.exp(0.0365 * temp)
    m = ed - (ed - mo) / (10 ** kd)
    new_ffmc = 59.5 * (250 - m) / (147.2 + m)
    return max(0, min(101, new_ffmc))

def calculate_dmc(temp, humidity, rain, prev_dmc=6):
    re = 0.92 * rain - 1.27
    if re < 0:
        re = 0
    mr = 20 + 280 / np.exp(0.023 * prev_dmc)
    mo = mr + (1000 * re) / (48.77 + re)
    kd = 1.894 * (temp + 1.1) * (100 - humidity) * (1e-6)
    new_dmc = 244.72 - 43.43 * np.log(mo - 20) + kd
    return max(0, new_dmc)

def calculate_dc(temp, rain, prev_dc=15):
    rd = 0.83 * rain - 1.27
    if rd < 0:
        rd = 0
    qw = 800 * np.exp(-prev_dc / 400) + 3.937 * rd
    new_dc = 400 * np.log(800 / qw)
    return max(0, new_dc)

def calculate_fwi(ffmc, dmc, dc):
    isi = 0.208 * np.exp(0.05039 * ffmc)
    bui = 0.1 * dmc * dc / (dmc + dc)
    fwi = isi * bui * 0.1
    return max(0, fwi), isi,bui 

def process_fwi_data(file_path):
    df = pd.read_csv(file_path).dropna(axis=1, how="all")  # Removes empty columns


    # Ensure correct column names
    required_columns = {'Temperature', 'humidite', 'Wind', 'preceptation'}
    missing_columns = required_columns - set(df.columns)
    
    if missing_columns:
        raise ValueError(f"Missing column(s) in CSV: {missing_columns}")

    df['FFMC'] = df.apply(lambda row: calculate_ffmc(row['Temperature'], row['humidite'], row['Wind']), axis=1)
    df['DMC'] = df.apply(lambda row: calculate_dmc(row['Temperature'], row['humidite'], row['preceptation']), axis=1)
    df['DC'] = df.apply(lambda row: calculate_dc(row['Temperature'], row['preceptation']), axis=1)
    df['FWI'] = df.apply(lambda row: calculate_fwi(row['FFMC'], row['DMC'], row['DC'])[0], axis=1)
    df['BUI'] = df.apply(lambda row: calculate_fwi(row['FFMC'], row['DMC'], row['DC'])[2], axis=1)
    df['ISI'] = df.apply(lambda row: calculate_fwi(row['FFMC'], row['DMC'], row['DC'])[1], axis=1)

    return df

# File path
file_path = "/Users/imad/Desktop/fire_indexes/input.csv"

# Process data
try:
    df_result = process_fwi_data(file_path)
    output_path = "/Users/imad/Desktop/fire_indexes/output.csv"
    df_result.to_csv(output_path, index=False)
    print(f"FWI calculations completed. Output saved to: {output_path}")
except Exception as e:
    print(f"Error: {e}")
