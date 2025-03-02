#!/usr/bin/env python
# coding: utf-8

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from functools import reduce
from mpl_toolkits.basemap import Basemap
from get_data import * 
from datetime import datetime

os.chdir("/home/chikhi/SAVE/repositories/NWP-Algerie/HDW")
# Read date

AA, MM, DD, RES, AA_next, MM_next, DD_next, AA_nn ,MM_nn,DD_nn = read_date()
config = load_config()

# Set the working directory

# Define custom color map and levels
levels = [35, 130, 230.0, 290, 455, 800.0]   # manually adapted
colors = ['white', '#32CD32', 'yellow', 'orange', 'red', 'red']
cmap = mcolors.LinearSegmentedColormap.from_list("custom_cmap", colors, N=len(levels))

# Define directories
shp_file = f'templates/HDW_shapefile'
out_ascii = f'output/{AA}{MM}{DD}'
out_maps = f'maps/{AA}{MM}{DD}'
fp_name = f'FULLPOS_{AA}{MM}{DD}{RES}_00'

os.makedirs(out_maps, exist_ok=True)

# Text labels for the legend
text_labels = ["Faible", "Legér", "Modéré", "Sévère", "Très Sévère" , ""]

# Loop through each time increment
for i in range(config['ech_ranges'][0], config['ech_ranges'][1] + 1, config['ech_ranges'][2]):
    if i >= 24 and i < 48:
        date = AA_next + "-" + MM_next + "-" + DD_next
        heure = i - 24 
    elif i < 24:
        date = AA + "-" + MM + "-" + DD
        heure = i
    elif i == 48:
        date = AA_nn + "-" + MM_nn + "-" + DD_nn
        heure = i - 48

# Load and process data files
    t2m = pd.read_csv(f"{out_ascii}/clst_{i:02d}", delim_whitespace=True, names=["longitude", "latitude", "t2m"])
    t2m['t2m'] -= 273.15  # Convert t2m from Kelvin to Celsius

    rh2m = pd.read_csv(f"{out_ascii}/clsh_{i:02d}", delim_whitespace=True, names=["longitude", "latitude", "rh2m"])
    rh2m['rh2m'] *= 100  # Convert rh2m percentage

    u = pd.read_csv(f"{out_ascii}/clsu_{i:02d}", delim_whitespace=True, names=["longitude", "latitude", "u"])
    v = pd.read_csv(f"{out_ascii}/clsv_{i:02d}", delim_whitespace=True, names=["longitude", "latitude", "v"])
    wind_speed = np.sqrt(u['u']**2 + v['v']**2)

    vegtype = pd.read_csv('templates/veg_finale.txt', delim_whitespace=True, skiprows=1, 
                          names=['longitude', 'latitude', 'veg_coef'])

    # Calculate saturation vapor pressure and actual vapor pressure
    es = 6.112 * np.exp((17.62 * t2m['t2m']) / (243.12 + t2m['t2m']))
    e = (rh2m['rh2m'] * es) / 100

    # Merge all dataframes
    dfs = [u[['longitude', 'latitude']], v[['longitude', 'latitude']], t2m, rh2m, vegtype]
    table = reduce(lambda left, right: pd.merge(left, right, on=['longitude', 'latitude']), dfs)
    table['wind'] = wind_speed
    table['es'] = es
    table['e'] = e
    table['vpd'] = table['es'] - table['e']
    table['HDW'] = table['wind'] * table['vpd']
    table['HDW_Veg'] = table['HDW'] * table['veg_coef']

    # Create mesh grid from longitude and latitude
    lon_grid, lat_grid = np.meshgrid(table['longitude'].unique(), table['latitude'].unique())
    hdw_grid = np.array(table['HDW_Veg']).reshape(lon_grid.shape)

    # Initialize Basemap
    m = Basemap(projection='cyl', llcrnrlon=min(table['longitude']), llcrnrlat=min(table['latitude']),
                urcrnrlon=max(table['longitude']), urcrnrlat=max(table['latitude']), resolution='l')

    # Plotting setup
    fig, ax = plt.subplots(figsize=(10, 8))
    x, y = m(lon_grid, lat_grid)
    m.readshapefile(shp_file,shp_file)
    cf = m.contourf(x, y, hdw_grid, levels=levels, colors=colors, extend='max')
    cbar = m.colorbar(cf, ax=ax, cmap=cmap, location='right', ticks=levels)
    cbar.ax.set_yticklabels(text_labels)  # Set text labels as tick labels on the colorbar
    cbar.set_label('HDW Index Level')
    plt.title(f'Indice HDW Pour La Journée du  {date} à {heure:02d}h', fontsize=13, fontstyle='italic')
    plt.savefig(f'{out_maps}/HDW_{AA}_{MM}_{DD}_{i:02d}.png',dpi=400)




run_next_program('3-create_gif.py')
