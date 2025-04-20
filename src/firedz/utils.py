import pandas as pd
import numpy as np
from datetime import datetime, timedelta


class utils:
    """
    Class to handle fire risk calculations.
    """
    def read_data(self, file_path):
        """
        Read data from a given file path.
        """
        try:
            data = pd.read_csv(file_path, delim_whitespace=True)
            return data
        except Exception as e:
            print(f"Error reading file {file_path}: {e}")
            return None
    
    
    def merge_data(self, data_list):
        """
        Merge multiple dataframes on longitude and latitude.
        """
        merged_data = reduce(lambda left, right: pd.merge(left, right, on=['longitude', 'latitude']), data_list)
        return merged_data
        # Merge all dataframes
    
    def convert_data(self,df,variable):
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
    
    def get_lon_lat(self,df):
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



    def get_lon_lat_grid(self,df):
        """
        get the longitude and latitude grid from the data
        """
        try:
            lon = df['longitude'].values or df['lon'].values
            lat = df['latitude'].values or df['lat'].values
            lon_grid, lat_grid = np.meshgrid(lon, lat)
            return lon_grid, lat_grid
        except KeyError:
            raise KeyError("Longitude and latitude columns not found in the dataframe. please try rename the columns to 'lon' and 'lat' or 'longitude' and 'latitude' respectively.just provide you lon/lat cols names as arguments")

    def meshgrid(self, df , variable ,  meshgrid):
        """
        Create a meshgrid from longitude and latitude.
        """
        lon_grid, lat_grid = np.meshgrid(lon, lat)
        var_array = np.array(df[variable]).reshape(meshgrid.shape)

        return var_array


    def load_config(file):
        try:
            with open(file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print("Configuration file not found. Make sure '.config.json' exists.")
            exit(1)

    
    def read_date():
        """
        gets the current date and the next 2 days 

        Returns:
            _type_: _description_
        """
        # Always read the current date
        today = datetime.now()
        next_day = today + timedelta(days=1)
        nnday= next_day + timedelta(days=1)
        AA = today.strftime('%Y')   # Year as 'AAAA'
        MM = today.strftime('%m')   # Month as 'MM'
        DD = today.strftime('%d')   # Day as 'DD'
        RES = '00'
        AA_next = next_day.strftime('%Y')   # Year as 'AAAA'
        MM_next = next_day.strftime('%m')   # Month as 'MM'
        DD_next = next_day.strftime('%d')   # Day as 'DD'
        
        AA_nn = nnday.strftime('%Y')   # Year as 'AAAA'
        MM_nn = nnday.strftime('%m')   # Month as 'MM'
        DD_nn = nnday.strftime('%d')   # Day as 'DD'
        return AA, MM, DD, RES, AA_next, MM_next, DD_next, AA_nn ,MM_nn,DD_nn
