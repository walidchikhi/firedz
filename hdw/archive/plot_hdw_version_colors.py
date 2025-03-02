#!/usr/bin/env python
# coding: utf-8


import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
from functools import reduce
from mpl_toolkits.basemap import Basemap
import subprocess

# read date
with open('date', 'r') as file:
    date = file.read().strip()

# decomposer date 
AA = date[0:4]
MM = date[4:6]
DD = date[6:8]
RES = date[8:10]


os.chdir("/home/chikhi/SAVE/PNT/work/proj/FireW/HDW/data_levels/20230811/")

# Define custom color map and levels
#levels = [26.7,70.3,175.0,256,360,450.0]   # seuils ERA5
levels = [35,100,210.0,270,355,500.0]   # manually adapted 

colors = ['white', 'green', 'yellow', 'orange', 'red', 'red']
cmap = mcolors.LinearSegmentedColormap.from_list("custom_cmap", colors, N=len(levels))

# Define directories relatively
shp_file = 'templates/HDW_shapefile'
out_ascii = f'output/{AA}{MM}{DD}'

out_maps = f'maps/{AA}{MM}{DD}'
fp_name = f'FULLPOS_{AA}{MM}{DD}{RES}_00'

os.makedirs(out_maps, exist_ok=True)

# Percentage levels and text labels for the legend
percentage_levels = ["10%", "25%", "50%", "75%", "85%", "95%"]
text_labels = ["très faible", "[faible", "[modéré", "[fort", "[très fort" , "extrême"]


# Change to the specific directory

# Loop through each time increment
for i in range(0,25, 3):
    # Load data
    t2m = pd.read_csv(f"{out_ascii}/clst_{i:02d}", delim_whitespace=True, names=["longitude", "latitude", "t2m"])
    rh2m = pd.read_csv(f"{out_ascii}/clsh_{i:02d}", delim_whitespace=True, names=["longitude", "latitude", "rh2m"])
    # Convert t2m from Kelvin to Celsius
    t2m['t2m'] -= 273.15
    # Convert rh2m percentage
    rh2m['rh2m'] *= 100
# read végétation 
    vegtype = pd.read_csv('templates/veg_finale.txt',
                          delim_whitespace=True,
                          skiprows=1, 
                          names=['longitude', 'latitude', 'veg_coef', 'value2', 'value3', 'value4'])

#    vegtype["vegcover"] = vegtype[["C08", "C10", "C13", "C15", "C17", "C18", "C19", "C20", "C22"]].sum(axis=1)
    veg_coef = vegtype["veg_coef"]
    veg_coef_table = pd.DataFrame({
        "longitude": vegtype["longitude"],
        "latitude": vegtype["latitude"],
        "vegetation": veg_coef
    })

# Calculate wind speed
    v = pd.read_csv(f"{out_ascii}/clsv_{i:02d}", delim_whitespace=True, names=["longitude", "latitude", "v"])
    u = pd.read_csv(f"{out_ascii}/clsu_{i:02d}", delim_whitespace=True, names=["longitude", "latitude", "u"])
    wind_speed = np.sqrt(u['u']**2 + v['v']**2)
    wind = pd.DataFrame({
        "longitude": u["longitude"],
        "latitude": u["latitude"],
        "wind": wind_speed
    })

    # Calculate saturation vapor pressure and actual vapor pressure
    es_data = 6.112 * np.exp((17.62 * t2m['t2m']) / (243.12 + t2m['t2m']))
    es = pd.DataFrame({"longitude": t2m["longitude"], "latitude": t2m["latitude"], "es": es_data})
    e_data = (rh2m['rh2m'] * es['es']) / 100
    e = pd.DataFrame({"longitude": t2m["longitude"], "latitude": t2m["latitude"], "e": e_data})

    # Merge all dataframes
    dfs = [wind, t2m, rh2m, e, es, veg_coef_table]
    table = reduce(lambda left, right: pd.merge(left, right, on=['longitude', 'latitude']), dfs)

    # Calculate VPD and HDW
    table['vpd'] = table['es'] - table['e']
    table['HDW'] = table['wind'] * table['vpd']
    table['HDW_Veg'] = table['HDW'] * table['vegetation']

    # Create mesh grid from longitude and latitude
    longitude = table['longitude'].unique()
    latitude = table['latitude'].unique()
    hdw = table['HDW_Veg']
    t=table[["longitude","latitude","HDW_Veg"]]
    df=pd.DataFrame(t)
    df.to_csv(f'archive/hdw_{AA}{MM}{DD}{RES}.csv')
    lon_grid, lat_grid = np.meshgrid(longitude, latitude)
    hdw_grid = np.array(hdw).reshape(lon_grid.shape)

    # Initialize Basemap
    m = Basemap(projection='cyl', llcrnrlon=min(longitude), llcrnrlat=min(latitude),
                urcrnrlon=max(longitude), urcrnrlat=max(latitude), resolution='l')
    
    # Plotting setup
    fig, ax = plt.subplots(figsize=(10, 8))
    x, y = m(lon_grid, lat_grid)
    m.readshapefile(shp_file,shp_file )
    cf = m.contourf(x, y, hdw_grid, levels=levels, colors = colors, extend='both')
    cbar = m.colorbar(cf, ax=ax,cmap=cmap,location='right', ticks=levels)
    cbar.ax.set_yticklabels(text_labels)  # Set text labels as the tick labels on the colorbar
    cbar.set_label('HDW Index Level')

    # Additional map features
  #  m.drawparallels(np.arange(-90., 91., 1.), labels=[0.5, 0, 0, 0], fontsize=10)
  #  m.drawmeridians(np.arange(-180., 181., 1.), labels=[0.5, 0, 0, 0], fontsize=10)
    plt.title(f' HDW Index Over Algeria  \n Date : {AA}-{MM}-{DD} / Heure: {i:02d}h',fontsize=13,
             fontstyle='italic')
  #  plt.savefig(f'HDW_20230811_{i:02d}.png')
    plt.savefig(f'{out_maps}/HDW_{AA}_{MM}_{DD}_{i:02d}.png')
#  ## plot 1 case 

