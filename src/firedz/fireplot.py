#!/bin/python3
# -*- coding: utf-8 -*-

"""
Plot a numpy 2D Fire index using Matplotlib & Basemap
"""

import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
from datetime import datetime
import matplotlib.colors as mcolors
import os 
def plot_map(table,lon_grid, lat_grid, index_grid,
             lon_name='longitude',
             lat_name='latitude',
             year=None, month=None, day=None, hour=None,index_name=None,
             levels=None,
             colors=None,
             text_labels=None,
             save_path=None,
             shp_file=None,
             title=None,
             save=True):
    """
    Plots the HDW index on a map using Basemap.

    Parameters:
    - table: DataFrame with 'longitude' and 'latitude'.
    - lon_grid, lat_grid: 2D arrays for coordinates.
    - index_grid: 2D array of index values.
    - year, month, day, hour: datetime components; defaults to now if not given.
    - levels: list of contour levels.
    - colors: list of colors for each level.
    - text_labels: list of labels for the colorbar.
    - out_maps: output folder path to save the figure.
    - shp_file: shapefile path (without .shp extension).
    - title: title of the plot.
    - save: bool, whether to save or show the plot.
    """

    # Use current datetime if values are not provided
    now = datetime.now()
    year = year if year is not None else now.year
    month = month if month is not None else now.month
    day = day if day is not None else now.day
    hour = hour if hour is not None else now.hour

    fig, ax = plt.subplots(figsize=(10, 8))
    cmap = mcolors.LinearSegmentedColormap.from_list("custom_cmap", colors, N=len(levels))

    m = Basemap(projection='cyl',
                llcrnrlon=min(table[lon_name]),
                llcrnrlat=min(table[lat_name]),
                urcrnrlon=max(table[lon_name]),
                urcrnrlat=max(table[lat_name]),
                resolution='l')

    x, y = m(lon_grid, lat_grid)

    if shp_file:
        m.readshapefile(shp_file, shp_file)

    cf = m.contourf(x, y, index_grid, levels=levels, colors=colors, extend='max')

    cbar = m.colorbar(cf, ax=ax,cmap = cmap ,  location='right', ticks=levels)
    if text_labels:
        cbar.ax.set_yticklabels(text_labels)
    cbar.set_label('Fire Index Level')

    if title:
        plt.title(title, fontsize=13, fontstyle='italic')
    else:
        plt.title(f'Fire Index for {year}-{month:02d}-{day:02d} at {hour:02d}h', fontsize=13, fontstyle='italic')

    if save:
        if save_path is None:
            save_path = os.getcwd()
        else:
            os.makedirs(save_path, exist_ok=True)
        
        filename = f'{save_path}/{index_name}_{year}{month.zfill(2)}{day.zfill(2)}_{str(hour).zfill(2)}.png'
        plt.savefig(filename, dpi=400)
        plt.close()
    else:
        plt.show()

    return fig, ax
