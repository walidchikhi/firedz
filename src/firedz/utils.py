import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from functools import reduce


"""
Class to handle fire risk calculations.
"""
def read_data(file_path):
    """
    Read data from a given file path.
        """
    try:
        data = pd.read_csv(file_path, delim_whitespace=True)
        return data
    except Exception as e:
        print(f"Error reading file {file_path}: {e}")
        return None
    
    
def merge_data(data_list):
    """
    Merge multiple dataframes on longitude and latitude.
    """
    merged_data = reduce(lambda left, right: pd.merge(left, right, on=['longitude', 'latitude']), data_list)
    return merged_data
    # Merge all dataframes
    
def convert_data(df,variable):
    """ 
    simple conversion from Kelvin to Celsius 
    and
    relative humidity to percentage
    """
        
    if df[variable].min() > 200:
        df[variable] -= 273.15
        
    elif df[variable].max() <= 1:
        df[variable] *= 100
        
    return df
    
def get_lon_lat(df):
    """
    get the longitude and latitude from the data
    """
    try:
        lon = df['longitude'].values or df['lon'].values
        lat = df['latitude'].values or  df['lat'].values   
            # Check if lon and lat are in the correct format
        if not isinstance(lon, (list, np.ndarray)) or not isinstance(lat, (list, np.ndarray)):
            raise ValueError("Longitude and latitude must be in list or numpy array format.")
        return lon, lat
    except KeyError:
        raise KeyError("Longitude and latitude columns not found in the dataframe. please try rename the columns to 'lon' and 'lat' or 'longitude' and 'latitude' respectively.just provide you lon/lat cols names as arguments")



def prepare_grids_from_table(table, lon_col , lat_col, value_col):
    """
    Prépare les grilles 2D (longitude, latitude, valeur) à partir d'une table.

    Paramètres :
    - table : DataFrame contenant les colonnes de longitude, latitude, et valeurs.
    - lon_col, lat_col, value_col : noms des colonnes correspondantes.

    Retourne :
    - lon_grid, lat_grid, value_grid : grilles 2D numpy.
    """
    lons = sorted(table[lon_col].unique())
    lats = sorted(table[lat_col].unique())
    lon_grid, lat_grid = np.meshgrid(lons, lats)
    value_grid = np.array(table[value_col]).reshape(lat_grid.shape)
    return lon_grid, lat_grid, value_grid
  

def assign_vigilance(index_value, thresholds, labels):
    """
    Assign vigilance level based on HDW value.

    Parameters:
    - index_value: float, value of HDW
    - thresholds: list of float, thresholds defining the vigilance classes (must be sorted ascending)
    - labels: list of str, labels corresponding to each vigilance class

    Returns:
    - str: assigned vigilance label
    """

    for i in range(len(thresholds) - 1):
        if thresholds[i] <= index_value < thresholds[i + 1]:
            return labels[i]
    
    # Si la valeur dépasse tous les seuils
    return labels[-1]
