"""
ML Training Script for Infrastructure Prediction 2040
=====================================================

This script demonstrates how to use the generated CSV data to train ML models 
for predicting:
1. Number of hospitals needed by 2040
2. Number of schools needed by 2040  
3. Infrastructure strain weight (0-1 scale)

Author: Infrastructure ML Team
Date: 2024
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import warnings
warnings.filterwarnings('ignore')

class InfrastructureMLTrainer:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.label_encoders = {}
        
    def load_and_prepare_data(self):
        """Load the ML training dataset"""
        print("🤖 Loading ML training dataset...")
        
        df = pd.read_csv('datasets/ml_training_infrastructure_2040.csv')
        print(f"   📊 Loaded {len(df)} samples with {len(df.columns)} columns")
        
        return df
    
    def prepare_features(self, df):
        """Prepare feature matrix and target variables"""
        print("🔧 Preparing features for ML training...")
        
        # Define feature columns (exclude targets and identifiers)
        feature_cols = [
            # Current state features
            'current_population_2024', 'population_density_2024', 'current_area_km2_2024',
            'facilities_per_1000_people', 'schools_per_1000_people', 'hospitals_per_1000_people',
            'schools_count', 'hospitals_count',
            
            # Economic indicators
            'gdp_per_capita_current_usd', 'gdp_growth_annual_pct', 'unemployment_total_pct',
            'life_expectancy_at_birth',
            
            # Growth factors
            'population_growth_annual_pct', 'urban_growth_rate', 'urban_population_pct',
            'base_growth_rate', 'adjusted_growth_rate', 'economic_factor', 'size_factor', 
            'infra_factor', 'healthcare_demand_factor'
        ]
        
        # Filter available features
        available_features = [col for col in feature_cols if col in df.columns]
        
        # Features matrix
        X = df[available_features].copy()
        
        # Handle missing values more thoroughly
        for col in X.columns:
            if X[col].dtype in ['float64', 'int64']:
                X[col] = X[col].fillna(X[col].median())
            else:
                X[col] = X[col].fillna(X[col].mode()[0] if not X[col].mode().empty else 0)
        
        # Double check - replace any remaining NaN with 0
        X = X.fillna(0)
        
        # Target variables
        y_hospitals = df['hospitals_needed_2040']
        y_schools = df['schools_needed_2040'] 
        y_strain = df['strain_weight']
        
        # Encode categorical priority for classification
        le = LabelEncoder()
        y_priority = le.fit_transform(df['infrastructure_priority'])
        self.label_encoders['priority'] = le
        
        print(f"   ✅ Prepared {len(available_features)} features")
        print(f"   📋 Features: {available_features[:5]}... (+{len(available_features)-5} more)")
        
        return X, y_hospitals, y_schools, y_strain, y_priority
    
    def train_hospital_model(self, X, y):
        """Train model to predict hospitals needed"""
        print("\n🏥 Training Hospital Prediction Model...")
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        self.scalers['hospitals'] = scaler
        
        # Try different models
        models = {
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'Linear Regression': LinearRegression()
        }
        
        best_model = None
        best_score = -float('inf')
        
        for name, model in models.items():
            if name == 'Linear Regression':
                model.fit(X_train_scaled, y_train)
                y_pred = model.predict(X_test_scaled)
            else:
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
            
            r2 = r2_score(y_test, y_pred)
            mae = mean_absolute_error(y_test, y_pred)
            
            print(f"   {name}: R² = {r2:.3f}, MAE = {mae:.0f}")
            
            if r2 > best_score:
                best_score = r2
                best_model = model
                best_name = name
        
        self.models['hospitals'] = best_model
        print(f"   🏆 Best model: {best_name} (R² = {best_score:.3f})")
        
        return best_model
    
    def train_school_model(self, X, y):
        """Train model to predict schools needed"""
        print("\n🏫 Training School Prediction Model...")
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        self.scalers['schools'] = scaler
        
        models = {
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'Linear Regression': LinearRegression()
        }
        
        best_model = None
        best_score = -float('inf')
        
        for name, model in models.items():
            if name == 'Linear Regression':
                model.fit(X_train_scaled, y_train)
                y_pred = model.predict(X_test_scaled)
            else:
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
            
            r2 = r2_score(y_test, y_pred)
            mae = mean_absolute_error(y_test, y_pred)
            
            print(f"   {name}: R² = {r2:.3f}, MAE = {mae:.0f}")
            
            if r2 > best_score:
                best_score = r2
                best_model = model
                best_name = name
        
        self.models['schools'] = best_model
        print(f"   🏆 Best model: {best_name} (R² = {best_score:.3f})")
        
        return best_model
    
    def train_strain_model(self, X, y):
        """Train model to predict infrastructure strain weight"""
        print("\n⚠️ Training Infrastructure Strain Model...")
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        self.scalers['strain'] = scaler
        
        models = {
            'Random Forest': RandomForestRegressor(n_estimators=100, random_state=42),
            'Gradient Boosting': GradientBoostingRegressor(n_estimators=100, random_state=42),
            'Linear Regression': LinearRegression()
        }
        
        best_model = None
        best_score = -float('inf')
        
        for name, model in models.items():
            if name == 'Linear Regression':
                model.fit(X_train_scaled, y_train)
                y_pred = model.predict(X_test_scaled)
            else:
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
            
            r2 = r2_score(y_test, y_pred)
            mae = mean_absolute_error(y_test, y_pred)
            
            print(f"   {name}: R² = {r2:.3f}, MAE = {mae:.3f}")
            
            if r2 > best_score:
                best_score = r2
                best_model = model
                best_name = name
        
        self.models['strain'] = best_model
        print(f"   🏆 Best model: {best_name} (R² = {best_score:.3f})")
        
        return best_model
    
    def get_feature_importance(self, model, feature_names, model_name):
        """Get feature importance for tree-based models"""
        if hasattr(model, 'feature_importances_'):
            importance_df = pd.DataFrame({
                'feature': feature_names,
                'importance': model.feature_importances_
            }).sort_values('importance', ascending=False)
            
            print(f"\n📊 Top 10 Important Features for {model_name}:")
            for _, row in importance_df.head(10).iterrows():
                print(f"   • {row['feature']}: {row['importance']:.3f}")
            
            return importance_df
        return None
    
    def make_predictions(self, X, city_names):
        """Make predictions for new data"""
        print("\n🔮 Making Predictions...")
        
        predictions = pd.DataFrame({
            'city_name': city_names
        })
        
        # Predict hospitals
        if 'hospitals' in self.models:
            if hasattr(self.models['hospitals'], 'predict'):
                if 'hospitals' in self.scalers:
                    X_scaled = self.scalers['hospitals'].transform(X)
                    pred_hospitals = self.models['hospitals'].predict(X_scaled)
                else:
                    pred_hospitals = self.models['hospitals'].predict(X)
                predictions['hospitals_needed_predicted'] = np.maximum(0, pred_hospitals.round().astype(int))
        
        # Predict schools
        if 'schools' in self.models:
            if hasattr(self.models['schools'], 'predict'):
                if 'schools' in self.scalers:
                    X_scaled = self.scalers['schools'].transform(X)
                    pred_schools = self.models['schools'].predict(X_scaled)
                else:
                    pred_schools = self.models['schools'].predict(X)
                predictions['schools_needed_predicted'] = np.maximum(0, pred_schools.round().astype(int))
        
        # Predict strain
        if 'strain' in self.models:
            if hasattr(self.models['strain'], 'predict'):
                if 'strain' in self.scalers:
                    X_scaled = self.scalers['strain'].transform(X)
                    pred_strain = self.models['strain'].predict(X_scaled)
                else:
                    pred_strain = self.models['strain'].predict(X)
                predictions['strain_weight_predicted'] = np.clip(pred_strain, 0, 1)
        
        return predictions
    
    def run_training(self):
        """Main training pipeline"""
        print("🚀 STARTING ML TRAINING FOR INFRASTRUCTURE PREDICTION")
        print("="*65)
        
        # Load data
        df = self.load_and_prepare_data()
        
        # Prepare features
        X, y_hospitals, y_schools, y_strain, y_priority = self.prepare_features(df)
        
        # Train models
        hospital_model = self.train_hospital_model(X, y_hospitals)
        school_model = self.train_school_model(X, y_schools)
        strain_model = self.train_strain_model(X, y_strain)
        
        # Get feature importance
        if hasattr(hospital_model, 'feature_importances_'):
            self.get_feature_importance(hospital_model, X.columns, "Hospitals")
        
        if hasattr(school_model, 'feature_importances_'):
            self.get_feature_importance(school_model, X.columns, "Schools")
        
        if hasattr(strain_model, 'feature_importances_'):
            self.get_feature_importance(strain_model, X.columns, "Infrastructure Strain")
        
        # Test predictions on sample data
        sample_predictions = self.make_predictions(X.head(5), df['city_name'].head(5))
        
        print(f"\n🔮 SAMPLE PREDICTIONS:")
        print(sample_predictions.to_string(index=False))
        
        print(f"\n✅ ML TRAINING COMPLETED!")
        print(f"   🏥 Hospital model trained and ready")
        print(f"   🏫 School model trained and ready") 
        print(f"   ⚠️ Infrastructure strain model trained and ready")
        
        return self.models

def main():
    """Main execution"""
    trainer = InfrastructureMLTrainer()
    models = trainer.run_training()
    
    print(f"\n🎯 READY FOR PRODUCTION!")
    print(f"   • Models can predict infrastructure needs for new cities")
    print(f"   • Use the trained models with similar feature data")
    print(f"   • Strain weights help prioritize infrastructure investments")
    
    return models

if __name__ == "__main__":
    models = main()
