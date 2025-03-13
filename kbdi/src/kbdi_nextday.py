import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
from matplotlib.colors import LinearSegmentedColormap
import matplotlib.colors as mcolors
import os
AA = os.environ.get('AA')
AAnext = os.environ.get('AAnext')
DD = os.environ.get('DD')
DDnext = os.environ.get('DDnext')
MM = os.environ.get('MM')
MMnext = os.environ.get('MMnext')
PWD = os.environ.get('PWD')
# Read temperature and precipitation ASCII files
#precip_data = pd.read_csv(f"/onm/dem/home/nkerroumi/KBDI/acpluie_20250229", delim_whitespace=True, names=["longitude", "latitude", "precipitation"])
precip_data = pd.read_csv(f"{PWD}/../input/{AA}{MM}{DD}/acpluie_{AA}{MM}{DD}", delim_whitespace=True, names=["longitude", "latitude", "precipitation"])
maxtemp = pd.read_csv(f"{PWD}/../input/{AA}{MM}{DD}/tmax_{AAnext}{MMnext}{DDnext}", delim_whitespace=True, names=["longitude", "latitude", "ztempmax"])
rainclim = pd.read_csv(f"{PWD}/../input/precipitation_moyenne_annuelle_2024", delim_whitespace=True, names=["longitude", "latitude", "zrain"])
vegtype = pd.read_csv(f"{PWD}/../input/cover_vegtype_ecosg", delim_whitespace=True, names=["longitude", "latitude", "C08","C10","C13","C15","C17","C18","C19","C20","C22"])
vegtype["vegcover"] = vegtype["C08"].values + vegtype["C10"].values + vegtype["C13"].values + vegtype["C15"].values + vegtype["C17"].values + vegtype["C18"].values + vegtype["C19"].values + vegtype["C20"].values + vegtype["C22"].values
#Function vegetation coefficient 0-1 
def calculate_veg_coef(vegcover):
    return np.where(vegcover > 0.65, 1, 0)


# Function to calculate veg
veg_coef = calculate_veg_coef(vegtype["vegcover"].values)
veg_coef_table = pd.DataFrame({"veg_coef": veg_coef})
veg_coef_table.to_csv(f"veg_coef.csv", index=False)
# Function to calculate net precipitation
def calculate_net_precipitation(precipitation_values):
    return np.where(precipitation_values > 0, precipitation_values, 0)

# Calculate net precipitation
net_precipitation = calculate_net_precipitation(precip_data["precipitation"].values)

# Define parameters for Algeria domain and vegetation type
#zrainclim = 762  # Site's average annual rainfall in mm
#zrainclim = 844.8
zrainclim = rainclim["zrain"].values
zmaxtemp = maxtemp["ztempmax"].values  # Yesterday's maximum screen temperature in Kelvin

# Create empty array to store KBDI values
KBDI_temp = np.zeros(len(maxtemp))
Ep = np.zeros(len(maxtemp))
kb_drought_factor = np.zeros(len(maxtemp))
KBDI = np.zeros(len(maxtemp))
KBDI_VEG = np.zeros(len(maxtemp))
initial_KBDI = np.zeros(len(maxtemp))
# read yesterday's KBDI values
#INIT_KBDI = pd.read_csv(f"KBDI_20250229.csv")
INIT_KBDI = pd.read_csv(f"{PWD}/../output/{AA}{MM}{DD}/KBDI_{AA}{MM}{DD}.csv")
initial_KBDI = INIT_KBDI["KBDI"]
#initial_KBDI = 0
# Loop through each location and calculate KBDI index
for i in range(len(maxtemp)):
    # Calculate KBDI_temp for each location based on the net rainfall and initial KBDI
    KBDI_temp[i] = max(initial_KBDI[i] - net_precipitation[i], 0)
    #KBDI_temp[i] = 0
    # Calculate potential evapotranspiration (Ep) for each location
    Ep[i] = (0.968 * np.exp(0.0875 * (zmaxtemp[i] - 273.15) + 1.5552) - 8.3) / (1 + 10.88 * np.exp(-0.001736 * zrainclim[i]))
    # Calculate kb_drought_factor for each location
    kb_drought_factor[i] =max(((200-KBDI_temp[i]) * (1.71 * np.exp(0.0875 * (zmaxtemp[i] - 273.15) + 1.5552) -14.59) / (1 + 10.88 * np.exp(-0.001736 * zrainclim[i]))) / 1000 ,0)
    #kb_drought_factor[i] =  max(((203.2 - KBDI_temp[i]) / 1000) * Ep[i], 0)
    # Calculate KBDI index for each location
    KBDI[i] = min(max(KBDI_temp[i] + kb_drought_factor[i], 0), 203.2)
    KBDI_VEG[i] = KBDI[i] * veg_coef[i]
