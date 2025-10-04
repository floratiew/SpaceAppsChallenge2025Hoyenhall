"""
API Configuration and Data Collection for Urban Infrastructure Strain Prediction

This module provides comprehensive API access for collecting data from multiple sources:
- NASA Earthdata for satellite observations
- World Bank Open Data API for development indicators  
- UN World Urbanization Prospects for population data
- OpenStreetMap for infrastructure mapping
- Global Human Settlement Layer for urban extent data
"""

import os
import requests
import pandas as pd
import geopandas as gpd
from typing import Dict, List, Optional, Tuple
import earthaccess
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
        # NASA Earthdata authentication
        try:
            earthaccess.login(persist=True)
            logger.info("NASA Earthdata authentication successful")
        except Exception as e:
            logger.warning(f"NASA Earthdata authentication failed: {e}")
            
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
                    'date': '2000:2024',  # Last 24 years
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
        # Pivot to have indicators as columns
        df_pivot = df.pivot_table(
            index=['country', 'countryiso3code', 'date'], 
            columns='indicator', 
            values='value'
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
    
    def get_un_population_projections(self) -> pd.DataFrame:
        """
        Get UN World Urbanization Prospects data
        
        Returns:
            DataFrame with population projections
        """
        # UN WUP 2018 data - publicly available
        un_data_url = "https://population.un.org/wup/Download/Files/WUP2018-F12-Cities_Over_300K.xls"
        
        try:
            # Download and read the Excel file
            df = pd.read_excel(un_data_url, header=16)  # Data starts at row 17
            
            # Clean column names
            df.columns = df.columns.str.strip().str.lower().str.replace(' ', '_')
            
            # Select relevant columns and years
            year_columns = [col for col in df.columns if col.isdigit() and int(col) >= 2020]
            base_columns = ['country_or_area', 'city', 'latitude', 'longitude']
            
            df_clean = df[base_columns + year_columns].copy()
            
            # Melt to long format
            df_melted = pd.melt(
                df_clean, 
                id_vars=base_columns,
                value_vars=year_columns,
                var_name='year',
                value_name='population_thousands'
            )
            
            df_melted['year'] = df_melted['year'].astype(int)
            df_melted['population'] = df_melted['population_thousands'] * 1000
            
            return df_melted
            
        except Exception as e:
            logger.error(f"Error fetching UN population data: {e}")
            return pd.DataFrame()
    
    def get_nasa_landsat_data(self, bbox: Tuple[float, float, float, float], 
                            start_date: str, end_date: str) -> List:
        """
        Search for NASA Landsat data within bounding box and date range
        
        Args:
            bbox: (west, south, east, north) bounding box coordinates
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            
        Returns:
            List of granules found
        """
        try:
            # Search for Landsat 8 data
            results = earthaccess.search_data(
                short_name="LANDSAT_8_C1",
                bounding_box=bbox,
                temporal=(start_date, end_date),
                count=10  # Limit results
            )
            
            logger.info(f"Found {len(results)} Landsat granules")
            return results
            
        except Exception as e:
            logger.error(f"Error searching NASA Landsat data: {e}")
            return []
    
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
        Collect data from all sources
        
        Args:
            cities: List of cities to focus on (optional)
            
        Returns:
            Dictionary containing all collected datasets
        """
        logger.info("Starting comprehensive data collection...")
        
        datasets = {}
        
        # World Bank data
        logger.info("Collecting World Bank data...")
        datasets['world_bank'] = self.get_world_bank_urban_data()
        
        # UN Population data
        logger.info("Collecting UN population projections...")
        datasets['un_population'] = self.get_un_population_projections()
        
        # GHSL urban data (placeholder)
        logger.info("Collecting GHSL urban data...")
        datasets['ghsl'] = self.get_ghsl_urban_data()
        
        # Combine and calculate metrics
        if datasets['world_bank'].shape[0] > 0:
            logger.info("Calculating infrastructure metrics...")
            datasets['infrastructure_metrics'] = self.calculate_infrastructure_metrics(
                datasets['world_bank']
            )
        
        logger.info("Data collection completed!")
        return datasets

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
