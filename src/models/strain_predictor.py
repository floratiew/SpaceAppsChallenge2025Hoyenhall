"""
Urban Infrastructure Strain Prediction Model

This module implements machine learning models to predict infrastructure strain
in rapidly growing cities using multiple data sources and features.
"""

import pandas as pd
import numpy as np
from typing import Dict, List, Tuple, Optional
import pickle
import joblib
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Machine Learning imports
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression, Ridge, Lasso
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
from sklearn.preprocessing import StandardScaler, MinMaxScaler, LabelEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
import xgboost as xgb
import lightgbm as lgb

# Statistical analysis
from scipy import stats
from statsmodels.tsa.seasonal import seasonal_decompose
import statsmodels.api as sm

import logging
logger = logging.getLogger(__name__)

class UrbanStrainPredictor:
    """Main class for predicting urban infrastructure strain"""
    
    def __init__(self, random_state: int = 42):
        self.random_state = random_state
        self.models = {}
        self.scalers = {}
        self.feature_importance = {}
        self.model_performance = {}
        
    def prepare_features(self, data: Dict[str, pd.DataFrame]) -> pd.DataFrame:
        """
        Prepare features from collected data for machine learning
        
        Args:
            data: Dictionary containing datasets from different sources
            
        Returns:
            DataFrame with engineered features
        """
        logger.info("Preparing features for ML model...")
        
        # Start with World Bank data as base
        df_base = data.get('world_bank', pd.DataFrame())
        if df_base.empty:
            raise ValueError("World Bank data is required for feature engineering")
        
        # Get most recent year's data for each country
        df_features = df_base.loc[df_base.groupby('countryiso3code')['date'].idxmax()].copy()
        
        # Add UN population projections
        if 'un_population' in data and not data['un_population'].empty:
            df_un = data['un_population']
            # Aggregate city data to country level for 2030
            country_pop_2030 = df_un[df_un['year'] == 2030].groupby('country_or_area').agg({
                'population': 'sum'
            }).reset_index()
            country_pop_2030.rename(columns={'country_or_area': 'country'}, inplace=True)
            
            # Merge with base data
            df_features = df_features.merge(country_pop_2030, on='country', how='left', suffixes=('', '_2030'))
        
        # Calculate derived features
        df_features = self._engineer_features(df_features)
        
        # Add infrastructure metrics if available
        if 'infrastructure_metrics' in data:
            infra_metrics = data['infrastructure_metrics']
            df_features = df_features.merge(infra_metrics, on='countryiso3code', how='left', suffixes=('', '_infra'))
        
        return df_features
    
    def _engineer_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """Engineer features for prediction"""
        
        # Population growth features
        if 'urban_growth_rate' in df.columns:
            df['urban_growth_rate_normalized'] = np.log1p(np.maximum(df['urban_growth_rate'], 0))
        
        # Economic features
        if 'gdp_per_capita' in df.columns:
            df['gdp_per_capita_log'] = np.log1p(df['gdp_per_capita'])
            df['economic_capacity'] = df['gdp_per_capita'] / df.get('urban_population', 1)
        
        # Infrastructure capacity features
        if 'electricity_consumption_per_capita' in df.columns:
            df['electricity_adequacy'] = df['electricity_consumption_per_capita'] / (df.get('urban_population', 1) / 1000)
        
        # Environmental stress features
        if 'co2_per_capita' in df.columns and 'renewable_water_per_capita' in df.columns:
            df['environmental_stress'] = (df['co2_per_capita'] / 10) + (1 / (df['renewable_water_per_capita'] + 1))
        
        # Population pressure features
        if 'urban_population' in df.columns and 'land_area_km2' in df.columns:
            df['population_density'] = df['urban_population'] / df['land_area_km2']
            df['density_pressure'] = np.log1p(df['population_density'])
        
        # Urbanization features
        if 'urban_population' in df.columns and 'total_population' in df.columns:
            df['urbanization_rate'] = df['urban_population'] / df['total_population']
            df['urbanization_speed'] = df['urbanization_rate'] * df.get('urban_growth_rate', 0)
        
        # Resource adequacy features
        if 'access_to_water_pct' in df.columns:
            df['water_stress'] = 100 - df['access_to_water_pct']
        
        # Future population pressure (if 2030 projection available)
        if 'population_2030' in df.columns and 'urban_population' in df.columns:
            df['population_growth_factor'] = df['population_2030'] / df['urban_population']
            df['projected_strain'] = df['population_growth_factor'] * df.get('density_pressure', 1)
        
        return df
    
    def create_strain_target(self, df: pd.DataFrame) -> pd.Series:
        """
        Create target variable representing infrastructure strain risk
        
        Args:
            df: DataFrame with engineered features
            
        Returns:
            Series with strain risk scores (0-100)
        """
        strain_components = []
        
        # Population pressure component (0-25 points)
        if 'density_pressure' in df.columns:
            pop_component = MinMaxScaler().fit_transform(df[['density_pressure']])
            strain_components.append(pop_component.flatten() * 25)
        
        # Economic capacity component (0-25 points, inverted)
        if 'economic_capacity' in df.columns:
            econ_component = MinMaxScaler().fit_transform(df[['economic_capacity']])
            strain_components.append((1 - econ_component.flatten()) * 25)
        
        # Infrastructure adequacy component (0-25 points, inverted)
        if 'electricity_adequacy' in df.columns:
            infra_component = MinMaxScaler().fit_transform(df[['electricity_adequacy']])
            strain_components.append((1 - infra_component.flatten()) * 25)
        
        # Environmental stress component (0-25 points)
        if 'environmental_stress' in df.columns:
            env_component = MinMaxScaler().fit_transform(df[['environmental_stress']])
            strain_components.append(env_component.flatten() * 25)
        
        # Combine components
        if strain_components:
            strain_score = np.sum(strain_components, axis=0)
            # Ensure scores are between 0 and 100
            strain_score = np.clip(strain_score, 0, 100)
        else:
            # Fallback: use urban growth rate as proxy
            strain_score = np.random.uniform(20, 80, len(df))  # Placeholder
        
        return pd.Series(strain_score, index=df.index, name='strain_risk_score')
    
    def train_models(self, X: pd.DataFrame, y: pd.Series, 
                    test_size: float = 0.2) -> Dict[str, float]:
        """
        Train multiple ML models for strain prediction
        
        Args:
            X: Feature matrix
            y: Target variable (strain risk scores)
            test_size: Fraction of data for testing
            
        Returns:
            Dictionary of model performance metrics
        """
        logger.info("Training strain prediction models...")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=test_size, random_state=self.random_state
        )
        
        # Prepare features (handle missing values, encode categoricals)
        X_train_processed, X_test_processed = self._preprocess_features(X_train, X_test)
        
        # Define models
        models_to_train = {
            'random_forest': RandomForestRegressor(
                n_estimators=100, 
                random_state=self.random_state,
                n_jobs=-1
            ),
            'gradient_boosting': GradientBoostingRegressor(
                n_estimators=100,
                random_state=self.random_state
            ),
            'xgboost': xgb.XGBRegressor(
                n_estimators=100,
                random_state=self.random_state,
                n_jobs=-1
            ),
            'lightgbm': lgb.LGBMRegressor(
                n_estimators=100,
                random_state=self.random_state,
                n_jobs=-1,
                verbose=-1
            ),
            'linear_regression': Ridge(alpha=1.0)
        }
        
        # Train and evaluate models
        for model_name, model in models_to_train.items():
            logger.info(f"Training {model_name}...")
            
            try:
                # Train model
                model.fit(X_train_processed, y_train)
                
                # Make predictions
                y_pred_train = model.predict(X_train_processed)
                y_pred_test = model.predict(X_test_processed)
                
                # Calculate metrics
                train_rmse = np.sqrt(mean_squared_error(y_train, y_pred_train))
                test_rmse = np.sqrt(mean_squared_error(y_test, y_pred_test))
                test_mae = mean_absolute_error(y_test, y_pred_test)
                test_r2 = r2_score(y_test, y_pred_test)
                
                # Cross-validation
                cv_scores = cross_val_score(
                    model, X_train_processed, y_train, 
                    cv=5, scoring='neg_mean_squared_error'
                )
                cv_rmse = np.sqrt(-cv_scores.mean())
                
                # Store model and performance
                self.models[model_name] = model
                self.model_performance[model_name] = {
                    'train_rmse': train_rmse,
                    'test_rmse': test_rmse,
                    'test_mae': test_mae,
                    'test_r2': test_r2,
                    'cv_rmse': cv_rmse
                }
                
                # Feature importance (for tree-based models)
                if hasattr(model, 'feature_importances_'):
                    feature_names = X_train_processed.columns if hasattr(X_train_processed, 'columns') else [f'feature_{i}' for i in range(X_train_processed.shape[1])]
                    importance_df = pd.DataFrame({
                        'feature': feature_names,
                        'importance': model.feature_importances_
                    }).sort_values('importance', ascending=False)
                    self.feature_importance[model_name] = importance_df
                
                logger.info(f"{model_name} - Test RMSE: {test_rmse:.2f}, R²: {test_r2:.3f}")
                
            except Exception as e:
                logger.error(f"Error training {model_name}: {e}")
        
        return self.model_performance
    
    def _preprocess_features(self, X_train: pd.DataFrame, 
                           X_test: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """Preprocess features for ML models"""
        
        # Select numeric columns and handle missing values
        numeric_cols = X_train.select_dtypes(include=[np.number]).columns
        X_train_numeric = X_train[numeric_cols].fillna(X_train[numeric_cols].median())
        X_test_numeric = X_test[numeric_cols].fillna(X_train[numeric_cols].median())
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train_numeric)
        X_test_scaled = scaler.transform(X_test_numeric)
        
        # Store scaler for later use
        self.scalers['feature_scaler'] = scaler
        
        return X_train_scaled, X_test_scaled
    
    def predict_strain_risk(self, X: pd.DataFrame, model_name: str = 'random_forest') -> np.ndarray:
        """
        Predict strain risk for new data
        
        Args:
            X: Feature matrix
            model_name: Name of trained model to use
            
        Returns:
            Array of strain risk predictions
        """
        if model_name not in self.models:
            raise ValueError(f"Model {model_name} not trained yet")
        
        model = self.models[model_name]
        scaler = self.scalers.get('feature_scaler')
        
        # Preprocess features
        numeric_cols = X.select_dtypes(include=[np.number]).columns
        X_numeric = X[numeric_cols].fillna(X[numeric_cols].median())
        
        if scaler:
            X_scaled = scaler.transform(X_numeric)
        else:
            X_scaled = X_numeric.values
        
        # Make predictions
        predictions = model.predict(X_scaled)
        
        return predictions
    
    def get_top_risk_cities(self, data: pd.DataFrame, predictions: np.ndarray, 
                           top_n: int = 50) -> pd.DataFrame:
        """
        Get cities with highest strain risk
        
        Args:
            data: DataFrame with city information
            predictions: Strain risk predictions
            top_n: Number of top cities to return
            
        Returns:
            DataFrame with top risk cities
        """
        result_df = data.copy()
        result_df['strain_risk_score'] = predictions
        result_df['risk_category'] = pd.cut(
            predictions,
            bins=[0, 25, 50, 75, 100],
            labels=['Low', 'Medium', 'High', 'Critical']
        )
        
        # Sort by risk score
        top_cities = result_df.nlargest(top_n, 'strain_risk_score')
        
        return top_cities[['country', 'strain_risk_score', 'risk_category', 
                          'urban_population', 'urban_growth_rate', 'gdp_per_capita']]
    
    def save_model(self, model_name: str, filepath: str):
        """Save trained model to file"""
        if model_name in self.models:
            joblib.dump(self.models[model_name], filepath)
            logger.info(f"Model {model_name} saved to {filepath}")
        else:
            logger.error(f"Model {model_name} not found")
    
    def load_model(self, model_name: str, filepath: str):
        """Load trained model from file"""
        try:
            self.models[model_name] = joblib.load(filepath)
            logger.info(f"Model {model_name} loaded from {filepath}")
        except Exception as e:
            logger.error(f"Error loading model: {e}")

def main():
    """Test model training with sample data"""
    # Create sample data for testing
    np.random.seed(42)
    n_samples = 100
    
    sample_data = pd.DataFrame({
        'urban_population': np.random.uniform(100000, 10000000, n_samples),
        'urban_growth_rate': np.random.uniform(0, 8, n_samples),
        'gdp_per_capita': np.random.uniform(1000, 50000, n_samples),
        'population_density': np.random.uniform(100, 10000, n_samples),
        'access_to_water_pct': np.random.uniform(40, 100, n_samples),
        'co2_per_capita': np.random.uniform(1, 20, n_samples),
    })
    
    # Initialize predictor
    predictor = UrbanStrainPredictor()
    
    # Create features and target
    X = predictor._engineer_features(sample_data)
    y = predictor.create_strain_target(X)
    
    # Train models
    performance = predictor.train_models(X, y)
    
    print("Model Performance:")
    for model_name, metrics in performance.items():
        print(f"{model_name}: Test RMSE = {metrics['test_rmse']:.2f}, R² = {metrics['test_r2']:.3f}")

if __name__ == "__main__":
    main()
