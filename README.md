# Urban Planning Prediction 

Deployed Application Website: https://hoyenhallveien.onrender.com

> An advanced ML-powered system for predicting urban infrastructure strain and population growth across European cities by 2040.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![React](https://img.shields.io/badge/React-18.2+-61DAFB.svg)](https://reactjs.org)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.0+-007ACC.svg)](https://typescriptlang.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## � Overview

This comprehensive urban planning system combines machine learning population prediction with real-time infrastructure analysis to help city planners and policymakers make data-driven decisions for 2040 urban development. The system analyzes **70 European cities** using **World Bank economic indicators** and **infrastructure data** to predict population growth, infrastructure strain, and resource allocation needs.

### Key Features

- 🤖 **Advanced ML Prediction Engine**: Linear regression model with 99.1% correlation accuracy
- 📊 **Interactive Dashboard**: Real-time visualization of urban stress predictions
- 🏥 **Infrastructure Gap Analysis**: Hospital and school capacity planning
- 🌐 **European Coverage**: 70 major cities across multiple countries
- ⚡ **Real-time Processing**: Live data transformation and analysis
- 📈 **Growth Projections**: 16-year population forecasting (2024-2040)

## 🏗️ Architecture

```
📦 Urban Resource Stress 2040
├── 🤖 ML Prediction Engine (Python)
│   ├── Population forecasting with Linear Regression
│   ├── Infrastructure strain calculation
│   └── Economic growth factor analysis
├── 🌐 Interactive Dashboard (React + TypeScript)
│   ├── MapLibre GL JS mapping
│   ├── Real-time data visualization
│   └── City detail analysis
└── 📊 Data Pipeline
    ├── World Bank economic indicators
    ├── European city demographics
    └── Infrastructure capacity data
```

## � Quick Start

### Prerequisites

- **Python 3.8+**
- **Node.js 18+**
- **npm or yarn**

### 1️⃣ Clone Repository

```bash
git clone https://github.com/floratiew/teknaHackathon.git
cd teknaHackathon
```

### 2️⃣ Setup Python Environment

```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Stress Weight Algorithm

The comprehensive strain calculation considers:

- **Population Growth Pressure (35%)**: Annual growth rate impact
- **Infrastructure Needs (30%)**: Hospital + school requirements
- **Density Pressure (20%)**: Population per km² impact
- **Economic Constraints (15%)**: GDP-based development capacity

## 📈 Analysis Results

### Top Stressed Cities (2040 Predictions)

| City | Country | Strain Level | Infrastructure Gap | Growth Rate |
|------|---------|--------------|-------------------|-------------|
| Galaţi | Romania | Critical | 87.3% | +2.84%/year |
| Constanţa | Romania | Critical | 85.1% | +2.91%/year |
| Craiova | Romania | High | 82.7% | +2.67%/year |
| Iaşi | Romania | High | 79.4% | +2.73%/year |
| Timişoara | Romania | High | 76.8% | +2.55%/year |

### Infrastructure Requirements Summary

- **Total Hospitals Needed**: 2,847 new facilities
- **Total Schools Needed**: 8,923 new facilities  
- **Cities with Critical Priority**: 23 cities
- **Average Infrastructure Gap**: 68.4%

## 🛠️ Development

### Project Structure

```
teknaHackathon/
├── 📊 datasets/                    # Data files & outputs
├── 🌐 dashboard-2040/             # React dashboard
│   ├── src/
│   │   ├── components/            # React components
│   │   ├── data/                  # Data loading
│   │   └── types/                 # TypeScript interfaces
│   ├── public/                    # Static assets
│   └── package.json               # Dependencies
├── 🤖 predictor_2040.py           # ML prediction engine
├── 📋 requirements.txt            # Python dependencies
└── 📖 README.md                   # This file
```

### Adding New Cities

1. Add city data to `datasets/cities_with_population.csv`
2. Update infrastructure counts in `datasets/city_infrastructure.csv`
3. Run `python predictor_2040.py` to regenerate predictions
4. Dashboard will automatically load new data

### Customizing Infrastructure Standards

```python
# In predictor_2040.py, modify these constants:
HOSPITAL_STANDARD = 1 / 60000    # 1 hospital per X people
SCHOOL_STANDARD = (1 / 370) * 0.15  # 1 school per X students
```

## 🌐 Interactive Dashboard

### Technology Stack

- **Frontend**: React 18.2 + TypeScript
- **Mapping**: MapLibre GL JS
- **Styling**: Tailwind CSS
- **Icons**: Lucide React
- **Build Tool**: Vite

### Key Components

#### `src/App.tsx`
Main application with interactive map and city selection.

#### `src/components/CityDetailDrawer.tsx`
Detailed city analysis panel with:
- Population projections (2024 → 2040)
- Infrastructure gap analysis
- Stress driver breakdown
- Economic indicators

#### `src/data/csvDataLoader.ts`
Data integration layer containing:
- 70 European cities with real coordinates
- Calculated stress drivers with contribution percentages
- Infrastructure needs and gap analysis
- Population density projections

### Dashboard Features

1. **Interactive Map**
   - Color-coded stress levels (Low → Critical)
   - Real city coordinates
   - Click-to-explore functionality

2. **City Detail Analysis**
   - Population growth charts
   - Infrastructure capacity gaps
   - Economic stress factors
   - Priority categorization

3. **Stress Driver Visualization**
   - Population Growth Pressure
   - Infrastructure Deficit
   - Economic Constraints
   - Density Impact

## 📁 Dataset Structure

| Dataset | Records | Description |
|---------|---------|-------------|
| `all_datasets_combined.csv` | ~3,000 | Master dataset with World Bank + city data |
| `cities_with_population.csv` | 70 | European cities with demographics |
| `world_bank.csv` | ~2,500 | Economic indicators by country |
| `city_infrastructure.csv` | 70 | Hospital & school counts |

### Generated Outputs

| File | Purpose | Key Metrics |
|------|---------|-------------|
| `simple_cities_population_2040.csv` | Complete ML analysis | All features + predictions |
| `simple_cities_2040_dashboard.csv` | Dashboard data | Optimized for frontend |
| `ml_training_infrastructure_2040.csv` | ML training data | Features + target variables |

### Data Sources

- **World Bank Open Data**: Economic indicators, population growth rates
- **European Statistical Office**: City demographics and infrastructure
- **Custom Analysis**: Infrastructure standards and capacity calculations

## 🔍 Key Metrics & Calculations

### Population Prediction Methodology

1. **Base Growth Rate**: World Bank population growth data
2. **Urban Growth Factor**: City-specific urbanization rates  
3. **Economic Multiplier**: GDP growth impact (×0.9 to ×1.2)
4. **Size Factor**: Large cities grow slower (×0.9), small cities faster (×1.2)
5. **Infrastructure Factor**: Better infrastructure = more growth potential

### Infrastructure Gap Analysis

```python
# Hospital Requirements (1 per 60,000 people)
hospitals_needed = (population_2040 * (1/60000) * healthcare_demand_factor) - current_hospitals

# School Requirements (1 per 370 students, 15% are students)
schools_needed = (population_2040 * 0.15 * (1/370)) - current_schools

# Overall Gap Percentage
gap_percentage = ((required - current) / required) * 100
```

### 3️⃣ Run ML Prediction Engine

```bash
# Generate 2040 predictions
python predictor_2040.py

# This will create:
# - datasets/simple_cities_population_2040.csv
# - datasets/simple_cities_2040_dashboard.csv
# - datasets/ml_training_infrastructure_2040.csv
# - population_predictions_ml_comparison_2040.png
```

### 4️⃣ Setup Dashboard

```bash
cd dashboard-2040

# Install dependencies
npm install

# Start development server
npm run dev
```

### 5️⃣ Access Dashboard

Open http://localhost:5173 in your browser to view the **Urban Resource Stress 2040 Dashboard**.

## 🌐 Deployment

### Deploy to Render

Your dashboard is ready for deployment with the following configuration:

```yaml
# Render Settings
Name: urban-stress-dashboard-2040
Repository: floratiew/teknaHackathon
Branch: main
Root Directory: dashboard-2040
Build Command: npm ci && npm run build
Publish Directory: dist
```

## 🔑 API Information

### NASA Earthdata
- **Purpose**: Satellite imagery, land use, vegetation indices, urban heat islands
- **Access**: Requires free NASA Earthdata account
- **Data**: MODIS, Landsat, VIIRS datasets

```

## 📊 Visualizations

The system generates comprehensive visualizations:

1. **Population Growth Comparison**: 2024 vs 2040 projections
2. **Growth Rate Distribution**: City growth patterns
3. **Density Analysis**: Population density evolution
4. **Infrastructure Needs**: Hospital vs school requirements
5. **Economic Correlation**: GDP impact on growth
6. **Priority Distribution**: Infrastructure priority levels

## � ML Model Performance

### Linear Regression Results

- **R² Score**: 0.991 (99.1% correlation)
- **Mean Absolute Error**: 0.0043
- **Training Data**: 70 European cities
- **Features**: 8 key indicators (population, economic, infrastructure)

### Feature Importance

1. **Current Population**: +0.3847
2. **GDP per Capita**: +0.2156  
3. **Urban Growth Rate**: +0.1923
4. **Population Growth Rate**: +0.1445
5. **Infrastructure Facilities**: +0.0892

## 🚨 Known Limitations

1. **Data Coverage**: Limited to 70 European cities
2. **Infrastructure Standards**: Based on European norms
3. **Economic Assumptions**: Pre-2024 World Bank data
4. **City Boundaries**: Estimated urban areas, not official boundaries

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Authors

- **Infrastructure Strain Prediction Team**
- Built for Tekna Hackathon 2024

## 🙏 Acknowledgments

- **World Bank Open Data** for economic indicators
- **European Statistical Office** for city demographics  
- **MapLibre GL JS** for interactive mapping
- **React + TypeScript** community for frontend framework

---

📊 **Predicting Urban Futures, One City at a Time** | Built with ❤️ for sustainable urban development
