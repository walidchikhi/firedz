import numpy as np
import glob

# Trouver tous les fichiers de précipitations
files = sorted(glob.glob("precip_2023/precip_*"))

# Dictionnaire pour stocker les données
data_dict = {}

for file in files:
    with open(file, "r") as f:
        for line in f:
            lon, lat, precip = map(float, line.split())
            key = (lon, lat)
            if key not in data_dict:
                data_dict[key] = []
            data_dict[key].append(precip)

# Calcul de la moyenne annuelle
with open("precipitation_moyenne_annuelle_2023.txt", "w") as output:
    for key, values in data_dict.items():
        lon, lat = key
        mean_precip = sum(values) 
        output.write(f"{lon} {lat} {mean_precip:.4f}\n")

print("✅ Moyenne annuelle des précipitations calculée avec succès !")

