import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from functools import reduce
import logging

logger = logging.getLogger(__name__)


"""
Class to handle fire risk calculations.
"""
def read_data(file_path,parameter):
    """
    Read data from a given file path.
    """
    try:
        data = pd.read_csv(file_path, sep=r"\s+", engine="python",names=["longitude", "latitude", parameter])
        return data
    except Exception as e:
        logger.error(f"Error reading file {file_path}: {e}")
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
  

def assign_vigilance_single(value, thresholds, labels, label_num=None, colors=None):
    for i in range(len(thresholds) - 1):
        if thresholds[i] <= value < thresholds[i + 1]:
            return {
                'level': label_num[i] if label_num else i,
                'label': labels[i],
                'color': colors[i] if colors else None
            }
    return {
        'level': label_num[-1] if label_num else len(thresholds) - 1,
        'label': labels[-1],
        'color': colors[-1] if colors else None
    }


def calculate_wind(u,v):
    """
    Calculate wind speed from u and v components.
    """
    return np.sqrt(u**2 + v**2)


def calculate_wind_direction(u, v):
    """
    Calculate wind direction from u and v components.
    """
    return np.arctan2(u, v) * 180 / np.pi
