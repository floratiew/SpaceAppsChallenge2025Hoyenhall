"""
Data Persistence Module for EU Infrastructure Strain Prediction

This module handles saving and loading data from the API collectors to persistent storage.
Supports CSV, JSON, and SQLite formats for different use cases.
"""

import pandas as pd
import sqlite3
import json
import os
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)

class DataPersistence:
    """Handles saving and loading data for the urban infrastructure project"""
    
    def __init__(self, base_dir: str = "./data"):
        """
        Initialize data persistence manager
        
        Args:
            base_dir: Base directory for data storage
        """
        self.base_dir = Path(base_dir)
        self.raw_dir = self.base_dir / "raw"
        self.processed_dir = self.base_dir / "processed"
        
        # Create directories if they don't exist
        self.raw_dir.mkdir(parents=True, exist_ok=True)
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        
        # Database path
        self.db_path = self.processed_dir / "eu_infrastructure.db"
        
        logger.info(f"Data persistence initialized: {self.base_dir}")
    
    def save_eu_countries_data(self, df: pd.DataFrame, filename: str = None) -> str:
        """
        Save EU countries World Bank data to CSV and database
        
        Args:
            df: DataFrame with EU countries data
            filename: Optional custom filename
            
        Returns:
            Path to saved file
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"eu_countries_data_{timestamp}.csv"
        
        # Save to CSV (raw data)
        csv_path = self.raw_dir / filename
        df.to_csv(csv_path, index=False)
        
        # Save to database (processed data)
        self._save_to_database(df, "eu_countries_data")
        
        logger.info(f"EU countries data saved: {csv_path}")
        logger.info(f"Database updated: {self.db_path}")
        
        return str(csv_path)
    
    def save_eu_cities_data(self, df: pd.DataFrame, filename: str = None) -> str:
        """
        Save EU cities data with risk analysis to CSV and database
        
        Args:
            df: DataFrame with EU cities data
            filename: Optional custom filename
            
        Returns:
            Path to saved file
        """
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"eu_cities_data_{timestamp}.csv"
        
        # Save to CSV (raw data)
        csv_path = self.raw_dir / filename
        df.to_csv(csv_path, index=False)
        
        # Save to database (processed data)
        self._save_to_database(df, "eu_cities_data")
        
        logger.info(f"EU cities data saved: {csv_path}")
        logger.info(f"Database updated: {self.db_path}")
        
        return str(csv_path)
    
    def save_infrastructure_data(self, data: Dict[str, Any], city_name: str) -> str:
        """
        Save infrastructure data for a specific city to JSON
        
        Args:
            data: Infrastructure data dictionary from Mapbox collector
            city_name: Name of the city
            
        Returns:
            Path to saved file
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"infrastructure_{city_name.lower().replace(' ', '_')}_{timestamp}.json"
        
        json_path = self.raw_dir / filename
        
        # Convert any non-serializable objects to strings
        serializable_data = self._make_serializable(data)
        
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(serializable_data, f, indent=2, ensure_ascii=False)
        
        logger.info(f"Infrastructure data for {city_name} saved: {json_path}")
        return str(json_path)
    
    def _save_to_database(self, df: pd.DataFrame, table_name: str):
        """Save DataFrame to SQLite database"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                # Replace table (overwrite existing data)
                df.to_sql(table_name, conn, if_exists='replace', index=False)
                
                # Create index on common columns for faster queries
                if 'country' in df.columns:
                    conn.execute(f"CREATE INDEX IF NOT EXISTS idx_{table_name}_country ON {table_name}(country)")
                if 'date' in df.columns:
                    conn.execute(f"CREATE INDEX IF NOT EXISTS idx_{table_name}_date ON {table_name}(date)")
                if 'target_city' in df.columns:
                    conn.execute(f"CREATE INDEX IF NOT EXISTS idx_{table_name}_city ON {table_name}(target_city)")
                
        except Exception as e:
            logger.error(f"Error saving to database: {e}")
    
    def _make_serializable(self, obj: Any) -> Any:
        """Convert non-serializable objects to serializable format"""
        if isinstance(obj, dict):
            return {key: self._make_serializable(value) for key, value in obj.items()}
        elif isinstance(obj, list):
            return [self._make_serializable(item) for item in obj]
        elif pd.isna(obj):
            return None
        elif hasattr(obj, 'isoformat'):  # datetime objects
            return obj.isoformat()
        else:
            return obj
    
    def load_latest_eu_countries_data(self) -> Optional[pd.DataFrame]:
        """Load the most recent EU countries data from database"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                df = pd.read_sql_query("SELECT * FROM eu_countries_data", conn)
                logger.info(f"Loaded EU countries data: {len(df)} records")
                return df
        except Exception as e:
            logger.warning(f"Could not load EU countries data: {e}")
            return None
    
    def load_latest_eu_cities_data(self) -> Optional[pd.DataFrame]:
        """Load the most recent EU cities data from database"""
        try:
            with sqlite3.connect(self.db_path) as conn:
                df = pd.read_sql_query("SELECT * FROM eu_cities_data", conn)
                logger.info(f"Loaded EU cities data: {len(df)} records")
                return df
        except Exception as e:
            logger.warning(f"Could not load EU cities data: {e}")
            return None
    
    def get_data_summary(self) -> Dict[str, Any]:
        """Get summary of all stored data"""
        summary = {
            'base_directory': str(self.base_dir),
            'database_path': str(self.db_path),
            'database_exists': self.db_path.exists(),
            'csv_files': len(list(self.raw_dir.glob("*.csv"))),
            'json_files': len(list(self.raw_dir.glob("*.json"))),
            'tables': []
        }
        
        if self.db_path.exists():
            try:
                with sqlite3.connect(self.db_path) as conn:
                    cursor = conn.execute("SELECT name FROM sqlite_master WHERE type='table';")
                    tables = cursor.fetchall()
                    
                    for table_name, in tables:
                        cursor = conn.execute(f"SELECT COUNT(*) FROM {table_name}")
                        count = cursor.fetchone()[0]
                        summary['tables'].append({'name': table_name, 'records': count})
                        
            except Exception as e:
                logger.error(f"Error reading database summary: {e}")
        
        return summary
    
    def export_for_ml(self, output_filename: str = "ml_ready_eu_data.csv") -> str:
        """
        Export data in ML-ready format with all features
        
        Args:
            output_filename: Name of output file
            
        Returns:
            Path to exported file
        """
        try:
            # Load latest cities data (has more features)
            cities_df = self.load_latest_eu_cities_data()
            
            if cities_df is None or cities_df.empty:
                raise ValueError("No cities data available for ML export")
            
            # Get latest data for each city (most recent year)
            latest_cities = cities_df.loc[cities_df.groupby('target_city')['date'].idxmax()]
            
            # Select ML features
            ml_features = [
                'target_city', 'city_country', 'countryiso3code', 'date',
                'total_population', 'urban_population', 'urban_growth_rate', 'gdp_usd',
                'hospital_count', 'school_count', 'transport_nodes',
                'total_risk_score', 'risk_level', 'growth_risk', 'gdp_risk', 
                'population_risk', 'infrastructure_risk'
            ]
            
            # Filter to available columns
            available_features = [col for col in ml_features if col in latest_cities.columns]
            ml_df = latest_cities[available_features].copy()
            
            # Add derived features
            if 'gdp_usd' in ml_df.columns and 'total_population' in ml_df.columns:
                ml_df['gdp_per_capita'] = ml_df['gdp_usd'] / ml_df['total_population']
            
            if 'urban_population' in ml_df.columns and 'total_population' in ml_df.columns:
                ml_df['urbanization_rate'] = ml_df['urban_population'] / ml_df['total_population']
            
            # Save ML-ready dataset
            ml_path = self.processed_dir / output_filename
            ml_df.to_csv(ml_path, index=False)
            
            logger.info(f"ML-ready dataset exported: {ml_path}")
            logger.info(f"Shape: {ml_df.shape}, Features: {list(ml_df.columns)}")
            
            return str(ml_path)
            
        except Exception as e:
            logger.error(f"Error exporting ML data: {e}")
            raise

def main():
    """Test data persistence functionality"""
    from data_collection.draft.api_collector import UrbanDataCollector
    
    # Initialize
    persistence = DataPersistence()
    collector = UrbanDataCollector()
    
    print("=== Testing Data Persistence ===\n")
    
    # Collect and save EU data
    print("1. Collecting and saving EU countries data...")
    eu_countries = collector.get_eu_countries_data()
    countries_path = persistence.save_eu_countries_data(eu_countries)
    print(f"   Saved: {countries_path}")
    
    print("\n2. Collecting and saving EU cities data...")
    eu_cities = collector.get_city_level_data()
    cities_path = persistence.save_eu_cities_data(eu_cities)
    print(f"   Saved: {cities_path}")
    
    print("\n3. Exporting ML-ready dataset...")
    ml_path = persistence.export_for_ml()
    print(f"   ML dataset: {ml_path}")
    
    print("\n4. Data summary:")
    summary = persistence.get_data_summary()
    print(f"   Database: {summary['database_path']}")
    print(f"   CSV files: {summary['csv_files']}")
    print(f"   JSON files: {summary['json_files']}")
    for table in summary['tables']:
        print(f"   Table '{table['name']}': {table['records']} records")

if __name__ == "__main__":
    main()
