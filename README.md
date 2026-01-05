# 🌲 Firedz: NWP-Based Wildfire Risk Forecasting

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![NWP Compatible](https://img.shields.io/badge/NWP-AROME%20%7C%20ALADIN%20%7C%20WRF-orange)](#)

**Firedz** is a specialized Python package designed for atmospheric scientists and operational meteorologists to assess and forecast wildfire risks using High-Resolution Numerical Weather Prediction (NWP) data. 

Optimized for Mediterranean climates (specifically the Algeria/DZ region), it bridges the gap between raw meteorological outputs and actionable wildfire intelligence.

---

## 🚀 Key Features

- **Hybrid Indices:** Implements both the **HDW (Hot-Dry-Windy)** index for dynamic fire behavior and the **IFM (Indice Forêt Météo / FWI)** for cumulative fuel dryness.
- **NWP Native:** Built-in support for GRIB and NetCDF formats (via `xarray` and `cfgrib`), specifically tuned for AROME and ALADIN models.
- **VPD Core:** Accurate Vapor Pressure Deficit (VPD) calculations for fuel flammability assessment.
- **Cartographic Visualization:** Modern map generation using Cartopy with customizable color schemes and vigilance levels.
- **Utility Functions:** Data conversion tools (Kelvin to Celsius, humidity percentages), spatial merging, and grid preparation.

---

## 🧬 Scientific Background

`Firedz` focuses on two complementary meteorological perspectives:

1. **HDW (Hot-Dry-Windy) Index**: 
   $HDW = U_{max} \times (e_s - e_a)$
   *Focuses on the atmospheric capacity to drive explosive fire growth through wind speed and Vapor Pressure Deficit (VPD).*

2. **IFM (Indice Forêt Météo)**: 
   *Focuses on long-term fuel moisture content and fire propagation potential based on the Canadian Fire Weather Index System.*

---

## 📦 Installation

Since `firedz` is structured as a modern Python package, you can install it in development mode:

```bash
git clone [https://github.com/walidchikhi/firedz.git](https://github.com/walidchikhi/firedz.git)
cd firedz
git checkout python_package
pip install -e .