# Output KBDI values
print(KBDI)
print(kb_drought_factor)
# Create a DataFrame with longitude, latitude, and KBDI values
KBDI_table = pd.DataFrame({
    "longitude": maxtemp["longitude"],
    "latitude": maxtemp["latitude"],
    "KBDI": KBDI_VEG
})

# Save the DataFrame to a CSV file
KBDI_table.to_csv(f"{PWD}/../output/{AA}{MM}{DD}/KBDI_{AAnext}{MMnext}{DDnext}.csv", index=False)

# Assuming kb_drought_factor is available after your loop and combined with the location data
# You might need to adjust this part to fit your data structure
KB_DF = pd.DataFrame({
    "longitude": maxtemp["longitude"],
    "latitude": maxtemp["latitude"],
    "kb_drought_factor": kb_drought_factor  # Ensure this is correctly aligned with your locations
})

KB_DF.to_csv(f"{PWD}/../output/{AA}{MM}{DD}/KBDF_{AAnext}{MMnext}{DDnext}.csv", index=False)
# Read the KB_DF.csv file
KB_DI = pd.read_csv(f"{PWD}/../output/{AA}{MM}{DD}/KBDI_{AAnext}{MMnext}{DDnext}.csv")
#KBDI_VEG=KB_DI["KBDI"]*veg_coef["veg_coef"]
print(KBDI_VEG)
# Get the minimum and maximum values of the 'kb_drought_factor' column
min_value_kbdi = KB_DI["KBDI"].min()
max_value_kbdi = KB_DI["KBDI"].max()


# Create mesh grid from longitude and latitude
lon_grid, lat_grid = np.meshgrid(KB_DI["longitude"].unique(), KB_DI["latitude"].unique())
#kbdi_grid = np.array(KB_DI['KBDI_VEG']).reshape(lon_grid.shape)
KBDI_VEG = KBDI_VEG.reshape((400, 400))
# Définition de la carte Basemap
m = Basemap(projection='merc', 
            llcrnrlon=min(KB_DI["longitude"]), llcrnrlat=min(KB_DI["latitude"]),
            urcrnrlon=max(KB_DI["longitude"]), urcrnrlat=max(KB_DI["latitude"]),
            resolution='c')

# Définition des couleurs pour l'indice KBDI
#colors = ["#FFFFFF", "#3367bb", "#3367bb", "#4494c7","#39bec3","#2fcfc5",
#          "#31e7b7","#52eaaf","#8eefa0","#8eefa0","#c6f875","#ddf375",
#          "#e3d653","#e7b636","#e58322","#b8491b","#c75521","#942f13",
#          "#ad1f11","#d70c10","#c82224","#c41816","#b01719","#1a0000"]
#levels = [60, 100, 150, 180, 202]   # manually adapted
levels = [60, 100, 150, 170, 202]
colors = ['white', '#32CD32', 'yellow', 'orange', 'red']
cmap = mcolors.LinearSegmentedColormap.from_list("custom_cmap", colors, N=len(levels))
#cmap_custom = LinearSegmentedColormap.from_list('custom_cmap', colors, N=256)

# Text labels for the legend
text_labels = ["Faible", "Modéré", "Sévère", "Très Sévère", ""]
# Chargement du shapefile
shp_file = '../template/KBDI_shapefile'
print("Min/Max Longitude:", np.min(lon_grid), np.max(lon_grid))
print("Min/Max Latitude:", np.min(lat_grid), np.max(lat_grid))
print(lon_grid.shape, lat_grid.shape, KBDI_VEG.shape)
# Création de la figure
#plt.figure(figsize=(10, 8))
fig, ax = plt.subplots(figsize=(10, 8))
# Transformation des coordonnées
x, y = m(lon_grid, lat_grid)

# Ajout des frontières et du shapefile
#m.drawcoastlines()
#m.drawcountries()
m.readshapefile(shp_file,shp_file)

# Création du champ de contours
cf = m.contourf(x, y, KBDI_VEG, levels=levels, colors=colors, extend='max')
cbar = m.colorbar(cf, ax=ax, cmap=cmap, location='right', ticks=levels)
cbar.ax.set_yticklabels(text_labels)
cbar.set_label('KBD Index ')
# Ajout de la barre de couleur
#cbar = plt.colorbar(cf, label='KB Drought Index')
#cbar.set_ticks(np.arange(0, 201, 10))

# Ajout des titres et labels
plt.xlabel('Longitude')
plt.ylabel('Latitude')
plt.title(f'KB Drought Index - {DDnext}/{MMnext}/{AAnext}', fontsize=13, fontstyle='italic')
plt.grid(True)

# Formatage des dates pour l’enregistrement
MM, DD = str(MM).zfill(2), str(DD).zfill(2)

# Sauvegarde du graphique
plt.savefig(f'{PWD}/../output/{AA}{MM}{DD}/KB_Drought_Index_{AAnext}{MMnext}{DDnext}.png', dpi=400)
plt.show()


