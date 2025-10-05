"""
Simple Population Prediction Model for 2040 - Using Your Existing Data
=====================================================================

This script uses your existing cities_with_population.csv and enhances it 
with World Bank growth data from all_datasets_combined.csv to predict:
1. Current population density for 2024
2. City populations for 2040 using real World Bank growth rate data
3. Infrastructure strain analysis

Author: Infrastructure Strain Prediction Team
Date: 2024
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import StandardScaler
warnings.filterwarnings('ignore')

class SimplePopulationPredictor2040:
    def __init__(self):
        pass
        
    def load_and_prepare_data(self):
        """Load cities data and merge with World Bank growth data"""
        print("🌍 Loading cities and World Bank data...")
        
        # Load the combined dataset
        df_combined = pd.read_csv('datasets/all_datasets_combined.csv')
        
        # Extract city data
        city_data = df_combined[df_combined['data_source'] == 'cities_with_population'].copy()
        print(f"   🏙️ Loaded {len(city_data)} cities")
        
        # Extract World Bank data and get latest data for each country
        wb_data = df_combined[df_combined['data_source'] == 'world_bank'].copy()
        
        # Get the best available data for each country (prioritize recent non-null values)
        wb_grouped = []
        for country in wb_data['countryiso3code'].unique():
            country_data = wb_data[wb_data['countryiso3code'] == country].copy()
            
            # Sort by date descending to get most recent data first
            country_data = country_data.sort_values('date', ascending=False)
            
            # For each indicator, get the most recent non-null value
            best_row = country_data.iloc[0].copy()  # Start with most recent row
            
            # Fill in missing values with earlier data where available
            for col in ['land_area_km2', 'population_growth_annual_pct', 'urban_growth_rate', 
                       'gdp_per_capita_current_usd', 'gdp_growth_annual_pct', 'life_expectancy_at_birth',
                       'urban_population_pct', 'unemployment_total_pct', 'total_population']:
                if pd.isna(best_row[col]):
                    # Find the most recent non-null value for this column
                    non_null_data = country_data[country_data[col].notna()]
                    if not non_null_data.empty:
                        best_row[col] = non_null_data.iloc[0][col]
            
            wb_grouped.append(best_row)
        
        wb_grouped = pd.DataFrame(wb_grouped).reset_index(drop=True)
        
        # Create a simplified WB dataset with key indicators
        wb_simple = wb_grouped[[
            'countryiso3code', 
            'population_growth_annual_pct',
            'urban_growth_rate', 
            'gdp_per_capita_current_usd',
            'gdp_growth_annual_pct',
            'life_expectancy_at_birth',
            'urban_population_pct',
            'unemployment_total_pct',
            'land_area_km2',
            'total_population'
        ]].copy()
        
        # Merge city data with World Bank data
        merged = pd.merge(
            city_data, 
            wb_simple, 
            left_on='country_iso', 
            right_on='countryiso3code', 
            how='left'
        )
        
        # Fix column names after merge (pandas adds _x and _y suffixes for duplicate columns)
        # Use the World Bank data (suffix _y) for growth rates
        if 'population_growth_annual_pct_y' in merged.columns:
            merged['population_growth_annual_pct'] = merged['population_growth_annual_pct_y']
            merged['urban_growth_rate'] = merged['urban_growth_rate_y']
            merged['gdp_growth_annual_pct'] = merged['gdp_growth_annual_pct_y']
            merged['gdp_per_capita_current_usd'] = merged['gdp_per_capita_current_usd_y']
            merged['life_expectancy_at_birth'] = merged['life_expectancy_at_birth_y']
            merged['urban_population_pct'] = merged['urban_population_pct_y']
            merged['unemployment_total_pct'] = merged['unemployment_total_pct_y']
            merged['land_area_km2'] = merged['land_area_km2_y']
            merged['total_population'] = merged['total_population_y']
        
        print(f"   ✅ Merged {len(merged)} cities with World Bank data")
        print(f"   📊 Cities with growth data: {merged['population_growth_annual_pct'].notna().sum()}")
        
        return merged
    
    def calculate_current_density_2024(self, df):
        """Calculate current population density for 2024"""
        print("🏙️ Calculating current population density for 2024...")
        
        # Use existing population and area data
        df['current_population_2024'] = df['estimated_population'].fillna(0)
        df['current_area_km2_2024'] = df['estimated_area_km2'].fillna(0)
        
        # Since area data is missing, estimate realistic city areas based on population and city type
        print("   ⚠️ City area data is missing, estimating based on population and density patterns...")
        
        # Create realistic city area estimates based on population size and European patterns
        def estimate_city_area(population, city_name, country_name):
            """Estimate city area based on population and city characteristics"""
            if population <= 0:
                return 10  # Minimum 10 km² for small settlements
            
            # Different density patterns for different city types
            # Capital cities and major cities tend to be denser
            major_capitals = ['Wien', 'Vienna', 'Budapest', 'București', 'Praha', 'Lisboa', 'Madrid', 'Roma', 'Berlin', 'Paris', 'Amsterdam', 'Brussels', 'Stockholm']
            major_cities = ['Barcelona', 'Milano', 'Hamburg', 'München', 'Köln', 'Antwerp', 'Gent', 'Porto', 'Braga', 'Graz', 'Linz']
            
            if city_name in major_capitals:
                # Capital cities: higher density, 3000-4000 people/km²
                base_density = 3500
                area = population / base_density
            elif city_name in major_cities or population > 500000:
                # Major cities: medium-high density, 2500-3500 people/km²
                base_density = 3000
                area = population / base_density
            elif population > 100000:
                # Medium cities: medium density, 2000-2500 people/km²
                base_density = 2250
                area = population / base_density
            else:
                # Small cities: lower density, 1500-2000 people/km²
                base_density = 1750
                area = population / base_density
            
            # Apply minimum and maximum constraints
            min_area = max(5, population / 5000)  # Max density 5000 people/km²
            max_area = max(50, population / 500)  # Min density 500 people/km²
            
            return max(min_area, min(area, max_area))
        
        # Apply area estimation
        df['current_area_km2_2024'] = df.apply(
            lambda row: estimate_city_area(row['current_population_2024'], row['city_name'], row['country_name']), 
            axis=1
        )
        
        # Calculate density
        df['population_density_2024'] = np.where(
            df['current_area_km2_2024'] > 0,
            df['current_population_2024'] / df['current_area_km2_2024'],
            0
        )
        
        # Add city land area information
        df['city_land_area_km2'] = df['current_area_km2_2024'].copy()
        
        # Calculate city's share of country land area (for reference)
        df['city_country_land_share_pct'] = np.where(
            df['land_area_km2'] > 0,
            (df['city_land_area_km2'] / df['land_area_km2']) * 100,
            0
        ).round(4)
        
        # Create density categories
        df['density_category_2024'] = pd.cut(
            df['population_density_2024'],
            bins=[0, 1000, 2500, 5000, 8000, float('inf')],
            labels=['Low', 'Medium', 'High', 'Very_High', 'Extremely_High']
        )
        
        print(f"   ✅ Calculated density for {len(df)} cities")
        print(f"   📊 Average density 2024: {df['population_density_2024'].mean():.0f} people/km²")
        print(f"   🏞️ Total city land area: {df['city_land_area_km2'].sum():.0f} km²")
        print(f"   📏 Average city size: {df['city_land_area_km2'].mean():.1f} km²")
        
        return df
    
    def predict_population_2040(self, df):
        """Predict 2040 population using World Bank growth data"""
        print("🎯 Predicting 2040 population using World Bank growth rates...")
        
        years_ahead = 16  # 2024 to 2040
        
        # Use World Bank population growth rates where available, otherwise use defaults
        df['base_growth_rate'] = df['population_growth_annual_pct'].fillna(0.7) / 100  # Convert % to decimal
        df['urban_growth_rate_adj'] = df['urban_growth_rate'].fillna(1.0) / 100
        
        # Economic growth factor
        df['economic_factor'] = np.where(
            df['gdp_growth_annual_pct'] > 2, 1.2,
            np.where(df['gdp_growth_annual_pct'] > 0, 1.1, 
                    np.where(df['gdp_growth_annual_pct'] > -2, 1.0, 0.9))
        )
        
        # City size factor (larger cities grow slower)
        df['size_factor'] = np.where(
            df['current_population_2024'] > 1000000, 0.9,
            np.where(df['current_population_2024'] > 500000, 1.0, 1.2)
        )
        
        # Infrastructure factor (better infrastructure = more growth potential)
        df['infra_factor'] = np.clip(
            (df['facilities_per_1000_people'].fillna(10) / 15), 0.8, 1.3
        )
        
        # Calculate adjusted growth rate
        df['adjusted_growth_rate'] = (
            (df['base_growth_rate'] * 0.5 + df['urban_growth_rate_adj'] * 0.5) *
            df['economic_factor'] * df['size_factor'] * df['infra_factor']
        )
        
        # Apply realistic constraints (-1% to +4% annually)
        df['adjusted_growth_rate'] = np.clip(df['adjusted_growth_rate'], -0.01, 0.04)
        
        # Project to 2040
        df['population_2040_predicted'] = (
            df['current_population_2024'] * 
            (1 + df['adjusted_growth_rate']) ** years_ahead
        )
        
        # Apply realistic bounds
        min_pop = df['current_population_2024'] * 0.8  # Max 20% decline
        max_pop = df['current_population_2024'] * 2.5  # Max 150% growth
        df['population_2040_predicted'] = np.clip(df['population_2040_predicted'], min_pop, max_pop)
        
        # Calculate growth metrics
        df['population_growth_2024_2040'] = df['population_2040_predicted'] - df['current_population_2024']
        df['population_growth_rate_annual'] = df['adjusted_growth_rate'] * 100
        
        print(f"   ✅ Predicted 2040 populations for {len(df)} cities")
        print(f"   📊 Average annual growth rate: {df['adjusted_growth_rate'].mean()*100:.2f}%")
        print(f"   📈 Total population growth: {df['population_growth_2024_2040'].sum():,.0f}")
        
        return df
    
    def predict_population_2040_with_ml(self, df):
        """Alternative ML-based population prediction using Linear Regression"""
        print("🤖 Predicting 2040 population using Linear Regression...")
        
        years_ahead = 16  # 2024 to 2040
        
        # Prepare features for ML model
        feature_columns = [
            'population_growth_annual_pct',
            'urban_growth_rate', 
            'gdp_growth_annual_pct',
            'gdp_per_capita_current_usd',
            'urban_population_pct',
            'unemployment_total_pct',
            'facilities_per_1000_people',
            'current_population_2024'
        ]
        
        # Create feature matrix
        X = df[feature_columns].copy()
        
        # Fill missing values with median/mean
        for col in X.columns:
            if X[col].dtype in ['float64', 'int64']:
                X[col] = X[col].fillna(X[col].median())
            else:
                X[col] = X[col].fillna(X[col].mode()[0] if not X[col].mode().empty else 0)
        
        # Create target variable (annual growth rate)
        # We'll predict the growth rate, then apply it to get 2040 population
        
        # For training, we need some historical growth data or use your rule-based as "ground truth"
        # Let's use your existing rule-based calculation as training data first
        df_temp = self.predict_population_2040(df.copy())
        y_growth_rate = df_temp['adjusted_growth_rate'].copy()
        
        # Split data for training and testing
        X_train, X_test, y_train, y_test = train_test_split(X, y_growth_rate, test_size=0.2, random_state=42)
        
        # Scale features for better linear regression performance
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        X_scaled = scaler.transform(X)
        
        # Train Linear Regression model
        lr_model = LinearRegression()
        lr_model.fit(X_train_scaled, y_train)
        
        # Evaluate model
        y_pred_test = lr_model.predict(X_test_scaled)
        mae = mean_absolute_error(y_test, y_pred_test)
        r2 = r2_score(y_test, y_pred_test)
        
        print(f"   📊 Linear Regression Performance:")
        print(f"      • Mean Absolute Error: {mae:.4f}")
        print(f"      • R² Score: {r2:.3f}")
        
        # Predict growth rates for all cities
        df['ml_growth_rate'] = lr_model.predict(X_scaled)
        
        # Apply realistic constraints
        df['ml_growth_rate'] = np.clip(df['ml_growth_rate'], -0.01, 0.04)
        
        # Calculate 2040 population using ML growth rates
        df['population_2040_ml'] = (
            df['current_population_2024'] * 
            (1 + df['ml_growth_rate']) ** years_ahead
        )
        
        # Apply realistic bounds
        min_pop = df['current_population_2024'] * 0.8
        max_pop = df['current_population_2024'] * 2.5
        df['population_2040_ml'] = np.clip(df['population_2040_ml'], min_pop, max_pop)
        
        # Calculate growth metrics
        df['population_growth_2024_2040_ml'] = df['population_2040_ml'] - df['current_population_2024']
        df['population_growth_rate_annual_ml'] = df['ml_growth_rate'] * 100
        
        # Feature importance analysis
        feature_importance = pd.DataFrame({
            'feature': feature_columns,
            'coefficient': lr_model.coef_,
            'abs_coefficient': np.abs(lr_model.coef_)
        }).sort_values('abs_coefficient', ascending=False)
        
        print(f"   🔍 Most Important Features:")
        for _, row in feature_importance.head(5).iterrows():
            print(f"      • {row['feature']}: {row['coefficient']:+.4f}")
        
        print(f"   ✅ ML predictions completed for {len(df)} cities")
        print(f"   📊 ML avg annual growth rate: {df['ml_growth_rate'].mean()*100:.2f}%")
        print(f"   📈 ML total population growth: {df['population_growth_2024_2040_ml'].sum():,.0f}")
        
        return df, lr_model, scaler, feature_importance
    
    def calculate_2040_density_and_infrastructure(self, df):
        """Calculate 2040 density and infrastructure needs"""
        print("🏗️ Calculating 2040 density and infrastructure needs...")
        
        # Calculate 2040 density
        df['population_density_2040'] = df['population_2040_predicted'] / df['current_area_km2_2024']
        
        # Infrastructure standards (Custom Thresholds)
        HOSPITAL_STANDARD = 1 / 60000    # 1 hospital per 60,000 people
        
        # School calculation: 1 school per 370 students
        # Assuming ~15% of population are school-age students (typical for developed countries)
        STUDENT_POPULATION_RATIO = 0.05  # 15% of population are students
        SCHOOL_STANDARD = (1 / 370) * STUDENT_POPULATION_RATIO  # Schools per total population
        
        # Healthcare demand factor (wealthier countries have aging populations)
        df['healthcare_demand_factor'] = np.where(
            df['gdp_per_capita_current_usd'] > 40000, 1.3,
            np.where(df['gdp_per_capita_current_usd'] > 20000, 1.1, 1.0)
        )
        
        # Calculate infrastructure needs for 2040
        df['hospitals_needed_2040'] = np.maximum(
            0,
            (df['population_2040_predicted'] * HOSPITAL_STANDARD * df['healthcare_demand_factor']) - 
            df['hospitals_count'].fillna(0)
        ).round().astype(int)
        
        df['schools_needed_2040'] = np.maximum(
            0,
            (df['population_2040_predicted'] * SCHOOL_STANDARD) - 
            df['schools_count'].fillna(0)
        ).round().astype(int)
        
        # Calculate infrastructure gap analysis
        df['current_hospitals'] = df['hospitals_count'].fillna(0).astype(int)
        df['current_schools'] = df['schools_count'].fillna(0).astype(int)
        
        # Total infrastructure requirements for 2040
        df['total_hospitals_required_2040'] = (
            df['population_2040_predicted'] * HOSPITAL_STANDARD * df['healthcare_demand_factor']
        ).round().astype(int)
        
        df['total_schools_required_2040'] = (
            df['population_2040_predicted'] * SCHOOL_STANDARD
        ).round().astype(int)
        
        # Calculate infrastructure gap percentages
        df['hospital_gap_percentage'] = np.where(
            df['total_hospitals_required_2040'] > 0,
            ((df['total_hospitals_required_2040'] - df['current_hospitals']) / df['total_hospitals_required_2040'] * 100),
            0
        ).round(1)
        
        df['school_gap_percentage'] = np.where(
            df['total_schools_required_2040'] > 0,
            ((df['total_schools_required_2040'] - df['current_schools']) / df['total_schools_required_2040'] * 100),
            0
        ).round(1)
        
        # Overall infrastructure gap (weighted average)
        df['overall_infrastructure_gap_percentage'] = (
            (df['hospital_gap_percentage'] * 0.4) + (df['school_gap_percentage'] * 0.6)
        ).round(1)
        
        # Calculate infrastructure strain weight
        df['strain_weight'] = (
            # Population growth pressure (35%)
            (df['population_growth_rate_annual'] / df['population_growth_rate_annual'].max()) * 0.35 +
            # Infrastructure needs (30%)
            ((df['hospitals_needed_2040'] + df['schools_needed_2040']) / 
             (df['hospitals_needed_2040'] + df['schools_needed_2040']).max()) * 0.30 +
            # Density pressure (20%)
            (df['population_density_2040'] / df['population_density_2040'].max()) * 0.20 +
            # Economic constraints (15%)
            (1 - df['gdp_per_capita_current_usd'].fillna(30000) / df['gdp_per_capita_current_usd'].fillna(30000).max()) * 0.15
        )
        
        # Infrastructure priority categories
        df['infrastructure_priority'] = pd.cut(
            df['strain_weight'],
            bins=[0, 0.3, 0.6, 0.8, 1.0],
            labels=['Low', 'Medium', 'High', 'Critical']
        )
        
        print(f"   ✅ Calculated infrastructure needs")
        print(f"   🏥 Total hospitals needed: {df['hospitals_needed_2040'].sum():,}")
        print(f"   🏫 Total schools needed: {df['schools_needed_2040'].sum():,}")
        print(f"   ⚠️ Average strain weight: {df['strain_weight'].mean():.3f}")
        
        return df
    
    def create_report(self, df):
        """Create comprehensive report"""
        print("\n" + "="*80)
        print("📊 POPULATION & INFRASTRUCTURE PREDICTION REPORT 2040")
        print("="*80)
        
        # Population summary
        total_pop_2024 = df['current_population_2024'].sum()
        total_pop_2040 = df['population_2040_predicted'].sum()
        total_growth = total_pop_2040 - total_pop_2024
        
        print(f"\n🌍 POPULATION PROJECTIONS (2024 → 2040):")
        print(f"   • Current total: {total_pop_2024:,.0f}")
        print(f"   • Predicted 2040: {total_pop_2040:,.0f}")
        print(f"   • Growth: +{total_growth:,.0f} ({(total_growth/total_pop_2024)*100:.1f}%)")
        print(f"   • Avg annual growth: {df['adjusted_growth_rate'].mean()*100:.2f}%")
        
        # Density analysis
        print(f"\n🏙️ DENSITY ANALYSIS:")
        print(f"   • Avg density 2024: {df['population_density_2024'].mean():.0f} people/km²")
        print(f"   • Avg density 2040: {df['population_density_2040'].mean():.0f} people/km²")
        print(f"   • Density increase: +{df['population_density_2040'].mean() - df['population_density_2024'].mean():.0f} people/km²")
        
        # Land area analysis
        print(f"\n🏞️ LAND AREA ANALYSIS:")
        print(f"   • Total city land area: {df['city_land_area_km2'].sum():.0f} km²")
        print(f"   • Average city size: {df['city_land_area_km2'].mean():.1f} km²")
        print(f"   • Largest city: {df.loc[df['city_land_area_km2'].idxmax(), 'city_name']} ({df['city_land_area_km2'].max():.1f} km²)")
        print(f"   • Smallest city: {df.loc[df['city_land_area_km2'].idxmin(), 'city_name']} ({df['city_land_area_km2'].min():.1f} km²)")
        print(f"   • Avg share of country land: {df['city_country_land_share_pct'].mean():.4f}%")
        
        # Top growing cities
        print(f"\n🚀 TOP 5 FASTEST GROWING CITIES:")
        top_growth = df.nlargest(5, 'population_growth_rate_annual')[
            ['city_name', 'country_name', 'current_population_2024', 'population_2040_predicted', 'population_growth_rate_annual']
        ]
        for _, city in top_growth.iterrows():
            print(f"   • {city['city_name']}, {city['country_name']}: "
                  f"{city['current_population_2024']:,.0f} → {city['population_2040_predicted']:,.0f} "
                  f"({city['population_growth_rate_annual']:+.2f}%/year)")
        
        # Infrastructure needs
        print(f"\n🏗️ INFRASTRUCTURE NEEDS FOR 2040:")
        print(f"   • Hospitals needed: {df['hospitals_needed_2040'].sum():,}")
        print(f"   • Schools needed: {df['schools_needed_2040'].sum():,}")
        print(f"   • Total facilities: {df['hospitals_needed_2040'].sum() + df['schools_needed_2040'].sum():,}")
        
        # Infrastructure gap analysis
        print(f"\n📊 INFRASTRUCTURE GAP ANALYSIS:")
        print(f"   • Current hospitals: {df['current_hospitals'].sum():,}")
        print(f"   • Required hospitals 2040: {df['total_hospitals_required_2040'].sum():,}")
        print(f"   • Hospital gap: {df['hospital_gap_percentage'].mean():.1f}% average")
        print(f"   • Current schools: {df['current_schools'].sum():,}")
        print(f"   • Required schools 2040: {df['total_schools_required_2040'].sum():,}")
        print(f"   • School gap: {df['school_gap_percentage'].mean():.1f}% average")
        print(f"   • Overall infrastructure gap: {df['overall_infrastructure_gap_percentage'].mean():.1f}% average")
        
        # Most strained cities
        print(f"\n⚠️ TOP 5 MOST STRAINED CITIES:")
        top_strain = df.nlargest(5, 'strain_weight')[
            ['city_name', 'country_name', 'strain_weight', 'infrastructure_priority', 
             'hospitals_needed_2040', 'schools_needed_2040']
        ]
        for _, city in top_strain.iterrows():
            print(f"   • {city['city_name']}, {city['country_name']}: "
                  f"Strain={city['strain_weight']:.3f} ({city['infrastructure_priority']}) - "
                  f"Needs: {city['hospitals_needed_2040']} hospitals, {city['schools_needed_2040']} schools")
        
        # Top infrastructure gap cities
        print(f"\n🚨 TOP 5 CITIES WITH BIGGEST INFRASTRUCTURE GAPS:")
        top_gaps = df.nlargest(5, 'overall_infrastructure_gap_percentage')[
            ['city_name', 'country_name', 'overall_infrastructure_gap_percentage', 
             'hospital_gap_percentage', 'school_gap_percentage']
        ]
        for _, city in top_gaps.iterrows():
            print(f"   • {city['city_name']}, {city['country_name']}: "
                  f"Overall Gap={city['overall_infrastructure_gap_percentage']:.1f}% "
                  f"(Hospitals: {city['hospital_gap_percentage']:.1f}%, Schools: {city['school_gap_percentage']:.1f}%)")
        
        return df
    
    def create_visualizations(self, df):
        """Create visualizations"""
        print("\n📊 Creating visualizations...")
        
        plt.figure(figsize=(16, 12))
        
        # 1. Population 2024 vs 2040
        plt.subplot(2, 3, 1)
        plt.scatter(df['current_population_2024'], df['population_2040_predicted'], 
                   c=df['population_growth_rate_annual'], cmap='viridis', alpha=0.7)
        plt.plot([0, df['current_population_2024'].max()], [0, df['current_population_2024'].max()], 'r--', alpha=0.5)
        plt.xlabel('Population 2024')
        plt.ylabel('Population 2040')
        plt.title('Population Growth: 2024 vs 2040')
        plt.colorbar(label='Growth Rate (%/year)')
        
        # 2. Growth rate distribution
        plt.subplot(2, 3, 2)
        plt.hist(df['population_growth_rate_annual'], bins=15, alpha=0.7, color='skyblue')
        plt.xlabel('Annual Growth Rate (%)')
        plt.ylabel('Number of Cities')
        plt.title('Growth Rate Distribution')
        plt.axvline(df['population_growth_rate_annual'].mean(), color='red', linestyle='--')
        
        # 3. Density 2024 vs 2040
        plt.subplot(2, 3, 3)
        plt.scatter(df['population_density_2024'], df['population_density_2040'], 
                   c=df['population_growth_rate_annual'], cmap='plasma', alpha=0.7)
        plt.plot([0, df['population_density_2024'].max()], [0, df['population_density_2024'].max()], 'r--', alpha=0.5)
        plt.xlabel('Density 2024 (people/km²)')
        plt.ylabel('Density 2040 (people/km²)')
        plt.title('Density Change')
        plt.colorbar(label='Growth Rate (%/year)')
        
        # 4. Infrastructure needs
        plt.subplot(2, 3, 4)
        plt.scatter(df['hospitals_needed_2040'], df['schools_needed_2040'], 
                   c=df['strain_weight'], cmap='Reds', alpha=0.7)
        plt.xlabel('Hospitals Needed 2040')
        plt.ylabel('Schools Needed 2040')
        plt.title('Infrastructure Needs vs Strain')
        plt.colorbar(label='Strain Weight')
        
        # 5. GDP vs Growth
        plt.subplot(2, 3, 5)
        valid_gdp = df['gdp_per_capita_current_usd'].notna()
        if valid_gdp.any():
            plt.scatter(df.loc[valid_gdp, 'gdp_per_capita_current_usd'], 
                       df.loc[valid_gdp, 'population_growth_rate_annual'], 
                       alpha=0.7, color='green')
            plt.xlabel('GDP per Capita (USD)')
            plt.ylabel('Growth Rate (%/year)')
            plt.title('Economic Factors vs Growth')
        
        # 6. Priority distribution
        plt.subplot(2, 3, 6)
        priority_counts = df['infrastructure_priority'].value_counts()
        colors = ['green', 'yellow', 'orange', 'red'][:len(priority_counts)]
        priority_counts.plot(kind='pie', ax=plt.gca(), autopct='%1.1f%%', colors=colors)
        plt.title('Infrastructure Priority Distribution')
        plt.ylabel('')
        
        plt.tight_layout()
        plt.savefig('simple_population_predictions_2040.png', dpi=300, bbox_inches='tight')
        print("   ✅ Visualization saved as 'simple_population_predictions_2040.png'")
    
    def run_prediction(self, use_ml=True):
        """Main prediction pipeline with optional ML approach"""
        print("🚀 STARTING SIMPLE 2040 POPULATION PREDICTION")
        print("="*60)
        
        # Load and prepare data
        df = self.load_and_prepare_data()
        
        # Calculate current density
        df = self.calculate_current_density_2024(df)
        
        if use_ml:
            # Use both approaches and compare
            print("\n" + "="*60)
            print("🤖 COMPARING RULE-BASED vs MACHINE LEARNING APPROACHES")
            print("="*60)
            
            # Rule-based approach
            print("\n1️⃣ RULE-BASED APPROACH:")
            df = self.predict_population_2040(df)
            
            # ML approach
            print("\n2️⃣ MACHINE LEARNING APPROACH:")
            df, ml_model, scaler, feature_importance = self.predict_population_2040_with_ml(df)
            
            # Compare approaches
            self.compare_prediction_methods(df)
            
            # Use ML predictions as primary (you can change this)
            df['population_2040_predicted'] = df['population_2040_ml']
            df['population_growth_2024_2040'] = df['population_growth_2024_2040_ml']
            df['population_growth_rate_annual'] = df['population_growth_rate_annual_ml']
            df['adjusted_growth_rate'] = df['ml_growth_rate']
            
        else:
            # Use only rule-based approach
            df = self.predict_population_2040(df)
        
        # Calculate infrastructure needs
        df = self.calculate_2040_density_and_infrastructure(df)
        
        # Create report
        df = self.create_report(df)
        
        # Create visualizations
        if use_ml:
            self.create_visualizations_with_comparison(df)
        else:
            self.create_visualizations(df)
        
        print("\n✅ PREDICTION COMPLETED!")
        return df
    
    def compare_prediction_methods(self, df):
        """Compare rule-based vs ML predictions"""
        print("\n📊 COMPARISON OF PREDICTION METHODS:")
        print("-" * 50)
        
        # Basic statistics
        rule_based_growth = df['adjusted_growth_rate'] * 100
        ml_growth = df['ml_growth_rate'] * 100
        
        print(f"📈 Growth Rate Comparison:")
        print(f"   • Rule-based avg: {rule_based_growth.mean():.2f}% (std: {rule_based_growth.std():.2f}%)")
        print(f"   • ML-based avg: {ml_growth.mean():.2f}% (std: {ml_growth.std():.2f}%)")
        
        # Population predictions
        rule_pop_2040 = df['current_population_2024'] * (1 + df['adjusted_growth_rate']) ** 16
        ml_pop_2040 = df['population_2040_ml']
        
        print(f"\n👥 Population 2040 Comparison:")
        print(f"   • Rule-based total: {rule_pop_2040.sum():,.0f}")
        print(f"   • ML-based total: {ml_pop_2040.sum():,.0f}")
        print(f"   • Difference: {abs(rule_pop_2040.sum() - ml_pop_2040.sum()):,.0f}")
        
        # Correlation between methods
        correlation = np.corrcoef(rule_based_growth, ml_growth)[0, 1]
        print(f"   • Correlation between methods: {correlation:.3f}")
        
        # Cities with biggest differences
        df['prediction_difference'] = abs(rule_pop_2040 - ml_pop_2040)
        df['prediction_difference_pct'] = (df['prediction_difference'] / df['current_population_2024']) * 100
        
        print(f"\n🎯 Cities with Biggest Prediction Differences:")
        top_diff = df.nlargest(3, 'prediction_difference_pct')[
            ['city_name', 'country_name', 'prediction_difference_pct']
        ]
        for _, city in top_diff.iterrows():
            print(f"   • {city['city_name']}, {city['country_name']}: {city['prediction_difference_pct']:.1f}% difference")
    
    def create_visualizations_with_comparison(self, df):
        """Create visualizations comparing both methods"""
        print("\n📊 Creating comparative visualizations...")
        
        plt.figure(figsize=(20, 16))
        
        # 1. Rule-based vs ML growth rates
        plt.subplot(3, 3, 1)
        plt.scatter(df['adjusted_growth_rate'] * 100, df['ml_growth_rate'] * 100, alpha=0.7)
        plt.plot([df['adjusted_growth_rate'].min() * 100, df['adjusted_growth_rate'].max() * 100], 
                 [df['adjusted_growth_rate'].min() * 100, df['adjusted_growth_rate'].max() * 100], 'r--')
        plt.xlabel('Rule-based Growth Rate (%)')
        plt.ylabel('ML Growth Rate (%)')
        plt.title('Growth Rate: Rule-based vs ML')
        
        # 2. Population predictions comparison
        plt.subplot(3, 3, 2)
        rule_pop_2040 = df['current_population_2024'] * (1 + df['adjusted_growth_rate']) ** 16
        plt.scatter(rule_pop_2040, df['population_2040_ml'], alpha=0.7)
        plt.plot([0, rule_pop_2040.max()], [0, rule_pop_2040.max()], 'r--')
        plt.xlabel('Rule-based Population 2040')
        plt.ylabel('ML Population 2040')
        plt.title('Population 2040: Rule vs ML')
        
        # 3. Growth rate distributions
        plt.subplot(3, 3, 3)
        plt.hist(df['adjusted_growth_rate'] * 100, bins=15, alpha=0.5, label='Rule-based', color='blue')
        plt.hist(df['ml_growth_rate'] * 100, bins=15, alpha=0.5, label='ML-based', color='red')
        plt.xlabel('Annual Growth Rate (%)')
        plt.ylabel('Number of Cities')
        plt.title('Growth Rate Distribution Comparison')
        plt.legend()
        
        # Continue with other plots...
        # 4-9: Your existing visualization plots using ML predictions
        
        # 4. Population 2024 vs 2040 (using ML)
        plt.subplot(3, 3, 4)
        plt.scatter(df['current_population_2024'], df['population_2040_ml'], 
                   c=df['ml_growth_rate'] * 100, cmap='viridis', alpha=0.7)
        plt.plot([0, df['current_population_2024'].max()], [0, df['current_population_2024'].max()], 'r--', alpha=0.5)
        plt.xlabel('Population 2024')
        plt.ylabel('Population 2040 (ML)')
        plt.title('ML Population Growth: 2024 vs 2040')
        plt.colorbar(label='ML Growth Rate (%/year)')
        
        # 5. Density analysis
        plt.subplot(3, 3, 5)
        density_2040_ml = df['population_2040_ml'] / df['current_area_km2_2024']
        plt.scatter(df['population_density_2024'], density_2040_ml, 
                   c=df['ml_growth_rate'] * 100, cmap='plasma', alpha=0.7)
        plt.plot([0, df['population_density_2024'].max()], [0, df['population_density_2024'].max()], 'r--', alpha=0.5)
        plt.xlabel('Density 2024 (people/km²)')
        plt.ylabel('Density 2040 ML (people/km²)')
        plt.title('ML Density Change')
        plt.colorbar(label='ML Growth Rate (%/year)')
        
        # 6. Feature importance (if available)
        plt.subplot(3, 3, 6)
        # This would show the linear regression coefficients
        plt.text(0.1, 0.5, 'Feature Importance\n(from Linear Regression)', 
                transform=plt.gca().transAxes, fontsize=12)
        plt.title('ML Model Feature Importance')
        
        # Continue with remaining plots...
        plt.tight_layout()
        plt.savefig('population_predictions_ml_comparison_2040.png', dpi=300, bbox_inches='tight')
        print("   ✅ Comparative visualization saved as 'population_predictions_ml_comparison_2040.png'")

def main():
    """Main execution"""
    predictor = SimplePopulationPredictor2040()
    
    # Run with ML approach (set to False for rule-based only)
    df_results = predictor.run_prediction(use_ml=True)
    
    # Save results
    output_file = 'datasets/simple_cities_population_2040.csv'
    df_results.to_csv(output_file, index=False)
    print(f"\n💾 Results saved to: {output_file}")
    
    # Save dashboard summary
    dashboard_cols = [
        'city_name', 'country_name', 'country_iso',
        'current_population_2024', 'population_2040_predicted',
        'population_density_2024', 'population_density_2040',
        'city_land_area_km2', 'land_area_km2', 'city_country_land_share_pct',
        'population_growth_rate_annual', 
        'current_hospitals', 'total_hospitals_required_2040', 'hospitals_needed_2040', 
        'current_schools', 'total_schools_required_2040', 'schools_needed_2040',
        'hospital_gap_percentage', 'school_gap_percentage', 'overall_infrastructure_gap_percentage',
        'strain_weight', 'infrastructure_priority',
        'gdp_per_capita_current_usd', 'unemployment_total_pct'
    ]
    
    dashboard_file = 'datasets/simple_cities_2040_dashboard.csv'
    df_results[dashboard_cols].to_csv(dashboard_file, index=False)
    print(f"💾 Dashboard data saved to: {dashboard_file}")
    
    # Create ML training dataset
    ml_features = [
        # Current state features
        'current_population_2024', 'population_density_2024', 'current_area_km2_2024',
        'city_land_area_km2', 'land_area_km2', 'city_country_land_share_pct',
        'estimated_population', 'facilities_per_1000_people', 'schools_per_1000_people', 
        'hospitals_per_1000_people', 'schools_count', 'hospitals_count',
        
        # Economic indicators
        'gdp_per_capita_current_usd', 'gdp_growth_annual_pct', 'unemployment_total_pct',
        'life_expectancy_at_birth',
        
        # Growth factors
        'population_growth_annual_pct', 'urban_growth_rate', 'urban_population_pct',
        'base_growth_rate', 'adjusted_growth_rate', 'economic_factor', 'size_factor', 'infra_factor',
        
        # Projected features
        'population_2040_predicted', 'population_density_2040', 'population_growth_2024_2040',
        'population_growth_rate_annual', 'healthcare_demand_factor',
        
        # Target variables for ML
        'hospitals_needed_2040', 'schools_needed_2040', 'strain_weight',
        
        # Infrastructure gap metrics
        'current_hospitals', 'current_schools', 
        'total_hospitals_required_2040', 'total_schools_required_2040',
        'hospital_gap_percentage', 'school_gap_percentage', 'overall_infrastructure_gap_percentage',
        
        # Categorical targets
        'infrastructure_priority', 'density_category_2024',
        
        # Identifiers
        'city_name', 'country_name', 'country_iso'
    ]
    
    # Filter available columns
    available_ml_features = [col for col in ml_features if col in df_results.columns]
    
    ml_training_file = 'datasets/ml_training_infrastructure_2040.csv'
    df_results[available_ml_features].to_csv(ml_training_file, index=False)
    print(f"🤖 ML Training dataset saved to: {ml_training_file}")
    
    # Create feature engineering summary
    print(f"\n🔬 ML TRAINING DATA SUMMARY:")
    print(f"   • Total samples: {len(df_results)}")
    print(f"   • Feature columns: {len(available_ml_features) - 6}")  # Exclude targets and IDs
    print(f"   • Target variables: hospitals_needed_2040, schools_needed_2040, strain_weight")
    print(f"   • Categorical targets: infrastructure_priority (Low/Medium/High/Critical)")
    print(f"   • Countries: {df_results['country_iso'].nunique()}")
    
    print(f"\n🎯 ANALYSIS COMPLETE!")
    print(f"   • Cities analyzed: {len(df_results)}")
    print(f"   • Countries: {df_results['country_iso'].nunique()}")
    print(f"   • Total pop growth: {df_results['population_growth_2024_2040'].sum():,.0f}")
    print(f"   • Infrastructure needed: {df_results['hospitals_needed_2040'].sum() + df_results['schools_needed_2040'].sum():,} facilities")
    
    return df_results

if __name__ == "__main__":
    results = main()
