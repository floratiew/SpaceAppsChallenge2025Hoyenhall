# 🌍 Urban Planning APIs and Data Sources Guide

This document provides comprehensive information about APIs and data sources you can use to collect data for predicting urban infrastructure strain in rapidly growing cities.

## 🛰️ NASA Earth Observation APIs

### 1. NASA Earthdata API
- **Purpose**: Satellite imagery, land use change, urban heat islands, vegetation indices
- **Access**: Free with NASA Earthdata account
- **Key Datasets**:
  - MODIS (vegetation, land cover, temperature)
  - Landsat (urban extent, land use change)
  - VIIRS (nighttime lights - urban activity indicator)
  - GRACE (groundwater depletion)
- **Python Library**: `earthaccess`
- **Registration**: https://urs.earthdata.nasa.gov/
- **Documentation**: https://earthdata.nasa.gov/

### 2. NASA Giovanni API
- **Purpose**: Time series analysis of Earth data
- **Access**: Free, no registration required
- **Use Case**: Track environmental changes over time
- **URL**: https://giovanni.gsfc.nasa.gov/giovanni/

## 🏛️ International Development APIs

### 3. World Bank Open Data API
- **Purpose**: Urban development indicators, economic data, infrastructure metrics
- **Access**: Free, no authentication required
- **Key Indicators**:
  - `SP.POP.TOTL` - Total population
  - `SP.URB.TOTL` - Urban population
  - `SP.URB.GROW` - Urban population growth rate
  - `NY.GDP.MKTP.CD` - GDP (current US$)
  - `EG.USE.ELEC.KH.PC` - Electric power consumption per capita
  - `SH.H2O.BASW.ZS` - Access to basic drinking water services
  - `EN.ATM.CO2E.PC` - CO2 emissions per capita
- **Base URL**: `https://api.worldbank.org/v2/`
- **Format**: JSON, XML, CSV
- **Example**: `https://api.worldbank.org/v2/country/all/indicator/SP.URB.GROW?format=json&date=2010:2024`

### 4. UN Data APIs
- **Purpose**: Population projections, urbanization statistics
- **Access**: Free, various formats
- **Key Sources**:
  - World Urbanization Prospects
  - Population Division data
  - Sustainable Development Goals indicators
- **URL**: https://data.un.org/
- **API**: http://data.un.org/ws/

### 5. OECD API
- **Purpose**: Development indicators for member countries
- **Access**: Free for most data
- **Key Datasets**: Regional statistics, urban indicators
- **URL**: https://data.oecd.org/

## 🗺️ Geographic and Infrastructure APIs

### 6. OpenStreetMap APIs
- **Purpose**: Infrastructure mapping, roads, hospitals, schools, utilities
- **Access**: Free, rate-limited
- **APIs**:
  - Overpass API: Complex queries for infrastructure
  - Nominatim: Geocoding and place searches
- **Overpass URL**: https://overpass-api.de/api/interpreter
- **Python Library**: `overpy`, `osmnx`

### 7. Google Earth Engine
- **Purpose**: Advanced satellite data processing
- **Access**: Free for research/education, paid for commercial
- **Capabilities**: Large-scale geospatial analysis
- **Python Library**: `earthengine-api`
- **Registration**: https://earthengine.google.com/

### 8. Mapbox APIs
- **Purpose**: Demographics, traffic, geocoding
- **Access**: Free tier available
- **Relevant APIs**:
  - Tilesets API (population density)
  - Matrix API (travel times - infrastructure accessibility)
- **URL**: https://docs.mapbox.com/api/

## 🏙️ Urban-Specific Data Sources

### 9. Global Human Settlement Layer (GHSL)
- **Purpose**: Urban extent, built-up areas, population grids
- **Access**: Free download from JRC
- **Format**: Raster tiles (requires processing)
- **URL**: https://ghsl.jrc.ec.europa.eu/
- **Use Case**: Urban growth analysis, density calculations

### 10. OpenCellId API
- **Purpose**: Cell tower locations (infrastructure proxy)
- **Access**: Free with registration
- **Use Case**: Communication infrastructure density
- **URL**: https://opencellid.org/

### 11. Natural Earth Data
- **Purpose**: Administrative boundaries, urban areas
- **Access**: Free download
- **Format**: Shapefiles, GeoJSON
- **URL**: https://www.naturalearthdata.com/

## 📊 Economic and Social APIs

### 12. IMF Data API
- **Purpose**: Economic indicators, government finances
- **Access**: Free
- **URL**: https://data.imf.org/
- **Use Case**: Economic capacity assessment

