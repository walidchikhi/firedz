#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
FireDz 
------------------------------------------------------------------

``fireDz`` is a package of classes, designed to handle calculate fire risk using multiple index,
developed by Météo-Algérie.

********************************************************************************
"""
import os
import subprocess
import os
import numpy 
import pandas 
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from functools import reduce
from mpl_toolkits.basemap import Basemap

# some extra informations

__all__ = []
__version__ = "1.0.0"
__license__ = 'CeCILL-C'
__authors__ = ['Walid CHIKHI', 'Helali ','Kerroumi']



class fireError(Exception):
    """Errors class for the package."""
    pass

from . import fetchdata
from . import fireplot
from . import hdw 
from . import kbdi
from . import fwi
from . import config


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
    
    

    def firerisk(self, df, variable):
        """
        Calculate fire risk based on the given variable.
        """
        if variable == 'HDW':
            return hdw.hdw(df)
        elif variable == 'KBDI':
            return kbdi.kbdi(df)
        elif variable == 'FWI':
            return fwi.fwi(df)
        else:
            raise ValueError("Unknown fire risk variable")