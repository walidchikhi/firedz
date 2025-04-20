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


class fireplot:
    """
    
    class to plot firerisk 
    
    """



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

def plot_hdw(self, table, lon_grid, lat_grid, shp_file, out_maps, date, heure):
        """
        Plot HDW index on a map.
        """
        # Create mesh grid from longitude and latitude
        hdw_grid = np.array(table['HDW_Veg']).reshape(lon_grid.shape)

        # Initialize Basemap
        m = Basemap(projection='cyl', llcrnrlon=min(table['longitude']), llcrnrlat=min(table['latitude']),
                    urcrnrlon=max(table['longitude']), urcrnrlat=max(table['latitude']), resolution='l')

        # Plotting setup
        fig, ax = plt.subplots(figsize=(10, 8))
        x, y = m(lon_grid, lat_grid)
        m.readshapefile(shp_file, shp_file)
        
        levels = [0, 1, 2, 3, 4]
        colors = ['#00FF00', '#FFFF00', '#FFA500', '#FF0000', '#800080']
        cmap = mcolors.ListedColormap(colors)
        
        cf = m.contourf(x, y, hdw_grid, levels=levels, colors=colors, extend='max')
        
        cbar = m.colorbar(cf, ax=ax, cmap=cmap, location='right', ticks=levels)
        cbar.ax.set_yticklabels(['0', '1', '2', '3', '4'])
        cbar.set_label('HDW Index Level')
        plt.title(f'Indice HDW Pour La Journée du  {date} à {heure:02d}h', fontsize=13, fontstyle='italic')
        plt.savefig(f'{out_maps}/HDW_{date}_{heure:02d}.png', dpi=400)
        plt.close(fig)  