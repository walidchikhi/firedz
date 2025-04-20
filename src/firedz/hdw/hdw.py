#!/usr/bin/env python
# coding: utf-8
"""
HDW Calculation
"""


import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from functools import reduce
from mpl_toolkits.basemap import Basemap


class hdwClasses(object):
    """
    Class to calculate HDW (High Danger Weather) index.
    """
    def __init__(self):
        """
        Initialize the HDW class.
        """
        pass
    def __repr__(self):
        """
        Return a string representation of the HDW class.
        """
        return "HDW Class"
    
    
    
    def calculate_hdw(table):
        """
        Calculate HDW index based on temperature, humidity, wind speed, and vegetation type.
        table must have cols ['t2m', 'rh2m', 'u', 'v', 'veg_coef'].
        """
        
        # Calculate saturation vapor pressure and actual vapor pressure
        es = 6.112 * np.exp((17.62 * df['t2m']) / (243.12 + df['t2m']))
        e = (df['rh2m'] * es) / 100
        # Calculate wind speed
        wind_speed = np.sqrt(df['u']**2 + df['v']**2)
        
        
        table['wind'] = wind_speed
        table['es'] = es
        table['e'] = e
        table['vpd'] = table['es'] - table['e']
        table['HDW'] = table['wind'] * table['vpd']
        table['HDW_Veg'] = table['HDW'] * table['veg_coef']
        
        return table