### 13. Gapminder API
- **Purpose**: Social development indicators
- **Access**: Free
- **URL**: https://www.gapminder.org/data/
- **Use Case**: Quality of life metrics

## 🌡️ Climate and Environment APIs

### 14. OpenWeatherMap API
- **Purpose**: Weather data, air quality
- **Access**: Free tier available
- **URL**: https://openweathermap.org/api
- **Use Case**: Environmental stress indicators

### 15. AirVisual API (IQAir)
- **Purpose**: Air quality data
- **Access**: Free tier available
- **URL**: https://www.iqair.com/air-pollution-data-api
- **Use Case**: Environmental health assessment

### 16. Climate Data Online (NOAA)
- **Purpose**: Historical climate data
- **Access**: Free with token
- **URL**: https://www.ncdc.noaa.gov/cdo-web/webservices/v2

## 🚰 Water and Resources APIs

### 17. WRI Aqueduct API
- **Purpose**: Water stress and scarcity data
- **Access**: Free
- **URL**: https://www.wri.org/aqueduct
- **Use Case**: Water resource availability

### 18. FAO AQUASTAT
- **Purpose**: Water resources and irrigation statistics
- **Access**: Free download
- **URL**: https://www.fao.org/aquastat/

## 🔄 Real-time and Social APIs

### 19. Twitter API (X API)
- **Purpose**: Social sentiment, disaster reports
- **Access**: Tiered pricing
- **Use Case**: Real-time urban stress indicators

### 20. Facebook Population Data
- **Purpose**: High-resolution population estimates
- **Access**: Free for research
- **URL**: https://dataforgood.facebook.com/dfg/tools/high-resolution-population-density-maps

## 📋 Implementation Strategy

### Phase 1: Core Data Collection
1. **World Bank API** - Primary socioeconomic indicators
2. **UN Population Data** - Growth projections
3. **NASA Earthdata** - Environmental monitoring
4. **OpenStreetMap** - Infrastructure mapping

### Phase 2: Enhanced Analysis
1. **Google Earth Engine** - Advanced satellite analysis
2. **GHSL Data** - Urban extent processing
3. **Climate APIs** - Environmental stress factors

### Phase 3: Real-time Monitoring
1. **Social media APIs** - Sentiment analysis
2. **Air quality APIs** - Environmental health
3. **Economic APIs** - Financial capacity

## 🔧 Technical Implementation

### Sample API Integration Code

```python
# World Bank API Example
import requests

def get_world_bank_data(country_codes, indicators, years="2010:2024"):
    base_url = "https://api.worldbank.org/v2/country"
    countries = ";".join(country_codes)
    indicator_str = ";".join(indicators)
    
    url = f"{base_url}/{countries}/indicator/{indicator_str}"
    params = {
        'format': 'json',
        'date': years,
        'per_page': 1000
    }
    
    response = requests.get(url, params=params)
    return response.json()

# NASA Earthdata Example
import earthaccess

def search_nasa_data(bbox, start_date, end_date):
    earthaccess.login(persist=True)
    
    results = earthaccess.search_data(
        short_name="MOD13Q1",  # MODIS Vegetation Indices
        bounding_box=bbox,
        temporal=(start_date, end_date)
    )
    
    return results
```

### Rate Limiting and Best Practices

1. **Respect Rate Limits**: Most APIs have rate limits (e.g., World Bank: no limit, NASA: varies)
2. **Cache Data**: Store downloaded data locally to avoid repeated requests
3. **Error Handling**: Implement robust error handling for network issues
4. **Authentication**: Store API keys securely in environment variables
5. **Batch Requests**: Use bulk endpoints when available

### Data Integration Strategy

1. **Spatial Joining**: Use geographic coordinates to combine datasets
2. **Temporal Alignment**: Align time series data to common time periods
3. **Standardization**: Normalize units and scales across different sources
4. **Quality Control**: Implement data validation and outlier detection

## 🚀 Getting Started

1. **Set up accounts** for NASA Earthdata, Google Earth Engine (if needed)
2. **Install required libraries**: `pip install earthaccess overpy requests geopandas`
3. **Configure API keys** in environment variables
4. **Start with World Bank and UN data** as they're most accessible
5. **Gradually add satellite and infrastructure data**

This comprehensive guide provides you with all the major APIs and data sources needed to build a robust urban infrastructure strain prediction model. The combination of these sources will give you the demographic, economic, environmental, and infrastructure data necessary for accurate predictions.
