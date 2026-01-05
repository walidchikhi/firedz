#!/bin/python3
# -*- coding: utf-8 -*-

"""
Plot a numpy 2D Fire index using Matplotlib & Cartopy
"""

import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from datetime import datetime
import matplotlib.colors as mcolors
import os
import logging

logger = logging.getLogger(__name__)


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
    Plots the fire index on a map using Cartopy.

    Parameters:
    - table: DataFrame with 'longitude' and 'latitude'.
    - lon_grid, lat_grid: 2D arrays for coordinates.
    - index_grid: 2D array of index values.
    - year, month, day, hour: datetime components; defaults to now if not given.
    - levels: list of contour levels.
    - colors: list of colors for each level.
    - text_labels: list of labels for the colorbar.
    - save_path: output folder path to save the figure.
    - shp_file: shapefile path (optional, for custom boundaries).
    - title: title of the plot.
    - save: bool, whether to save or show the plot.
    """

    # Use current datetime if values are not provided
    now = datetime.now()
    year = year if year is not None else now.year
    month = month if month is not None else now.month
    day = day if day is not None else now.day
    hour = hour if hour is not None else now.hour

    fig, ax = plt.subplots(figsize=(10, 8), subplot_kw={'projection': ccrs.PlateCarree()})
    cmap = mcolors.LinearSegmentedColormap.from_list("custom_cmap", colors, N=len(levels))

    # Set map extent
    ax.set_extent([min(table[lon_name]), max(table[lon_name]),
                   min(table[lat_name]), max(table[lat_name])],
                  crs=ccrs.PlateCarree())

    # Add map features
    ax.add_feature(cfeature.COASTLINE, linewidth=0.5)
    ax.add_feature(cfeature.BORDERS, linewidth=0.5, linestyle=':')
    
    # Add shapefile if provided
    if shp_file:
        try:
            import cartopy.io.shapereader as shpreader
            reader = shpreader.Reader(shp_file)
            ax.add_geometries(reader.geometries(), ccrs.PlateCarree(),
                            facecolor='none', edgecolor='black', linewidth=0.5)
        except Exception as e:
            logger.warning(f"Could not load shapefile {shp_file}: {e}")

    # Plot contours
    cf = ax.contourf(lon_grid, lat_grid, index_grid, 
                     levels=levels, colors=colors, extend='max',
                     transform=ccrs.PlateCarree())

    # Add colorbar
    cbar = plt.colorbar(cf, ax=ax, orientation='vertical', pad=0.05, shrink=0.8)
    if text_labels:
        cbar.ax.set_yticklabels(text_labels)
    cbar.set_label('Fire Index Level')

    # Add gridlines
    gl = ax.gridlines(draw_labels=True, linewidth=0.5, alpha=0.5, linestyle='--')
    gl.top_labels = False
    gl.right_labels = False

    # Set title
    if title:
        plt.title(title, fontsize=13, fontstyle='italic')
    else:
        plt.title(f'Fire Index for {year}-{month:02d}-{day:02d} at {hour:02d}h', 
                 fontsize=13, fontstyle='italic')

    if save:
        if save_path is None:
            save_path = os.getcwd()
        else:
            os.makedirs(save_path, exist_ok=True)
        
        filename = f'{save_path}/{index_name}_{year}{str(month).zfill(2)}{str(day).zfill(2)}_{str(hour).zfill(2)}.png'
        plt.savefig(filename, dpi=400, bbox_inches='tight')
        logger.info(f"Saved plot to {filename}")
        plt.close()
    else:
        plt.show()

    return fig, ax

