"""
Main script for Urban Infrastructure Strain Prediction

This script orchestrates the entire process of data collection, model training,
and prediction for urban infrastructure strain analysis.
"""

import os
import sys
import pandas as pd  # pyright: ignore[reportMissingImports]
import numpy as np  # pyright: ignore[reportMissingImports]
import logging
from datetime import datetime
import json

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('urban_strain_analysis.log'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)

# Add src directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from data_collection.api_collector import UrbanDataCollector
    from models.strain_predictor import UrbanStrainPredictor
except ImportError as e:
    logger.warning(f"Import warning: {e}")
    logger.info("Some modules may not be available until dependencies are installed")

class UrbanStrainAnalyzer:
    """Main class for urban strain analysis pipeline"""
    
    def __init__(self, data_dir: str = "./data"):
        self.data_dir = data_dir
        self.raw_data_dir = os.path.join(data_dir, "raw")
        self.processed_data_dir = os.path.join(data_dir, "processed")
        self.model_dir = "./models"
        
        # Create directories
        os.makedirs(self.raw_data_dir, exist_ok=True)
        os.makedirs(self.processed_data_dir, exist_ok=True)
        os.makedirs(self.model_dir, exist_ok=True)
        
        self.collector = None
        self.predictor = None
        
    def setup_data_collector(self):
        """Initialize data collector"""
        try:
            self.collector = UrbanDataCollector()
            logger.info("Data collector initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize data collector: {e}")
            self.collector = None
            
    def setup_predictor(self):
        """Initialize strain predictor"""
        try:
            self.predictor = UrbanStrainPredictor()
            logger.info("Strain predictor initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize predictor: {e}")
            self.predictor = None
    
    def collect_data(self, countries: list = None, force_refresh: bool = False) -> dict:
        """
        Collect data from all sources
        
        Args:
            countries: List of country codes to focus on
            force_refresh: Whether to re-download existing data
            
        Returns:
            Dictionary of collected datasets
        """
        logger.info("Starting data collection process...")
        
        data_file = os.path.join(self.processed_data_dir, "collected_data.pkl")
        
        # Check if data already exists
        if os.path.exists(data_file) and not force_refresh:
            logger.info("Loading existing data...")
            try:
                datasets = pd.read_pickle(data_file)
                logger.info("Existing data loaded successfully")
                return datasets
            except Exception as e:
                logger.warning(f"Failed to load existing data: {e}")
        
        # Collect new data
        if self.collector is None:
            self.setup_data_collector()
            
        if self.collector is None:
            logger.error("Data collector not available - using sample data")
            return self._generate_sample_data()
        
        try:
            # Collect from all sources
            datasets = self.collector.collect_all_data(cities=countries)
            
            # Save collected data
            pd.to_pickle(datasets, data_file)
            logger.info(f"Data collected and saved to {data_file}")
            
            # Save individual datasets as CSV for inspection
            for name, df in datasets.items():
                if isinstance(df, pd.DataFrame) and not df.empty:
                    csv_file = os.path.join(self.raw_data_dir, f"{name}.csv")
                    df.to_csv(csv_file, index=False)
                    logger.info(f"Saved {name} data to {csv_file}")
            
            return datasets
            
        except Exception as e:
            logger.error(f"Error collecting data: {e}")
            return self._generate_sample_data()
    
    def _generate_sample_data(self) -> dict:
        """Generate sample data for testing when API access is not available"""
        logger.info("Generating sample data for testing...")
        
        np.random.seed(42)
        n_countries = 50
        
        countries = [
            'USA', 'CHN', 'IND', 'JPN', 'DEU', 'GBR', 'FRA', 'BRA', 'ITA', 'CAN',
            'RUS', 'KOR', 'ESP', 'AUS', 'MEX', 'IDN', 'NLD', 'SAU', 'TUR', 'CHE',
            'BGD', 'ARG', 'IRE', 'BEL', 'POL', 'ISR', 'NOR', 'EGY', 'ZAF', 'CHL',
            'FIN', 'PRT', 'DNK', 'SGP', 'MYS', 'PHL', 'VNM', 'THA', 'NZL', 'PER',
            'UKR', 'CZE', 'ROU', 'HUN', 'MAR', 'KEN', 'ETH', 'GHA', 'UGA', 'TZA'
        ]
        
        # World Bank style data
        wb_data = []
        for country in countries[:n_countries]:
            for year in range(2015, 2025):
                wb_data.append({
                    'country': country,
                    'countryiso3code': country,
                    'date': year,
                    'total_population': np.random.uniform(10e6, 1.4e9),
                    'urban_population': np.random.uniform(5e6, 800e6),
                    'urban_growth_rate': np.random.uniform(-1, 8),
                    'gdp_usd': np.random.uniform(100e9, 20e12),
                    'electricity_consumption_per_capita': np.random.uniform(500, 15000),
                    'access_to_water_pct': np.random.uniform(40, 100),
                    'co2_per_capita': np.random.uniform(0.5, 20),
                    'land_area_km2': np.random.uniform(10000, 9e6),
                    'renewable_water_per_capita': np.random.uniform(100, 50000)
                })
        
        wb_df = pd.DataFrame(wb_data)
        
        # UN population projections
        cities = [
            'Tokyo', 'Delhi', 'Shanghai', 'São Paulo', 'Mexico City', 'Cairo', 'Mumbai',
            'Beijing', 'Dhaka', 'Osaka', 'New York', 'Karachi', 'Buenos Aires', 'Chongqing',
            'Istanbul', 'Kolkata', 'Manila', 'Lagos', 'Rio de Janeiro', 'Tianjin'
        ]
        
        un_data = []
        for city in cities:
            for year in [2020, 2025, 2030]:
                growth_factor = 1 + (year - 2020) * np.random.uniform(0.02, 0.08)
                base_pop = np.random.uniform(5e6, 30e6)
                un_data.append({
                    'city': city,
                    'country_or_area': np.random.choice(countries),
                    'year': year,
                    'population': base_pop * growth_factor,
                    'latitude': np.random.uniform(-60, 70),
                    'longitude': np.random.uniform(-180, 180)
                })
        
        un_df = pd.DataFrame(un_data)
        
        # GHSL data (sample)
        ghsl_data = {
            'city': cities,
            'country': [np.random.choice(countries) for _ in cities],
            'urban_extent_km2': np.random.uniform(500, 8000, len(cities)),
            'built_up_area_km2': np.random.uniform(200, 4000, len(cities)),
            'population_density': np.random.uniform(1000, 15000, len(cities))
        }
        ghsl_df = pd.DataFrame(ghsl_data)
        
        datasets = {
            'world_bank': wb_df,
            'un_population': un_df,
            'ghsl': ghsl_df
        }
        
        # Save sample data
        data_file = os.path.join(self.processed_data_dir, "sample_data.pkl")
        pd.to_pickle(datasets, data_file)
        
        return datasets
    
    def train_models(self, datasets: dict) -> dict:
        """
        Train machine learning models for strain prediction
        
        Args:
            datasets: Dictionary of collected datasets
            
        Returns:
            Dictionary of model performance metrics
        """
        logger.info("Starting model training...")
        
        if self.predictor is None:
            self.setup_predictor()
        
        try:
            # Prepare features
            X = self.predictor.prepare_features(datasets)
            y = self.predictor.create_strain_target(X)
            
            logger.info(f"Feature matrix shape: {X.shape}")
            logger.info(f"Target vector shape: {y.shape}")
            
            # Train models
            performance = self.predictor.train_models(X, y)
            
            # Save best model
            best_model = max(performance.items(), key=lambda x: x[1]['test_r2'])
            best_model_name = best_model[0]
            
            model_file = os.path.join(self.model_dir, f"best_model_{best_model_name}.pkl")
            self.predictor.save_model(best_model_name, model_file)
            
            # Save performance metrics
            metrics_file = os.path.join(self.model_dir, "model_performance.json")
            with open(metrics_file, 'w') as f:
                json.dump(performance, f, indent=2)
            
            logger.info(f"Best model: {best_model_name} (R²: {best_model[1]['test_r2']:.3f})")
            
            return performance
            
        except Exception as e:
            logger.error(f"Error training models: {e}")
            return {}
    
    def generate_predictions(self, datasets: dict, model_name: str = None) -> pd.DataFrame:
        """
        Generate strain risk predictions for all cities
        
        Args:
            datasets: Dictionary of collected datasets
            model_name: Name of model to use (default: best available)
            
        Returns:
            DataFrame with predictions and risk assessments
        """
        logger.info("Generating strain risk predictions...")
        
        if self.predictor is None:
            self.setup_predictor()
        
        try:
            # Prepare features
            X = self.predictor.prepare_features(datasets)
            
            # Use best available model if not specified
            if model_name is None and self.predictor.models:
                model_name = list(self.predictor.models.keys())[0]
            elif model_name is None:
                raise ValueError("No trained models available")
            
            # Generate predictions
            predictions = self.predictor.predict_strain_risk(X, model_name)
            
            # Get top risk cities
            results = self.predictor.get_top_risk_cities(X, predictions, top_n=100)
            
            # Save results
            results_file = os.path.join(self.processed_data_dir, "strain_predictions.csv")
            results.to_csv(results_file, index=False)
            
            logger.info(f"Predictions saved to {results_file}")
            logger.info(f"Top 10 highest risk cities:")
            for i, (_, row) in enumerate(results.head(10).iterrows()):
                logger.info(f"  {i+1}. {row['country']} - Risk: {row['strain_risk_score']:.1f}")
            
            return results
            
        except Exception as e:
            logger.error(f"Error generating predictions: {e}")
            return pd.DataFrame()
    
    def run_full_analysis(self, countries: list = None) -> dict:
        """
        Run the complete analysis pipeline
        
        Args:
            countries: List of country codes to analyze
            
        Returns:
            Dictionary with analysis results
        """
        logger.info("Starting full urban strain analysis pipeline...")
        
        results = {
            'data_collection': None,
            'model_training': None,
            'predictions': None,
            'summary': {}
        }
        
        try:
            # Step 1: Data Collection
            datasets = self.collect_data(countries=countries)
            results['data_collection'] = datasets
            
            # Step 2: Model Training
            performance = self.train_models(datasets)
            results['model_training'] = performance
            
            # Step 3: Generate Predictions
            predictions = self.generate_predictions(datasets)
            results['predictions'] = predictions
            
            # Step 4: Summary Statistics
            if not predictions.empty:
                results['summary'] = {
                    'total_cities_analyzed': len(predictions),
                    'critical_risk_cities': len(predictions[predictions['risk_category'] == 'Critical']),
                    'high_risk_cities': len(predictions[predictions['risk_category'] == 'High']),
                    'average_risk_score': predictions['strain_risk_score'].mean(),
                    'max_risk_score': predictions['strain_risk_score'].max(),
                    'analysis_date': datetime.now().isoformat()
                }
            
            logger.info("Analysis pipeline completed successfully!")
            logger.info(f"Summary: {results['summary']}")
            
        except Exception as e:
            logger.error(f"Error in analysis pipeline: {e}")
        
        return results

def main():
    """Main function"""
    print("Urban Infrastructure Strain Prediction Model")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = UrbanStrainAnalyzer()
    
    # Run analysis
    results = analyzer.run_full_analysis()
    
    # Print summary
    if results['summary']:
        print("\nAnalysis Summary:")
        print(f"Cities analyzed: {results['summary']['total_cities_analyzed']}")
        print(f"Critical risk cities: {results['summary']['critical_risk_cities']}")
        print(f"High risk cities: {results['summary']['high_risk_cities']}")
        print(f"Average risk score: {results['summary']['average_risk_score']:.1f}")
    
    print("\nNext steps:")
    print("1. Install dependencies: pip install -r requirements.txt")
    print("2. Configure API keys in .env file")
    print("3. Run dashboard: streamlit run dashboard/app.py")
    print("4. View detailed results in data/processed/")

if __name__ == "__main__":
    main()
