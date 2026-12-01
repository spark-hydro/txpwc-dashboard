# Model Construction and Setup
## Study Area

The study area is the **Pecos River Basin**, which was selected to evaluate the hydrological impacts of purified produced water application under the Texas Produced Water Consortium (TxPWC) project. The overall objective is to identify the major hydrological and ecological processes during and after the release of purified produced water, including impacts on streamflow, ecosystems, and aquifer systems. 

The current Pecos River model domain includes:

- **Watershed area:** approximately 114,061 km²  
- **Subbasins:** 309 (4,783 landscape units and 29,644 HRUs)  
- **Stream channels:** about 2,400  
- **Elevation:** 333 to 3,961 m, mean 1,263 m  
- **Land use:** 19 SWAT land use classes, mostly rangeland and shrub (about 91 %), with cropland about 9 %  
- **Soils:** about 1,375 gSSURGO map units

<p align="center"><a href="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/model_domain.png" target="_blank" rel="noopener"><img src="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/model_domain.png" width="600" style="cursor:zoom-in;"></a></p>

*Figure 1. Pecos River Basin study area and model domain: the 309 subbasins, the main river network and the five reservoirs, over terrain elevation. Tap / click to zoom.*

## SWAT+gwflow Model Construction

This project uses **SWAT+gwflow** as the primary integrated hydrologic modeling framework. SWAT+ provides a semi-distributed watershed-scale ecosystem model that simulates land-phase hydrologic processes, in-stream routing, nutrient transport, crop growth, and water management processes across long time periods using a daily time step. 

The SWAT+gwflow framework was selected because it supports:

- Integrated watershed hydrology  
- Explicit groundwater–surface water interaction  
- Solute transport and concentration tracking  
- Water availability and management scenario analysis  
- In-stream and land-application assessments 

In this project, the framework is used to simulate:

- Key hydrological and ecological processes  
- Fate and transport of released purified produced water  
- Spatial and temporal variability in watershed response  
- Potential impacts under alternative release strategies  

<p align="center"><a href="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/swat+gwflow_framework.png" target="_blank" rel="noopener"><img src="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/swat+gwflow_framework.png" width="1000" style="cursor:zoom-in;"></a></p>

*Figure 2. SWAT+gwflow conceptual framework used in the Pecos River Basin. Tap / click to zoom.*

## Model Inputs and Configuration

The Pecos River Basin model was built from the public datasets below.

