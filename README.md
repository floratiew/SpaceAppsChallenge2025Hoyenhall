# Urban Infrastructure Strain Prediction Model

A comprehensive data science project that uses NASA Earth observation data and various APIs to predict which rapidly growing cities will face severe strain as population growth outpaces infrastructure and resource capacity by 2030.

## 🎯 Project Overview

This project addresses UN Sustainable Development Goal 11 (Sustainable Cities and Communities) by developing predictive models to identify cities at risk of infrastructure strain due to rapid population growth. The model combines demographic projections, economic indicators, and infrastructure assessments to guide data-driven urban planning decisions.

## 🚀 Features

- **Population Growth Prediction**: ML models to forecast urban population changes
- **Infrastructure Capacity Assessment**: Analysis of existing infrastructure vs. projected needs  
- **Environmental Impact Analysis**: Integration of NASA Earth observation data
- **Resource Availability Monitoring**: Water, energy, and land use assessments
- **Risk Scoring System**: Comprehensive strain risk classification
- **Interactive Dashboard**: Web-based visualization and exploration tools

## 📊 Data Sources

### Primary APIs and Datasets
- **World Bank Open Data API**: Urban development indicators and economic data
- **UN World Urbanization Prospects**: Population projections
- **OpenStreetMap**: Infrastructure mapping data
- **Global Human Settlement Layer (GHSL)**: Urban extent data
- **Alternative satellite sources**: Google Earth Engine (optional)

## 🛠️ Technology Stack

- **Python 3.8+**: Core programming language
- **Pandas/NumPy**: Data manipulation and analysis
- **Scikit-learn/XGBoost**: Machine learning models
- **GeoPandas**: Geospatial data processing
- **Plotly/Dash**: Interactive visualizations
- **Requests**: API data collection
- **Streamlit**: Dashboard deployment

## 📁 Project Structure

```
├── data/
│   ├── raw/              # Raw data from APIs
│   ├── processed/        # Cleaned and processed data
│   └── external/         # External datasets
├── src/
│   ├── data_collection/  # API integration scripts
│   ├── preprocessing/    # Data cleaning and preparation
│   ├── models/          # ML model implementations
│   ├── visualization/   # Dashboard and plotting code
│   └── utils/           # Utility functions
├── notebooks/           # Jupyter notebooks for analysis
├── config/             # Configuration files
├── tests/              # Unit tests
└── dashboard/          # Web dashboard files
```

## 🚀 Quick Start

1. **Clone and Setup**
   ```bash
   cd tekna
   pip install -r requirements.txt
   ```

2. **Configure Environment (optional)**
   ```bash
   cp .env.example .env
   # World Bank API requires no authentication
   # Add other API keys if using additional services
   ```

3. **Run Data Collection**
   ```bash
   python src/data_collection/collect_all_data.py
   ```

4. **Train Models**
   ```bash
   python src/models/train_prediction_model.py
   ```

5. **Launch Dashboard**
   ```bash
   streamlit run dashboard/app.py
   ```

## 🔑 API Information

### NASA Earthdata
- **Purpose**: Satellite imagery, land use, vegetation indices, urban heat islands
- **Access**: Requires free NASA Earthdata account
- **Data**: MODIS, Landsat, VIIRS datasets

### World Bank Open Data API
- **Purpose**: Urban development indicators, GDP, infrastructure metrics
- **Access**: Free, no authentication required
- **Endpoints**: Population, urban development, economic indicators

### UN Data APIs
- **Purpose**: Population projections, urban growth statistics
- **Access**: Free access to World Urbanization Prospects data
- **Format**: CSV downloads and REST API

## 📈 Model Components

1. **Population Growth Predictor**: Time series forecasting using demographic data
2. **Infrastructure Capacity Analyzer**: Spatial analysis of existing infrastructure
3. **Environmental Risk Assessor**: Climate and environmental impact evaluation
4. **Resource Availability Estimator**: Water, energy, and land resource analysis
5. **Strain Risk Classifier**: Ensemble model combining all factors

## 🎯 Target Outcomes

- Identify top 50 cities at highest risk of infrastructure strain by 2030
- Provide risk scores with confidence intervals
- Generate actionable insights for urban planners
- Create interactive tools for policy makers

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/new-analysis`)
3. Commit changes (`git commit -am 'Add new analysis'`)
4. Push to branch (`git push origin feature/new-analysis`)
5. Create Pull Request

## 📜 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- NASA Earthdata for satellite observation data
- World Bank for urban development indicators
- UN Department of Economic and Social Affairs for population data
- OpenStreetMap contributors for infrastructure mapping
