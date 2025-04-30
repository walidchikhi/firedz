#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Calcul du HDW
------------------------------------------------------------------
******************************************************************
"""
# some extra informations

__all__ = []
__authors__ = ['Walid CHIKHI']



#!/usr/bin/env python
# coding: utf-8
"""
HDW Calculation
"""


import os
import numpy as np
import pandas as pd    
    
def calculate_hdw(t2m,rh2m,u,v):
    """
    Calculate HDW index based on temperature, humidity, wind speed
    t2m: 2m temperature in Celsius
    rh2m: 2m relative humidity in percentage
    wind: wind speed in m/s
    
    Returns HDW index
    """
        
    
    # Calculate saturation vapor pressure and actual vapor pressure
    es = 6.112 * np.exp((17.62 * t2m) / (243.12 + t2m))
    e = ( rh2m * es) / 100
    # Calculate wind speed
    wind_speed = np.sqrt(u**2 + v**2)
        
    vpd = es - e
        
    # Calculate HDW
    HDW = wind_speed * vpd
        
    return HDW

def convert_hdw(hdw,):
    """
    Convert HDW index based on vegetation coefficient
    hdw: HDW index
    veg_coef: vegetation coefficient
    
    Returns converted HDW index
    """
    
    # Convert HDW based on vegetation coefficient
    HDW_Veg = hdw * veg_coef
        
    return HDW_Veg