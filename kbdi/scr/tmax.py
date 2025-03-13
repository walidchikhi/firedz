import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
from matplotlib.colors import LinearSegmentedColormap
import os
import glob
AA = os.environ.get('AA')
AAprec = os.environ.get('AAprec')
AAnext = os.environ.get('AAnext')
DD = os.environ.get('DD')
DDprec = os.environ.get('DDprec')
DDnext = os.environ.get('DDnext')
MM = os.environ.get('MM')
MMprec = os.environ.get('MMprec')
MMnext = os.environ.get('MMnext')
PWD = os.environ.get('PWD')

# Trouver tous les fichiers de température
files = sorted(glob.glob(f"{PWD}/../data/{AA}{MM}{DD}/tmax_{AA}{MM}{DD}_*"))

# Charger les données et stocker les températures par point géographique
data_dict = {}

for file in files:
    with open(file, "r") as f:
        for line in f:
            lon, lat, temp = map(float, line.split())
            key = (lon, lat)
            if key not in data_dict:
                data_dict[key] = []
            data_dict[key].append(temp)

# Calculer la température maximale pour chaque point
with open(f"{PWD}/../input/{AA}{MM}{DD}/tmax_{AA}{MM}{DD}", "w") as output:
    for key, temps in data_dict.items():
        lon, lat = key
        max_temp = max(temps)
        output.write(f"{lon} {lat} {max_temp:.4f}\n")


files_next = sorted(glob.glob(f"{PWD}/../data/{AA}{MM}{DD}/tmax_{AAnext}{MMnext}{DDnext}_*"))

# Charger les données et stocker les températures par point géographique
data_dict = {}

for file in files_next:
    with open(file, "r") as f:
        for line in f:
            lon, lat, temp = map(float, line.split())
            key = (lon, lat)
            if key not in data_dict:
                data_dict[key] = []
            data_dict[key].append(temp)

# Calculer la température maximale pour chaque point
with open(f"{PWD}/../input/{AA}{MM}{DD}/tmax_{AAnext}{MMnext}{DDnext}", "w") as output:
    for key, temps in data_dict.items():
        lon, lat = key
        max_temp = max(temps)
        output.write(f"{lon} {lat} {max_temp:.4f}\n")
