"""
Population Prediction Model for 2040 - Urban Growth Forecasting
===============================================================

This script predicts city populations for 2040 and creates new features
for future infrastructure planning, including:
1. 2040 population predictions using multiple forecasting methods
2. 2040 population density calculations
3. Future infrastructure strain analysis
4. Updated hospital and school needs for 2040

Methods u        # Infrastructure analysis
        total_hospitals_needed = df['hospitals_needed_2040'].sum()
        total_schools_needed = df['schools_needed_2040'].sum()
        avg_strain_weight = df['strain_weight'].mean()
        
        print(f"\n🏗️ Infrastructure Analysis for 2040:")
        print(f"   • Total hospitals needed: {total_hospitals_needed:,}")
        print(f"   • Total schools needed: {total_schools_needed:,}")
        print(f"   • Average infrastructure strain weight: {avg_strain_weight:.3f}")
        
        # Most strained cities
        print(f"\n⚠️ TOP 5 MOST INFRASTRUCTURE-STRAINED CITIES:")
        top_strain = df.nlargest(5, 'strain_weight')[
            ['city_name', 'country_name', 'strain_weight', 'infrastructure_priority', 'hospitals_needed_2040', 'schools_needed_2040']
        ]
        for _, city in top_strain.iterrows():
            print(f"   • {city['city_name']}, {city['country_name']}: "
                  f"Strain={city['strain_weight']:.3f} ({city['infrastructure_priority']}) - "
                  f"Needs: {city['hospitals_needed_2040']} hospitals, {city['schools_needed_2040']} schools")Linear growth projection based on urban growth rates
- Economic development correlation
- Regional growth patterns
- Population capacity models

Author: Infrastructure Strain Prediction Team
Date: 2024
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

class PopulationPredictor2040:
    def __init__(self):
        self.scaler = StandardScaler()
        self.population_model = None
        self.growth_patterns = {}
        
    def load_data(self, filepath):
        """Load the cities dataset"""
        print(" Loading cities dataset for population prediction...")
        df = pd.read_csv(filepath)
        print(f"   ✅ Loaded {len(df)} cities from {df['country_iso'].nunique()} countries")
        return df
    
    def analyze_growth_patterns(self, df):
        """Analyze regional and economic growth patterns"""
        print("📈 Analyzing growth patterns...")
        
        # Define regions for growth analysis
        regions = {
            'Western_Europe': ['AUT', 'IRL', 'DEU', 'BEL', 'FRA', 'LUX', 'NLD', 'CHE', 'GBR'],
            'Eastern_Europe': ['HUN', 'ROU', 'SVN', 'HRV', 'BGR', 'CZE', 'EST', 'LVA', 'LTU', 'POL', 'SVK'],
            'Southern_Europe': ['PRT', 'ESP', 'ITA', 'GRC', 'CYP', 'MLT'],
            'Nordic': ['DNK', 'FIN', 'NOR', 'SWE']
        }
        
        def get_region(country_iso):
            for region, countries in regions.items():
                if country_iso in countries:
                    return region
            return 'Other'
        
        df['region'] = df['country_iso'].apply(get_region)
        
        # Historical growth rates by region (approximate annual rates)
        historical_growth_rates = {
            'Western_Europe': 0.008,   # 0.8% annual growth
            'Eastern_Europe': 0.005,   # 0.5% annual growth (lower due to emigration)
            'Southern_Europe': 0.006,  # 0.6% annual growth
            'Nordic': 0.012,           # 1.2% annual growth (higher immigration)
            'Other': 0.007
        }
        
        # GDP influence on growth (higher GDP = higher growth potential)
        # Cities with higher GDP per capita tend to attract more population
        gdp_growth_factor = {
            'High': 1.3,    # GDP > 40k
            'Medium': 1.1,  # GDP 20k-40k
            'Low': 0.9      # GDP < 20k
        }
        
        # Store growth patterns
        self.growth_patterns = {
            'regional_rates': historical_growth_rates,
            'gdp_factors': gdp_growth_factor,
            'regions': regions
        }
        
        return df
    
    def create_growth_features(self, df):
        """Create features that influence population growth"""
        print("🏗️ Creating population growth features...")
        
        # Economic attractiveness (higher GDP = more attractive for migration)
        df['economic_attractiveness'] = np.log1p(df['gdp_per_capita_current_usd'])
        
        # Urban concentration (major cities grow faster)
        df['urban_concentration_factor'] = df['urban_population_share'] / 100
        
        # Infrastructure capacity (better infrastructure = growth potential)
        df['infrastructure_capacity'] = (
            df['facilities_per_1000_people'] * 
            np.log1p(df['gdp_per_capita_current_usd']) / 1000
        )
        
        # Country development level
        df['country_development'] = (
            df['gdp_per_capita_current_usd'] * 
            df['life_expectancy_at_birth'] / 1000
        )
        
        # City size momentum (larger cities tend to grow faster up to a point)
        df['size_momentum'] = np.log1p(df['estimated_population'])
        
        # Regional competitiveness
        regional_gdp_avg = df.groupby('region')['gdp_per_capita_current_usd'].transform('mean')
        df['regional_competitiveness'] = df['gdp_per_capita_current_usd'] / regional_gdp_avg
        
        return df
    
    def predict_population_2040_method1(self, df):
        """Method 1: Real growth rate projection (if available) or regional fallback"""
        print("📊 Method 1: Growth rate projection...")
        
        # Years from 2024 to 2040
        years_ahead = 2040 - 2024
        
        # Check if we have real growth rate data in the CSV
        if 'growth_rate' in df.columns or 'annual_growth_rate' in df.columns:
            print("   ✅ Using REAL growth rate data from CSV")
            # Use actual growth rates from your data
            growth_col = 'growth_rate' if 'growth_rate' in df.columns else 'annual_growth_rate'
            df['base_growth_rate'] = df[growth_col]
        else:
            print("   ⚠️ No growth rate column found - using assumed regional rates")
            # Fallback to regional growth rates
            regional_rates = self.growth_patterns['regional_rates']
            df['base_growth_rate'] = df['region'].map(regional_rates)
        
        # Adjust for economic factors
        gdp_categories = pd.cut(df['gdp_per_capita_current_usd'], 
                               bins=[0, 20000, 40000, float('inf')],
                               labels=['Low', 'Medium', 'High'])
        
        # Convert to numeric multipliers directly
        gdp_multipliers = np.where(gdp_categories == 'Low', 0.9,
                                  np.where(gdp_categories == 'Medium', 1.1,
                                          np.where(gdp_categories == 'High', 1.3, 1.0)))
        
        # Adjust for city size (diminishing returns for very large cities)
        size_adjustment = np.where(
            df['estimated_population'] > 2000000, 0.8,  # Large cities grow slower
            np.where(df['estimated_population'] > 500000, 1.0,  # Medium cities normal
                    1.2)  # Small cities can grow faster
        )
        
        # Calculate adjusted growth rate
        df['adjusted_growth_rate'] = (
            df['base_growth_rate'] * 
            gdp_multipliers * 
            size_adjustment *
            df['regional_competitiveness'].clip(0.5, 1.5)  # Cap extreme values
        )
        
        # Project to 2040
        df['population_2040_method1'] = (
            df['estimated_population'] * 
            (1 + df['adjusted_growth_rate']) ** years_ahead
        )
        
        return df
    
    def predict_population_2040_method2(self, df):
        """Method 2: Machine Learning approach using city characteristics"""
        print("🤖 Method 2: Machine Learning approach...")
        
        # Features for ML model
        ml_features = [
            'estimated_population', 'gdp_per_capita_current_usd', 'life_expectancy_at_birth',
            'urban_population_share', 'population_share_of_country', 'facilities_per_1000_people',
            'economic_attractiveness', 'infrastructure_capacity', 'country_development',
            'size_momentum', 'regional_competitiveness'
        ]
        
        # Handle missing values
        df[ml_features] = df[ml_features].fillna(df[ml_features].median())
        
        # Create synthetic growth targets based on method 1 for training
        # (This is a simplified approach - in reality you'd have historical data)
        X = df[ml_features]
        y = df['adjusted_growth_rate']  # Use growth rate as target
        
        # Train Random Forest for growth rate prediction
        self.population_model = RandomForestRegressor(
            n_estimators=100, 
            max_depth=10, 
            random_state=42
        )
        
        self.population_model.fit(X, y)
        
        # Predict growth rates
        predicted_growth_rates = self.population_model.predict(X)
        
        # Apply to population projection
        years_ahead = 2040 - 2024
        df['population_2040_method2'] = (
            df['estimated_population'] * 
            (1 + predicted_growth_rates) ** years_ahead
        )
        
        return df
    
    def predict_population_2040_ensemble(self, df):
        """Method 3: Ensemble of multiple methods"""
        print("🎯 Method 3: Ensemble prediction...")
        
        # Weighted average of methods
        df['population_2040_ensemble'] = (
            df['population_2040_method1'] * 0.6 +  # Regional method 60%
            df['population_2040_method2'] * 0.4    # ML method 40%
        )
        
        # Add some realistic constraints
        # Cities can't grow more than 3x their current size by 2040
        max_growth = df['estimated_population'] * 3
        df['population_2040_ensemble'] = np.minimum(
            df['population_2040_ensemble'], 
            max_growth
        )
        
        # Cities can't shrink below 80% of current size (some decline possible)
        min_population = df['estimated_population'] * 0.8
        df['population_2040_ensemble'] = np.maximum(
            df['population_2040_ensemble'], 
            min_population
        )
        
        # Final prediction (using ensemble as primary)
        df['population_2040_predicted'] = df['population_2040_ensemble']
        
        return df
    
    def estimate_city_areas(self, df):
        """Estimate city areas based on population and urban characteristics"""
        print("📐 Estimating city areas (original data had zero areas)...")
        
        # Typical urban density patterns (people per km²):
        # - European capitals/major cities: 3000-6000 people/km²
        # - Large cities: 2000-4000 people/km²
        # - Medium cities: 1500-3000 people/km²
        # - Small cities: 1000-2000 people/km²
        
        # Base density assumptions by city size
        def get_typical_density(population):
            if population > 2000000:    # Major metropolitan areas
                return 4000
            elif population > 1000000:  # Large cities
                return 3500
            elif population > 500000:   # Medium-large cities
                return 3000
            elif population > 200000:   # Medium cities
                return 2500
            elif population > 100000:   # Small-medium cities
                return 2000
            else:                       # Small cities
                return 1500
        
        # Calculate base areas using typical densities
        typical_densities = df['estimated_population'].apply(get_typical_density)
        base_areas = df['estimated_population'] / typical_densities
        
        # Adjust for country characteristics (some countries are more/less dense)
        country_density_factors = {
            'Austria': 1.0, 'Ireland': 0.8, 'Germany': 1.1, 'Belgium': 1.3,
            'Bulgaria': 0.9, 'Croatia': 0.8, 'Hungary': 1.0, 'Romania': 0.9,
            'Slovenia': 0.9, 'Czech Republic': 1.1, 'Estonia': 0.7, 'Latvia': 0.7,
            'Lithuania': 0.8, 'Poland': 1.0, 'Slovakia': 1.0, 'Portugal': 0.9,
            'Spain': 0.95, 'Italy': 1.2, 'Greece': 1.1, 'Cyprus': 1.0,
            'Malta': 1.5, 'Denmark': 1.0, 'Finland': 0.6, 'Norway': 0.5, 'Sweden': 0.7
        }
        
        # Apply country adjustments
        country_factors = df['country_name'].map(country_density_factors).fillna(1.0)
        adjusted_areas = base_areas / country_factors
        
        # Add some realistic variation (±20%)
        np.random.seed(42)  # For reproducible results
        variation = np.random.uniform(0.8, 1.2, len(df))
        final_areas = adjusted_areas * variation
        
        # Ensure minimum area (no city smaller than 5 km²)
        final_areas = np.maximum(final_areas, 5.0)
        
        print(f"   ✅ Estimated areas for {len(df)} cities (range: {final_areas.min():.1f} - {final_areas.max():.1f} km²)")
        return final_areas
    
    def create_2040_features(self, df):
        """Create 2040-based features including density and infrastructure needs"""
        print("🏙️ Creating 2040 features...")
        
        # Population growth metrics
        df['population_growth_2024_2040'] = df['population_2040_predicted'] - df['estimated_population']
        df['population_growth_rate_total'] = (
            (df['population_2040_predicted'] / df['estimated_population']) - 1
        ) * 100
        df['population_growth_rate_annual'] = (
            (df['population_2040_predicted'] / df['estimated_population']) ** (1/16) - 1
        ) * 100
        
        # Estimate city areas if missing (all are currently 0)
        df['estimated_area_km2_calculated'] = self.estimate_city_areas(df)
        
        # 2040 Density features using calculated areas
        df['population_density_2040'] = (
            df['population_2040_predicted'] / df['estimated_area_km2_calculated']
        )
        
        # === ADDITIONAL ML FEATURES FOR INFRASTRUCTURE PREDICTION ===
        
        # 1. Demographic Features
        df['population_per_km2_2040'] = df['population_density_2040']  # Alias for clarity
        df['population_change_absolute'] = df['population_growth_2024_2040']
        df['population_change_rate'] = df['population_growth_rate_annual']
        
        # 2. Infrastructure Demand Features
        # School-age population estimate (typically ~15-20% of total population)
        df['estimated_school_age_population'] = df['population_2040_predicted'] * 0.18
        df['estimated_school_age_current'] = df['estimated_population'] * 0.18
        
        # Healthcare demand (higher for older populations, approximated by development level)
        df['healthcare_demand_factor'] = np.where(
            df['gdp_per_capita_current_usd'] > 40000, 1.3,  # Developed countries = aging population
            np.where(df['gdp_per_capita_current_usd'] > 20000, 1.1, 1.0)
        )
        
        # 3. Current Infrastructure Gap Features
        df['current_hospitals_per_1000'] = (df['hospitals_count'] / df['estimated_population']) * 1000
        df['current_schools_per_1000'] = (df['schools_count'] / df['estimated_population']) * 1000
        df['current_infrastructure_deficit'] = np.maximum(0, 
            ((df['estimated_population'] * 0.9 / 1000) - df['hospitals_count']) + 
            ((df['estimated_population'] * 15 / 1000) - df['schools_count'])
        )
        
        # 4. Urban Planning Features
        df['urban_density_pressure'] = df['population_density_2040'] / 1000  # Normalized density
        df['infrastructure_capacity_ratio'] = df['total_amenities'] / df['estimated_population'] * 1000
        df['land_scarcity_factor'] = np.where(
            df['estimated_area_km2_calculated'] < 50, 1.5,  # Small cities = land constrained
            np.where(df['estimated_area_km2_calculated'] < 200, 1.2, 1.0)
        )
        
        # 5. Economic Capacity Features
        df['economic_infrastructure_capacity'] = (
            df['gdp_per_capita_current_usd'] / 1000 *  # Economic strength
            df['population_2040_predicted'] / 100000   # Population scale
        )
        df['investment_priority_score'] = (
            df['population_growth_rate_annual'] * 0.4 +  # Growth urgency
            (1 - df['current_infrastructure_deficit'] / df['current_infrastructure_deficit'].max()) * 0.3 +  # Current gap
            (df['gdp_per_capita_current_usd'] / df['gdp_per_capita_current_usd'].max()) * 0.3  # Economic capacity
        )
        
        # 6. Regional Competition Features
        regional_avg_hospitals = df.groupby('region')['current_hospitals_per_1000'].transform('mean')
        regional_avg_schools = df.groupby('region')['current_schools_per_1000'].transform('mean')
        df['hospital_deficit_vs_region'] = regional_avg_hospitals - df['current_hospitals_per_1000']
        df['school_deficit_vs_region'] = regional_avg_schools - df['current_schools_per_1000']
        
        # 7. Infrastructure Strain Weight (0-1 scale, higher = more strained)
        # Combine multiple strain indicators
        df['strain_weight'] = (
            # Population growth pressure (30%)
            (df['population_growth_rate_annual'] / df['population_growth_rate_annual'].max()) * 0.3 +
            # Current infrastructure deficit (25%)
            (df['current_infrastructure_deficit'] / df['current_infrastructure_deficit'].max()) * 0.25 +
            # Density pressure (20%)
            (df['urban_density_pressure'] / df['urban_density_pressure'].max()) * 0.2 +
            # Economic constraints (inverse - lower GDP = higher strain) (15%)
            (1 - df['gdp_per_capita_current_usd'] / df['gdp_per_capita_current_usd'].max()) * 0.15 +
            # Land constraints (10%)
            ((2 - df['land_scarcity_factor']) / 2) * 0.1
        )
        
        # 8. Target Variables for ML (what we want to predict)
        # CORRECTED STANDARDS based on OECD/EU reality (2023 data)
        WHO_HOSPITAL_STANDARD = 0.9 / 1000   # hospitals per person (EU average)
        UNESCO_SCHOOL_STANDARD = 15 / 1000   # schools per person (European reality)
        
        # Hospitals needed by 2040 (TARGET)
        df['hospitals_needed_2040'] = np.maximum(
            0, 
            (df['population_2040_predicted'] * WHO_HOSPITAL_STANDARD * df['healthcare_demand_factor']) - df['hospitals_count']
        ).round().astype(int)
        
        # Schools needed by 2040 (TARGET)
        df['schools_needed_2040'] = np.maximum(
            0,
            (df['estimated_school_age_population'] * UNESCO_SCHOOL_STANDARD / 0.18) - df['schools_count']
        ).round().astype(int)
        
        # Additional schools/hospitals needed from current state
        df['additional_hospitals_2024_2040'] = np.maximum(0,
            df['hospitals_needed_2040'] - 
            np.maximum(0, (df['estimated_population'] * WHO_HOSPITAL_STANDARD) - df['hospitals_count'])
        ).round().astype(int)
        
        df['additional_schools_2024_2040'] = np.maximum(0,
            df['schools_needed_2040'] - 
            np.maximum(0, (df['estimated_population'] * UNESCO_SCHOOL_STANDARD) - df['schools_count'])
        ).round().astype(int)
        
        # 9. Infrastructure Priority Categories
        df['infrastructure_priority'] = pd.cut(
            df['strain_weight'],
            bins=[0, 0.3, 0.6, 0.8, 1.0],
            labels=['Low', 'Medium', 'High', 'Critical']
        )
        
        # 10. Simple growth score for compatibility
        df['growth_score'] = (
            df['population_growth_rate_annual'] / df['population_growth_rate_annual'].max()
        )
        
        # Population density categories for 2040
        df['density_category_2040'] = pd.cut(
            df['population_density_2040'],
            bins=[0, 1000, 2500, 5000, 8000, float('inf')],
            labels=['Low', 'Medium', 'High', 'Very_High', 'Extremely_High']
        )
        
        # Also calculate current density for comparison
        df['population_density_current'] = (
            df['estimated_population'] / df['estimated_area_km2_calculated']
        )
        
        # Urban pressure index (new population vs current capacity)
        df['urban_pressure_index_2040'] = (
            df['population_growth_2024_2040'] / 
            np.maximum(df['total_amenities'] * 100, 1)  # Amenities as capacity proxy
        )
        
        return df
    
    def create_summary_report(self, df):
        """Create summary report of 2040 predictions"""
        print("\n📊 2040 POPULATION PREDICTION SUMMARY")
        print("="*60)
        
        # Overall statistics
        total_current_pop = df['estimated_population'].sum()
        total_2040_pop = df['population_2040_predicted'].sum()
        total_growth = total_2040_pop - total_current_pop
        average_growth_rate = df['population_growth_rate_annual'].mean()
        
        print(f"📈 Overall Population Projections:")
        print(f"   • Current total population: {total_current_pop:,.0f}")
        print(f"   • Predicted 2040 population: {total_2040_pop:,.0f}")
        print(f"   • Total growth: +{total_growth:,.0f} ({(total_growth/total_current_pop)*100:.1f}%)")
        print(f"   • Average annual growth rate: {average_growth_rate:.2f}%")
        
        # Population density analysis
        avg_density_2040 = df['population_density_2040'].mean()
        max_density_city = df.loc[df['population_density_2040'].idxmax()]
        
        print(f"\n�️ Population Density Analysis for 2040:")
        print(f"   • Average density: {avg_density_2040:,.0f} people/km²")
        print(f"   • Highest density: {max_density_city['city_name']}, {max_density_city['country_name']} ({max_density_city['population_density_2040']:,.0f} people/km²)")
        
        # Top growing cities
        print(f"\n🚀 TOP 5 FASTEST GROWING CITIES (by growth rate):")
        top_growth = df.nlargest(5, 'population_growth_rate_annual')[
            ['city_name', 'country_name', 'estimated_population', 'population_2040_predicted', 
             'population_growth_rate_annual']
        ]
        for _, city in top_growth.iterrows():
            print(f"   • {city['city_name']}, {city['country_name']}: "
                  f"{city['estimated_population']:,.0f} → {city['population_2040_predicted']:,.0f} "
                  f"({city['population_growth_rate_annual']:+.2f}% annually)")
        
        # Highest infrastructure investment priority
        print(f"\n💰 TOP 5 INFRASTRUCTURE INVESTMENT PRIORITIES:")
        top_investment = df.nlargest(5, 'investment_priority_score')[
            ['city_name', 'country_name', 'investment_priority_score', 'economic_infrastructure_capacity', 'strain_weight']
        ]
        for _, city in top_investment.iterrows():
            print(f"   • {city['city_name']}, {city['country_name']}: "
                  f"Priority={city['investment_priority_score']:.3f}, "
                  f"Economic Capacity={city['economic_infrastructure_capacity']:.1f}, "
                  f"Strain={city['strain_weight']:.3f}")
        
        # Regional infrastructure analysis
        print(f"\n🌍 REGIONAL INFRASTRUCTURE ANALYSIS:")
        regional_stats = df.groupby('region').agg({
            'strain_weight': 'mean',
            'hospitals_needed_2040': 'sum',
            'schools_needed_2040': 'sum',
            'investment_priority_score': 'mean'
        }).round(2)
        
        for region in df['region'].unique():
            if region in regional_stats.index:
                stats = regional_stats.loc[region]
                print(f"   • {region}: Strain={stats['strain_weight']:.3f}, "
                      f"Needs: {stats['hospitals_needed_2040']:.0f} hospitals & {stats['schools_needed_2040']:.0f} schools, "
                      f"Investment Priority={stats['investment_priority_score']:.3f}")
        
        return df
    
    def create_visualization(self, df):
        """Create visualizations of population predictions"""
        print("\n📊 Creating population prediction visualizations...")
        
        plt.figure(figsize=(15, 12))
        
        # Population growth comparison
        plt.subplot(2, 2, 1)
        plt.scatter(df['estimated_population'], df['population_2040_predicted'], 
                   c=df['population_growth_rate_annual'], cmap='viridis', alpha=0.7)
        plt.plot([df['estimated_population'].min(), df['estimated_population'].max()],
                [df['estimated_population'].min(), df['estimated_population'].max()], 'r--', alpha=0.5)
        plt.xlabel('Current Population (2024)')
        plt.ylabel('Predicted Population (2040)')
        plt.title('Population Growth Projection: 2024 vs 2040')
        plt.colorbar(label='Annual Growth Rate (%)')
        
        # Growth rate distribution
        plt.subplot(2, 2, 2)
        plt.hist(df['population_growth_rate_annual'], bins=20, alpha=0.7, color='skyblue')
        plt.xlabel('Annual Growth Rate (%)')
        plt.ylabel('Number of Cities')
        plt.title('Distribution of Annual Growth Rates')
        plt.axvline(df['population_growth_rate_annual'].mean(), color='red', linestyle='--', 
                   label=f'Mean: {df["population_growth_rate_annual"].mean():.2f}%')
        plt.legend()
        
        # Population density analysis
        plt.subplot(2, 2, 3)
        plt.scatter(df['population_2040_predicted'], df['population_density_2040'], 
                   c=df['population_growth_rate_annual'], cmap='plasma', alpha=0.7)
        plt.xlabel('Predicted 2040 Population')
        plt.ylabel('Population Density 2040 (people/km²)')
        plt.title('2040 Population vs Density')
        plt.colorbar(label='Annual Growth Rate (%)')
        
        # Regional comparison
        plt.subplot(2, 2, 4)
        regional_growth = df.groupby('region')['population_growth_rate_annual'].mean().sort_values()
        regional_growth.plot(kind='barh', ax=plt.gca(), color='lightcoral')
        plt.xlabel('Average Annual Growth Rate (%)')
        plt.title('Average Growth Rate by Region')
        
        plt.tight_layout()
        plt.savefig('population_predictions_2040.png', dpi=300, bbox_inches='tight')
        print("   ✅ Visualization saved as 'population_predictions_2040.png'")
        
    def predict_2040_populations(self, filepath):
        """Main prediction pipeline"""
        print("🚀 STARTING 2040 POPULATION PREDICTION PIPELINE")
        print("="*60)
        
        # Load and prepare data
        df = self.load_data(filepath)
        df = self.analyze_growth_patterns(df)
        df = self.create_growth_features(df)
        
        # Apply prediction methods
        df = self.predict_population_2040_method1(df)
        df = self.predict_population_2040_method2(df)
        df = self.predict_population_2040_ensemble(df)
        
        # Create 2040 features
        df = self.create_2040_features(df)
        
        # Generate report and visualization
        df = self.create_summary_report(df)
        self.create_visualization(df)
        
        print("\n✅ 2040 POPULATION PREDICTION COMPLETED!")
        return df

def main():
    """Main execution function"""
    print("🏙️ URBAN POPULATION PREDICTION 2040")
    print("="*50)
    
    # Initialize predictor
    predictor = PopulationPredictor2040()
    
    # Run prediction pipeline
    input_file = 'datasets/cities_with_population.csv'
    df_2040 = predictor.predict_2040_populations(input_file)
    
    # Save results
    output_file = 'datasets/cities_population_2040.csv'
    df_2040.to_csv(output_file, index=False)
    print(f"\n💾 2040 predictions saved to: {output_file}")
    
    # Save key features for ML - Infrastructure Prediction Features
    feature_columns = [
        # Identifiers
        'city_name', 'country_name', 'region',
        
        # Basic Population Features
        'estimated_population', 'population_2040_predicted',
        'population_growth_2024_2040', 'population_growth_rate_annual',
        'population_density_2040', 'density_category_2040',
        
        # New Infrastructure Prediction Features
        'estimated_school_age_population', 'estimated_school_age_current',
        'healthcare_demand_factor', 'current_hospitals_per_1000', 'current_schools_per_1000',
        'current_infrastructure_deficit', 'urban_density_pressure',
        'infrastructure_capacity_ratio', 'land_scarcity_factor',
        'economic_infrastructure_capacity', 'investment_priority_score',
        'hospital_deficit_vs_region', 'school_deficit_vs_region',
        'strain_weight', 'infrastructure_priority',
        
        # Target Variables (what we want to predict)
        'hospitals_needed_2040', 'schools_needed_2040',
        'additional_hospitals_2024_2040', 'additional_schools_2024_2040'
    ]
    
    ml_features_file = 'datasets/cities_2040_ml_features.csv'
    df_2040[feature_columns].to_csv(ml_features_file, index=False)
    print(f"💾 2040 ML features saved to: {ml_features_file}")
    
    print(f"\n🎯 READY FOR 2040 ANALYSIS!")
    print(f"   • Full dataset: {output_file}")
    print(f"   • ML features: {ml_features_file}")
    print(f"   • Visualization: population_predictions_2040.png")
    
    return df_2040

if __name__ == "__main__":
    df_2040 = main()