| Data | Source | Link |
|---|---|---|
| Elevation (DEM) | USGS 3DEP, 1/3 arc-second (~10 m), resampled to 30 m | [usgs.gov/3d-elevation-program](https://www.usgs.gov/3d-elevation-program) |
| Land use | Cropland Data Layer (CDL) 2018, USDA NASS, 30 m | [nass.usda.gov/Research_and_Science/Cropland/Release](https://www.nass.usda.gov/Research_and_Science/Cropland/Release/index.php) |
| Soil | gSSURGO FY2026, USDA NRCS | [nrcs.usda.gov/…/gssurgo](https://www.nrcs.usda.gov/resources/data-and-reports/gridded-soil-survey-geographic-gssurgo-database) |
| Rain and temperature | NOAA NCEI, 129 stations | [ncei.noaa.gov/cdo-web](https://www.ncei.noaa.gov/cdo-web/) |
| Gap filling (weather) | gridMET | [climatologylab.org/gridmet](https://www.climatologylab.org/gridmet.html) |

The development workflow includes:

- Watershed delineation and preprocessing  
- Model setup using **QSWAT+**  
- Configuration and editing in the **SWAT+ Editor**  
- Model execution using **SWAT+ executable tools**  
- Preparation for server-based evaluation and dashboard integration

<p align="center"><a href="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/model_setup.png" target="_blank" rel="noopener"><img src="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/model_setup.png" width="1000" style="cursor:zoom-in;"></a></p>

*Figure 3. Land use, soil hydrologic group and slope classes used to build the 29,644 HRUs. Tap / click to zoom.*

**From landscape units to HRUs.** QSWAT+ first splits every landscape unit into all the combinations of land use, soil and slope: **275,886 combinations** in this basin. It then removes the small ones, using thresholds of **5 % (land use), 15 % (soil) and 8 % (slope)** of the subbasin, and gives their area, in proportion, to the combinations that remain. The model keeps **29,644 HRUs**, about 11 % of the combinations. The polygons of the kept HRUs cover 63 % of the basin; the other 37 % is area that was merged into them.

<p align="center"><a href="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/model_hrus.png" target="_blank" rel="noopener"><img src="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/model_hrus.png" width="1000" style="cursor:zoom-in;"></a></p>

*Figure 4. The 29,644 HRUs of the production model (left) and the HRUs of one subbasin coloured by land use (right). Tap / click to zoom.*

## Solute Transport and Produced Water Representation

A key advantage of the selected framework is that it follows **salt and other dissolved constituents** through the whole water cycle in the same simulation. The model tracks eight ions (SO₄, Ca, Mg, Na, K, Cl, CO₃ and HCO₃) in the soil, the aquifer, the river network and the reservoirs, so what is released into the river can be followed as it mixes, travels downstream and exchanges water with the aquifer.

This is important for the TxPWC project because treated produced water assessment requires analysis of:

- Mixing and transport after release  
- Groundwater–surface water exchange  
- In-stream transport processes  
- Land application and irrigation scenarios  
- Salinity and constituent response under different management conditions

<p align="center"><a href="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/solute_diagram.png" target="_blank" rel="noopener"><img src="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/solute_diagram.png" width="1000" style="cursor:zoom-in;"></a></p>

*Figure 5. Water and salt pathways in the Pecos SWAT+gwflow model. Red arrows: salt added to the system. Black arrows: water and salt moving between the land surface, the aquifer and the rivers. Tap / click to zoom.*

**Where salt enters the model.** The production model has five ways of putting salt into the system:

1. **Groundwater (initial).** Every groundwater cell starts with a fixed concentration set by latitude zone: chloride 300, 750 and 1,500 g/m³ from north to south.
2. **Soil, aquifer and channels (initial).** Soil water (chloride 600 g/m³) and the lumped aquifer (900 g/m³) start with one value for the whole basin. The river channels start in four zones, from 240 to 1,545 g/m³.
3. **Point sources (daily, 2000–2025).** Two constant daily loads are added to the river. The first is the natural brine at Malaga Bend (assumed at about 367 t of salt per day, in channel 88). The second is a **test release of produced water** (about 96 t per day, in channel 82): its site, flow and quality are placeholders used to exercise the model, not a decided release. The scenarios will place the produced water at different locations and test different qualities.
4. **Irrigation water.** Water applied to fields carries a fixed concentration (chloride 600 g/m³), so irrigation adds salt to the soil.
5. **Reservoirs.** They have no salt source of their own: they pass upstream salt through and concentrate it by evaporation.

<p align="center"><a href="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/solute_salt_inputs_map.png" target="_blank" rel="noopener"><img src="https://raw.githubusercontent.com/spark-hydro/txpwc-dashboard/main/resources/content/images/solute_salt_inputs_map.png" width="650" style="cursor:zoom-in;"></a></p>

*Figure 6. Where and how salt enters the model. The map shows the three starting-salt zones of the groundwater, the five reservoirs, the natural brine at Malaga Bend and the placeholder produced-water release. Model inputs only; no simulation results are shown. Tap / click to zoom.*

The concentrations and loads of these sources are working assumptions used to build the model, and they will be replaced as measured data and the release scenarios become available.

## Parameterization and Calibration Uncertainty

The broader modeling workflow includes calibration, uncertainty analysis, and scenario evaluation using **pyEMU**, **FloPy**, and PEST++-based utilities. The presentation also references supporting workflows such as **swatp_pst_wf**, as well as scenario-based and optimization tools for uncertainty-aware decision support. 

The uncertainty and scenario-analysis framework is intended to support evaluation of:

- Surface discharge  
- Groundwater levels  
- Water quality responses  
- Scenario-based comparisons  
- Optimization of release strategies 

Relevant PEST++ tools mentioned in the presentation include:

- **PESTPP-MOU** for constrained multi-objective optimization  
- **PESTPP-SEN** for sensitivity analysis  
- **PESTPP-IES** for optimization under uncertainty  
- **PESTPP-SWP** for scenario analysis using predefined parameter or input sets 


## Current Development Status

The current dashboard-connected model information page is intended to summarize:

- Study area and model domain  
- SWAT+gwflow framework   
- Input datasets and configuration  
- Solute transport and water quality relevance  
- Calibration, uncertainty, and scenario-analysis approach  

Additional basin-specific and model-specific figures, parameter tables, and workflow diagrams can be added as the dashboard content continues to expand.

## Planned Manuscripts and Submission Timeline

- Assessing Hydrological Impacts of Purified Produced Water Reuse in the Pecos River Basin Using SWAT+ gwflow (target: August)
- Assessing Salinity Sources and Baseflow Constraints in the Pecos River Basin Using SWAT+ gwflow (target: December)
- Integrating Random Forest with SWAT+ gwflow for Predicting and Mapping River Salinity in the Pecos River Basin (target: December)