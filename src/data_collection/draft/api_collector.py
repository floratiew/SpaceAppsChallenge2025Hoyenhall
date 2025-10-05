"""
API Configuration and Data Collection for Urban Infrastructure Strain Prediction

This module provides comprehensive API access for collecting data from multiple sources:
- World Bank Open Data API for development indicators  
- Mapbox APIs for infrastructure and geospatial data
- Global Human Settlement Layer for urban extent data
"""

import os
import requests
import pandas as pd
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
from datetime import datetime, timedelta
import json
import time
from tqdm import tqdm
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class UrbanDataCollector:
    """Main class for collecting urban planning data from multiple APIs"""
    
    def __init__(self):
        self.setup_apis()
        
    def setup_apis(self):
        """Setup API credentials and connections"""
        # API setup - currently no authentication required for World Bank API
        logger.info("API collector initialized - using public APIs")
            
    def get_world_bank_urban_data(self, countries: List[str] = None, 
                                indicators: List[str] = None) -> pd.DataFrame:
        """
        Collect urban development data from World Bank API
        
        Args:
            countries: List of country codes (ISO 3166-1 alpha-3)
            indicators: List of World Bank indicator codes
            
        Returns:
            DataFrame with urban development indicators
        """
        if indicators is None:
            indicators = [
                'SP.POP.TOTL',      # Total population
                'SP.URB.TOTL',      # Urban population
                'SP.URB.GROW',      # Urban population growth
                'NY.GDP.MKTP.CD',   # GDP current USD
                'EG.USE.ELEC.KH.PC', # Electric power consumption
                'SH.H2O.BASW.ZS',   # Access to basic drinking water
                'EN.ATM.CO2E.PC',   # CO2 emissions per capita
                'AG.LND.TOTL.K2',   # Land area
                'ER.H2O.INTR.PC'    # Renewable internal freshwater per capita
            ]
            
        base_url = "https://api.worldbank.org/v2/country"
        all_data = []
        
        for indicator in tqdm(indicators, desc="Fetching World Bank data"):
            try:
                if countries:
                    country_str = ';'.join(countries)
                else:
                    country_str = 'all'
                    
                url = f"{base_url}/{country_str}/indicator/{indicator}"
                params = {
                    'format': 'json',
                    'date': '2014:2024',  # Last 10 years
                    'per_page': 1000
                }
                
                response = requests.get(url, params=params)
                response.raise_for_status()
                
                data = response.json()
                if len(data) > 1 and data[1]:  # Check if data exists
                    df = pd.DataFrame(data[1])
                    df['indicator'] = indicator
                    all_data.append(df)
                    
                time.sleep(0.1)  # Rate limiting
                
            except Exception as e:
                logger.error(f"Error fetching {indicator}: {e}")
                
        if all_data:
            combined_df = pd.concat(all_data, ignore_index=True)
            return self._process_world_bank_data(combined_df)
        else:
            return pd.DataFrame()
    
    def _process_world_bank_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Process and clean World Bank data"""
        # Clean the value column - convert dicts to None, keep only numeric values
        def clean_value(val):
            if isinstance(val, dict):
                return None
            if pd.isna(val):
                return None
            try:
                return float(val)
            except (ValueError, TypeError):
                return None
        
        df['value'] = df['value'].apply(clean_value)
        
        # Extract country and countryiso3code from nested dictionaries if needed
        if 'country' in df.columns and isinstance(df['country'].iloc[0], dict):
            df['country'] = df['country'].apply(lambda x: x.get('value', '') if isinstance(x, dict) else x)
        if 'countryiso3code' in df.columns and pd.isna(df['countryiso3code'].iloc[0]):
            # Try to get from country dict if available
            pass
        
        # Pivot to have indicators as columns
        df_pivot = df.pivot_table(
            index=['country', 'countryiso3code', 'date'], 
            columns='indicator', 
            values='value',
            aggfunc='mean'  # In case of duplicates
        ).reset_index()
        
        # Rename columns for clarity
        column_mapping = {
            'SP.POP.TOTL': 'total_population',
            'SP.URB.TOTL': 'urban_population', 
            'SP.URB.GROW': 'urban_growth_rate',
            'NY.GDP.MKTP.CD': 'gdp_usd',
            'EG.USE.ELEC.KH.PC': 'electricity_consumption_per_capita',
            'SH.H2O.BASW.ZS': 'access_to_water_pct',
            'EN.ATM.CO2E.PC': 'co2_per_capita',
            'AG.LND.TOTL.K2': 'land_area_km2',
            'ER.H2O.INTR.PC': 'renewable_water_per_capita'
        }
        
        df_pivot.rename(columns=column_mapping, inplace=True)
        df_pivot['date'] = pd.to_numeric(df_pivot['date'])
        
        return df_pivot
    
    def get_city_level_data(self, target_cities: List[Dict] = None) -> pd.DataFrame:
        """
        Collect focused data for specific rapidly growing cities
        
        Args:
            target_cities: List of city dictionaries with 'city', 'country', 'country_code'
            
        Returns:
            DataFrame with city-focused data
        """
        if target_cities is None:
            # Focus on major EU cities with growth/infrastructure challenges
            target_cities = [
                # Western Europe
                {"city": "Paris", "country": "France", "country_code": "FRA"},
                {"city": "Berlin", "country": "Germany", "country_code": "DEU"},
                {"city": "Madrid", "country": "Spain", "country_code": "ESP"},
                {"city": "Rome", "country": "Italy", "country_code": "ITA"},
                {"city": "Amsterdam", "country": "Netherlands", "country_code": "NLD"},
                {"city": "Brussels", "country": "Belgium", "country_code": "BEL"},
                {"city": "Vienna", "country": "Austria", "country_code": "AUT"},
                {"city": "Stockholm", "country": "Sweden", "country_code": "SWE"},
                {"city": "Copenhagen", "country": "Denmark", "country_code": "DNK"},
                {"city": "Helsinki", "country": "Finland", "country_code": "FIN"},
                
                # Eastern Europe (rapid growth/urbanization)
                {"city": "Warsaw", "country": "Poland", "country_code": "POL"},
                {"city": "Prague", "country": "Czech Republic", "country_code": "CZE"},
                {"city": "Budapest", "country": "Hungary", "country_code": "HUN"},
                {"city": "Bucharest", "country": "Romania", "country_code": "ROU"},
                {"city": "Sofia", "country": "Bulgaria", "country_code": "BGR"},
                {"city": "Zagreb", "country": "Croatia", "country_code": "HRV"},
                {"city": "Vilnius", "country": "Lithuania", "country_code": "LTU"},
                {"city": "Riga", "country": "Latvia", "country_code": "LVA"},
                {"city": "Tallinn", "country": "Estonia", "country_code": "EST"},
                
                # Southern Europe
                {"city": "Athens", "country": "Greece", "country_code": "GRC"},
                {"city": "Lisbon", "country": "Portugal", "country_code": "PRT"},
                {"city": "Dublin", "country": "Ireland", "country_code": "IRL"},
                
                # Mediterranean
                {"city": "Valletta", "country": "Malta", "country_code": "MLT"},
                {"city": "Nicosia", "country": "Cyprus", "country_code": "CYP"}
            ]
        
        logger.info(f"Collecting data for {len(target_cities)} target cities")
        
        # Get country-level data for these cities' countries
        country_codes = list(set([city['country_code'] for city in target_cities]))
        country_data = self.get_world_bank_urban_data(countries=country_codes)
        
        # Enhance with city-specific information
        city_records = []
        
        for city in target_cities:
            city_country_data = country_data[
                country_data['countryiso3code'] == city['country_code']
            ].copy()
            
            if not city_country_data.empty:
                # Add city information to each country record
                city_country_data['target_city'] = city['city']
                city_country_data['city_country'] = city['country']
                
                # Get infrastructure data for this city if possible
                try:
                    infrastructure = self.get_city_infrastructure(city['city'], city['country'])
                    city_country_data['hospital_count'] = infrastructure.get('hospitals', 0)
                    city_country_data['school_count'] = infrastructure.get('schools', 0)
                    city_country_data['transport_nodes'] = infrastructure.get('transport', 0)
                except Exception as e:
                    logger.warning(f"Could not get infrastructure data for {city['city']}: {e}")
                    city_country_data['hospital_count'] = None
                    city_country_data['school_count'] = None
                    city_country_data['transport_nodes'] = None
                
                city_records.append(city_country_data)
                
        if city_records:
            city_df = pd.concat(city_records, ignore_index=True)
            
            # Calculate risk scores for each city
            city_df = self._calculate_city_risk_scores(city_df)
            
            return city_df
        else:
            return pd.DataFrame()
    
    def _calculate_city_risk_scores(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate infrastructure strain risk scores for cities"""
        df = df.copy()
        
        # Get latest data for each city
        latest_df = df.loc[df.groupby('target_city')['date'].idxmax()]
        
        # Calculate risk factors (higher = more risk)
        risk_factors = {}
        
        for _, row in latest_df.iterrows():
            city = row['target_city']
            risk_score = 0
            risk_details = {}
            
            # Urban growth rate risk (weight: 40%)
            if pd.notna(row['urban_growth_rate']):
                growth_risk = min(row['urban_growth_rate'] / 5.0, 1.0) * 40
                risk_score += growth_risk
                risk_details['growth_risk'] = growth_risk
            
            # GDP per capita risk (weight: 20%) - lower GDP = higher risk
            if pd.notna(row['gdp_usd']) and pd.notna(row['total_population']):
                gdp_per_capita = row['gdp_usd'] / row['total_population']
                gdp_risk = max(0, (10000 - gdp_per_capita) / 10000) * 20
                risk_score += gdp_risk
                risk_details['gdp_risk'] = gdp_risk
            
            # Urban population size risk (weight: 20%)
            if pd.notna(row['urban_population']):
                # Higher urban population = higher strain potential
                pop_risk = min(row['urban_population'] / 20000000, 1.0) * 20
                risk_score += pop_risk
                risk_details['population_risk'] = pop_risk
            
            # Infrastructure deficit risk (weight: 20%)
            if pd.notna(row['hospital_count']) and pd.notna(row['urban_population']):
                # Hospitals per 100k people - WHO recommends ~2.5 per 100k
                hospitals_per_100k = (row['hospital_count'] / row['urban_population']) * 100000
                infra_risk = max(0, (2.5 - hospitals_per_100k) / 2.5) * 20
                risk_score += infra_risk
                risk_details['infrastructure_risk'] = infra_risk
            
            risk_factors[city] = {
                'total_risk_score': min(risk_score, 100),
                'risk_level': self._get_risk_level(risk_score),
                **risk_details
            }
        
        # Add risk scores back to the dataframe
        for _, row in df.iterrows():
            city = row['target_city']
            if city in risk_factors:
                for key, value in risk_factors[city].items():
                    df.loc[df['target_city'] == city, key] = value
        
        return df
    
    def _get_risk_level(self, risk_score: float) -> str:
        """Convert risk score to risk level"""
        if risk_score >= 75:
            return "CRITICAL"
        elif risk_score >= 50:
            return "HIGH"
        elif risk_score >= 25:
            return "MODERATE"
        else:
            return "LOW"
    
    def get_city_infrastructure(self, city_name: str, country_name: str) -> Dict[str, int]:
        """
        Get infrastructure counts for a specific city using Mapbox or estimated data
        
        Args:
            city_name: Name of the city
            country_name: Name of the country
            
        Returns:
            Dictionary with infrastructure counts
        """
        # Try Mapbox (primary data source)
        try:
            from .mapbox_collector import MapboxInfrastructureCollector
            
            # Get estimated population for EU cities (metropolitan area populations)
            city_populations = {
                # Western Europe
                "Paris": 12400000, "Berlin": 6100000, "Madrid": 6700000, "Rome": 4300000,
                "Amsterdam": 2400000, "Brussels": 1200000, "Vienna": 1900000, "Stockholm": 2400000,
                "Copenhagen": 2100000, "Helsinki": 1500000,
                
                # Eastern Europe  
                "Warsaw": 3100000, "Prague": 2700000, "Budapest": 3300000, "Bucharest": 2200000,
                "Sofia": 1400000, "Zagreb": 1100000, "Vilnius": 700000, "Riga": 1000000,
                "Tallinn": 550000,
                
                # Southern Europe
                "Athens": 3700000, "Lisbon": 2900000, "Dublin": 1400000,
                
                # Mediterranean  
                "Valletta": 500000, "Nicosia": 400000
            }
            
            population = city_populations.get(city_name, 5000000)  # Default 5M if not found
            
            mapbox_collector = MapboxInfrastructureCollector()
            result = mapbox_collector.collect_city_infrastructure(city_name, country_name, population)
            
            if result and 'metrics' in result:
                metrics = result['metrics']
                infrastructure_counts = {
                    'hospitals': metrics.get('hospitals_count', 0),
                    'schools': metrics.get('schools_count', 0),
                    'transport': metrics.get('transport_count', 0)
                }
                
                logger.info(f"Successfully collected Mapbox infrastructure data for {city_name}")
                return infrastructure_counts
                
        except ImportError:
            logger.warning("Mapbox collector not available, using estimated data")
        except Exception as e:
            logger.warning(f"Mapbox collection failed for {city_name}: {e}")
        
        # Fallback to estimated infrastructure data
        logger.info(f"Using estimated infrastructure data for {city_name}")
        return self._get_estimated_infrastructure(city_name, country_name)
    

    
    def _get_estimated_infrastructure(self, city_name: str, country_name: str) -> Dict[str, int]:
        """
        Provide estimated infrastructure counts when OSM data is unavailable
        Based on typical urban infrastructure ratios for developing cities
        """
        # Estimated infrastructure for EU cities (approximate values based on EU standards)
        city_estimates = {
            # Western Europe (well-developed infrastructure)
            "Paris": {'hospitals': 95, 'schools': 420, 'transport': 650},
            "Berlin": {'hospitals': 85, 'schools': 380, 'transport': 480},
            "Madrid": {'hospitals': 75, 'schools': 340, 'transport': 420},
            "Rome": {'hospitals': 65, 'schools': 290, 'transport': 380},
            "Amsterdam": {'hospitals': 45, 'schools': 180, 'transport': 280},
            "Brussels": {'hospitals': 35, 'schools': 150, 'transport': 220},
            "Vienna": {'hospitals': 50, 'schools': 220, 'transport': 320},
            "Stockholm": {'hospitals': 55, 'schools': 240, 'transport': 350},
            "Copenhagen": {'hospitals': 50, 'schools': 210, 'transport': 310},
            "Helsinki": {'hospitals': 40, 'schools': 180, 'transport': 250},
            
            # Eastern Europe (developing infrastructure)
            "Warsaw": {'hospitals': 45, 'schools': 280, 'transport': 280},
            "Prague": {'hospitals': 40, 'schools': 250, 'transport': 260},
            "Budapest": {'hospitals': 50, 'schools': 290, 'transport': 300},
            "Bucharest": {'hospitals': 35, 'schools': 220, 'transport': 180},
            "Sofia": {'hospitals': 25, 'schools': 160, 'transport': 120},
            "Zagreb": {'hospitals': 22, 'schools': 140, 'transport': 110},
            "Vilnius": {'hospitals': 15, 'schools': 95, 'transport': 85},
            "Riga": {'hospitals': 18, 'schools': 110, 'transport': 95},
            "Tallinn": {'hospitals': 12, 'schools': 75, 'transport': 65},
            
            # Southern Europe
            "Athens": {'hospitals': 55, 'schools': 280, 'transport': 250},
            "Lisbon": {'hospitals': 45, 'schools': 240, 'transport': 220},
            "Dublin": {'hospitals': 28, 'schools': 160, 'transport': 180},
            
            # Mediterranean
            "Valletta": {'hospitals': 8, 'schools': 45, 'transport': 35},
            "Nicosia": {'hospitals': 6, 'schools': 38, 'transport': 28},
        }
        
        if city_name in city_estimates:
            logger.info(f"Using estimated infrastructure data for {city_name}")
            return city_estimates[city_name]
        else:
            # Default estimates for unknown cities based on development level
            logger.info(f"Using default infrastructure estimates for {city_name}")
            return {'hospitals': 25, 'schools': 100, 'transport': 40}
    


    
    def get_ghsl_urban_data(self) -> pd.DataFrame:
        """
        Get Global Human Settlement Layer (GHSL) urban data
        Note: This would typically require downloading and processing raster data
        
        Returns:
            DataFrame with urban extent information
        """
        # This is a placeholder - GHSL data requires raster processing
        # In practice, you would download GHSL tiles and extract urban metrics
        
        logger.info("GHSL data collection requires raster processing - placeholder method")
        
        # Return sample structure
        sample_data = {
            'city': ['Tokyo', 'Delhi', 'Shanghai', 'São Paulo', 'Mexico City'],
            'country': ['Japan', 'India', 'China', 'Brazil', 'Mexico'],
            'urban_extent_km2': [8547, 2344, 4015, 3043, 2370],
            'built_up_area_km2': [3734, 1295, 1928, 1521, 1337],
            'population_density': [6158, 11320, 3922, 7398, 9319]
        }
        
        return pd.DataFrame(sample_data)
    
    def calculate_infrastructure_metrics(self, city_data: pd.DataFrame) -> pd.DataFrame:
        """
        Calculate infrastructure strain metrics
        
        Args:
            city_data: DataFrame with city information
            
        Returns:
            DataFrame with calculated metrics
        """
        df = city_data.copy()
        
        # Calculate urbanization rate
        if 'urban_population' in df.columns and 'total_population' in df.columns:
            df['urbanization_rate'] = df['urban_population'] / df['total_population']
        
        # Calculate population density if area data available
        if 'population' in df.columns and 'urban_extent_km2' in df.columns:
            df['population_density'] = df['population'] / df['urban_extent_km2']
        
        # Infrastructure capacity indicators
        if 'gdp_usd' in df.columns and 'total_population' in df.columns:
            df['gdp_per_capita'] = df['gdp_usd'] / df['total_population']
        
        # Environmental stress indicators
        if 'co2_per_capita' in df.columns:
            df['co2_stress_level'] = pd.cut(df['co2_per_capita'], 
                                          bins=[0, 5, 10, 20, float('inf')],
                                          labels=['Low', 'Medium', 'High', 'Critical'])
        
        return df
    
    def collect_all_data(self, cities: List[str] = None) -> Dict[str, pd.DataFrame]:
        """
        Collect data from all sources with focus on city-level analysis
        
        Args:
            cities: List of cities to focus on (optional)
            
        Returns:
            Dictionary containing all collected datasets
        """
        logger.info("Starting comprehensive city-focused data collection...")
        
        datasets = {}
        
        # Primary focus: City-level data for infrastructure strain prediction
        logger.info("Collecting city-level urban strain data...")
        datasets['city_data'] = self.get_city_level_data()
        
        # World Bank country-level data (broader context)
        logger.info("Collecting World Bank country data for context...")
        if not datasets['city_data'].empty:
            # Get unique country codes from city data
            country_codes = datasets['city_data']['countryiso3code'].unique().tolist()
            datasets['world_bank'] = self.get_world_bank_urban_data(countries=country_codes)
        else:
            # Fallback to general data collection
            datasets['world_bank'] = self.get_world_bank_urban_data()
        
        # UN Population data (if accessible)
        logger.info("Collecting UN population projections...")
        try:
            datasets['un_population'] = self.get_un_population_projections()
        except Exception as e:
            logger.warning(f"UN population data not accessible: {e}")
            datasets['un_population'] = pd.DataFrame()
        
        # GHSL urban data (placeholder for satellite data)
        logger.info("Collecting GHSL urban data...")
        try:
            datasets['ghsl'] = self.get_ghsl_urban_data()
        except Exception as e:
            logger.warning(f"GHSL data not accessible: {e}")
            datasets['ghsl'] = pd.DataFrame()
        
        # Calculate comprehensive infrastructure metrics
        if not datasets['city_data'].empty:
            logger.info("Calculating city-level infrastructure strain metrics...")
            datasets['strain_analysis'] = self._calculate_comprehensive_strain_metrics(
                datasets['city_data']
            )
        elif datasets['world_bank'].shape[0] > 0:
            logger.info("Calculating country-level infrastructure metrics...")
            datasets['infrastructure_metrics'] = self.calculate_infrastructure_metrics(
                datasets['world_bank']
            )
        
        logger.info(f"Data collection completed! Collected {len(datasets)} datasets.")
        
        # Log summary statistics
        for name, df in datasets.items():
            if isinstance(df, pd.DataFrame) and not df.empty:
                logger.info(f"  {name}: {len(df)} records, {len(df.columns)} columns")
            else:
                logger.info(f"  {name}: No data available")
        
        return datasets
    
    def _calculate_comprehensive_strain_metrics(self, city_df: pd.DataFrame) -> pd.DataFrame:
        """Calculate comprehensive strain metrics for cities"""
        if city_df.empty:
            return pd.DataFrame()
        
        # Get latest data for each city
        latest_city_data = city_df.loc[city_df.groupby('target_city')['date'].idxmax()].copy()
        
        strain_metrics = []
        
        for _, city_row in latest_city_data.iterrows():
            city_name = city_row['target_city']
            country = city_row['city_country']
            
            # Basic strain indicators
            metrics = {
                'city': city_name,
                'country': country,
                'country_code': city_row['countryiso3code'],
                'year': city_row['date'],
                
                # Population metrics
                'urban_population': city_row.get('urban_population', 0),
                'urban_growth_rate': city_row.get('urban_growth_rate', 0),
                'total_population': city_row.get('total_population', 0),
                
                # Economic metrics  
                'gdp_usd': city_row.get('gdp_usd', 0),
                'gdp_per_capita': city_row.get('gdp_usd', 0) / max(city_row.get('total_population', 1), 1),
                
                # Infrastructure metrics
                'hospital_count': city_row.get('hospital_count', 0),
                'school_count': city_row.get('school_count', 0),
                'transport_nodes': city_row.get('transport_nodes', 0),
                
                # Risk assessment
                'total_risk_score': city_row.get('total_risk_score', 0),
                'risk_level': city_row.get('risk_level', 'UNKNOWN'),
                
                # Individual risk components
                'growth_risk': city_row.get('growth_risk', 0),
                'gdp_risk': city_row.get('gdp_risk', 0),
                'population_risk': city_row.get('population_risk', 0),
                'infrastructure_risk': city_row.get('infrastructure_risk', 0),
                
                # Derived metrics
                'hospitals_per_100k': (city_row.get('hospital_count', 0) / max(city_row.get('urban_population', 1), 1)) * 100000,
                'urbanization_rate': (city_row.get('urban_population', 0) / max(city_row.get('total_population', 1), 1)) * 100,
                
                # Sustainability indicators
                'water_access': city_row.get('access_to_water_pct', 0),
                'electricity_per_capita': city_row.get('electricity_consumption_per_capita', 0),
                'co2_per_capita': city_row.get('co2_per_capita', 0),
            }
            
            # Predicted strain level for 2030 (simple projection)
            if city_row.get('urban_growth_rate', 0) > 0:
                years_to_2030 = max(2030 - city_row['date'], 0)
                projected_growth = (1 + city_row['urban_growth_rate']/100) ** years_to_2030
                metrics['projected_2030_population'] = city_row.get('urban_population', 0) * projected_growth
                metrics['projected_population_increase'] = (projected_growth - 1) * 100
            else:
                metrics['projected_2030_population'] = city_row.get('urban_population', 0)
                metrics['projected_population_increase'] = 0
            
            strain_metrics.append(metrics)
        
        strain_df = pd.DataFrame(strain_metrics)
        
        # Sort by risk score
        strain_df = strain_df.sort_values('total_risk_score', ascending=False)
        
        return strain_df

    def get_eu_countries_data(self) -> pd.DataFrame:
        """
        Get World Bank data specifically for EU countries only
        
        Returns:
            DataFrame with EU countries data
        """
        # All 27 EU member states (as of 2024)
        eu_countries = [
            'AUT',  # Austria
            'BEL',  # Belgium
            'BGR',  # Bulgaria
            'HRV',  # Croatia
            'CYP',  # Cyprus
            'CZE',  # Czech Republic
            'DNK',  # Denmark
            'EST',  # Estonia
            'FIN',  # Finland
            'FRA',  # France
            'DEU',  # Germany
            'GRC',  # Greece
            'HUN',  # Hungary
            'IRL',  # Ireland
            'ITA',  # Italy
            'LVA',  # Latvia
            'LTU',  # Lithuania
            'LUX',  # Luxembourg
            'MLT',  # Malta
            'NLD',  # Netherlands
            'POL',  # Poland
            'PRT',  # Portugal
            'ROU',  # Romania
            'SVK',  # Slovakia
            'SVN',  # Slovenia
            'ESP',  # Spain
            'SWE'   # Sweden
        ]
        
        logger.info(f"Collecting World Bank data for {len(eu_countries)} EU countries")
        return self.get_world_bank_urban_data(countries=eu_countries)

def main():
    """Main function for testing data collection"""
    collector = UrbanDataCollector()
    
    # Test data collection for a few countries
    test_countries = ['USA', 'IND', 'CHN', 'BRA', 'MEX']
    
    # Collect World Bank data
    wb_data = collector.get_world_bank_urban_data(countries=test_countries)
    print(f"World Bank data shape: {wb_data.shape}")
    print(wb_data.head())
    
    # Collect UN population data  
    un_data = collector.get_un_population_projections()
    print(f"UN population data shape: {un_data.shape}")
    print(un_data.head())

if __name__ == "__main__":
    main()
