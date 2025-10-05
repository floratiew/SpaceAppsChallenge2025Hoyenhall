"""
Infrastructure Needs Prediction ML Models
=========================================

This script builds machine learning models to predict:
1. Number of hospitals needed by 2040 for each city
2. Number of schools needed by 2040 for each city
3. Infrastructure strain classification
4. Investment priority optimization

Uses ensemble methods (XGBoost, Random Forest) as specified in project guidelines.

Author: Infrastructure Strain Prediction Team
Date: 2024
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor, AdaBoostRegressor, BaggingRegressor
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, classification_report, confusion_matrix
from sklearn.linear_model import Ridge, Lasso
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeRegressor
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

class InfrastructureMLPredictor:
    def __init__(self):
        self.models = {}
        self.scalers = {}
        self.feature_importance = {}
        self.model_performance = {}
        
    def load_data(self, filepath):
        """Load the ML features dataset"""
        print("🔄 Loading infrastructure ML features dataset...")
        df = pd.read_csv(filepath)
        print(f"   ✅ Loaded {len(df)} cities with {len(df.columns)} features")
        return df
    
    def prepare_features(self, df):
        """Prepare features for ML training"""
        print("🛠️ Preparing features for ML training...")
        
        # Define feature categories
        self.demographic_features = [
            'estimated_population', 'population_2040_predicted', 'population_growth_rate_annual',
            'estimated_school_age_population', 'estimated_school_age_current'
        ]
        
        self.infrastructure_features = [
            'current_hospitals_per_1000', 'current_schools_per_1000', 'current_infrastructure_deficit',
            'infrastructure_capacity_ratio', 'hospital_deficit_vs_region', 'school_deficit_vs_region'
        ]
        
        self.economic_features = [
            'economic_infrastructure_capacity', 'investment_priority_score'
        ]
        
        self.urban_features = [
            'population_density_2040', 'urban_density_pressure', 'land_scarcity_factor'
        ]
        
        self.strain_features = [
            'strain_weight', 'healthcare_demand_factor'
        ]
        
        # All ML features (excluding targets and identifiers)
        self.ml_features = (self.demographic_features + self.infrastructure_features + 
                           self.economic_features + self.urban_features + self.strain_features)
        
        # Target variables
        self.targets = {
            'hospitals_needed_2040': 'Hospitals needed by 2040',
            'schools_needed_2040': 'Schools needed by 2040'
        }
        
        # Encode categorical variables
        le_region = LabelEncoder()
        df['region_encoded'] = le_region.fit_transform(df['region'])
        self.ml_features.append('region_encoded')
        
        # Handle missing values
        for feature in self.ml_features:
            if feature in df.columns:
                df[feature] = df[feature].fillna(df[feature].median())
        
        print(f"   ✅ Prepared {len(self.ml_features)} features for ML training")
        return df
    
    def train_regression_models(self, df, target_col, target_name):
        """Train multiple regression models for a target variable"""
        print(f"\n🤖 Training regression models for {target_name}...")
        
        # Prepare data
        X = df[self.ml_features]
        y = df[target_col]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Scale features
        scaler = StandardScaler()
        X_train_scaled = scaler.fit_transform(X_train)
        X_test_scaled = scaler.transform(X_test)
        
        # Store scaler
        self.scalers[target_col] = scaler
        
        # Initialize models (using sklearn ensemble methods)
        models = {
            'Random Forest': RandomForestRegressor(
                n_estimators=200,
                max_depth=12,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42
            ),
            'Gradient Boosting': GradientBoostingRegressor(
                n_estimators=200,
                max_depth=8,
                learning_rate=0.1,
                subsample=0.8,
                random_state=42
            ),
            'AdaBoost': AdaBoostRegressor(
                n_estimators=200,
                learning_rate=0.1,
                random_state=42
            ),
            'Bagging': BaggingRegressor(
                estimator=DecisionTreeRegressor(max_depth=10),
                n_estimators=200,
                random_state=42
            ),
            'Ridge Regression': Ridge(alpha=1.0),
            'Lasso Regression': Lasso(alpha=0.1)
        }
        
        # Train and evaluate models
        model_results = {}
        for name, model in models.items():
            print(f"   🔧 Training {name}...")
            
            # Use scaled data for linear models, original for tree-based
            if name in ['Ridge Regression', 'Lasso Regression']:
                model.fit(X_train_scaled, y_train)
                y_pred = model.predict(X_test_scaled)
            else:
                model.fit(X_train, y_train)
                y_pred = model.predict(X_test)
            
            # Calculate metrics
            mae = mean_absolute_error(y_test, y_pred)
            mse = mean_squared_error(y_test, y_pred)
            rmse = np.sqrt(mse)
            r2 = r2_score(y_test, y_pred)
            
            model_results[name] = {
                'model': model,
                'mae': mae,
                'rmse': rmse,
                'r2': r2,
                'predictions': y_pred
            }
            
            print(f"      📊 {name}: MAE={mae:.1f}, RMSE={rmse:.1f}, R²={r2:.3f}")
        
        # Select best model (based on R² score)
        best_model_name = max(model_results.keys(), key=lambda k: model_results[k]['r2'])
        best_model = model_results[best_model_name]['model']
        
        print(f"   🏆 Best model for {target_name}: {best_model_name} (R²={model_results[best_model_name]['r2']:.3f})")
        
        # Store best model
        self.models[target_col] = {
            'model': best_model,
            'name': best_model_name,
            'performance': model_results[best_model_name],
            'all_results': model_results
        }
        
        # Feature importance (for tree-based models)
        if hasattr(best_model, 'feature_importances_'):
            feature_importance = pd.DataFrame({
                'feature': self.ml_features,
                'importance': best_model.feature_importances_
            }).sort_values('importance', ascending=False)
            
            self.feature_importance[target_col] = feature_importance
            
            print(f"   📈 Top 5 important features for {target_name}:")
            for _, row in feature_importance.head().iterrows():
                print(f"      • {row['feature']}: {row['importance']:.3f}")
        
        return X_test, y_test, model_results[best_model_name]['predictions']
    
    def train_strain_classifier(self, df):
        """Train classification model for infrastructure strain priority"""
        print(f"\n🎯 Training infrastructure strain classification model...")
        
        # Prepare data for classification
        X = df[self.ml_features]
        y = df['infrastructure_priority']
        
        # Check class distribution
        class_counts = y.value_counts()
        print(f"   📊 Class distribution: {dict(class_counts)}")
        
        # If we have too few samples in some classes, don't use stratify
        min_class_size = class_counts.min()
        use_stratify = min_class_size >= 2
        
        # Split data
        if use_stratify:
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42, stratify=y
            )
        else:
            print(f"   ⚠️ Using non-stratified split due to small class sizes")
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=0.2, random_state=42
            )
        
        # Train Random Forest Classifier
        strain_classifier = RandomForestClassifier(
            n_estimators=200,
            max_depth=10,
            min_samples_split=5,
            random_state=42
        )
        
        strain_classifier.fit(X_train, y_train)
        y_pred = strain_classifier.predict(X_test)
        
        # Store model
        self.models['strain_classification'] = {
            'model': strain_classifier,
            'name': 'Random Forest Classifier'
        }
        
        # Classification report
        print("   📊 Classification Performance:")
        unique_classes = np.unique(np.concatenate([y_test, y_pred]))
        print(classification_report(y_test, y_pred, labels=unique_classes))
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': self.ml_features,
            'importance': strain_classifier.feature_importances_
        }).sort_values('importance', ascending=False)
        
        self.feature_importance['strain_classification'] = feature_importance
        
        print(f"   📈 Top 5 features for strain classification:")
        for _, row in feature_importance.head().iterrows():
            print(f"      • {row['feature']}: {row['importance']:.3f}")
        
        return X_test, y_test, y_pred
    
    def create_ensemble_predictor(self, df):
        """Create ensemble predictions combining multiple models"""
        print(f"\n🎪 Creating ensemble predictions...")
        
        # Create ensemble predictions for hospitals
        hospital_models = self.models['hospitals_needed_2040']['all_results']
        hospital_ensemble = np.zeros(len(df))
        
        # Weighted ensemble (weight by R² score)
        total_weight = 0
        for model_name, results in hospital_models.items():
            if results['r2'] > 0:  # Only include models with positive R²
                weight = results['r2']
                
                # Make predictions on full dataset
                X_full = df[self.ml_features]
                if model_name in ['Ridge Regression', 'Lasso Regression']:
                    X_full_scaled = self.scalers['hospitals_needed_2040'].transform(X_full)
                    pred = results['model'].predict(X_full_scaled)
                else:
                    pred = results['model'].predict(X_full)
                
                hospital_ensemble += pred * weight
                total_weight += weight
        
        hospital_ensemble /= total_weight
        df['hospitals_needed_2040_ensemble'] = np.maximum(0, hospital_ensemble.round().astype(int))
        
        # Same for schools
        school_models = self.models['schools_needed_2040']['all_results']
        school_ensemble = np.zeros(len(df))
        
        total_weight = 0
        for model_name, results in school_models.items():
            if results['r2'] > 0:
                weight = results['r2']
                
                # Make predictions on full dataset
                X_full = df[self.ml_features]
                if model_name in ['Ridge Regression', 'Lasso Regression']:
                    X_full_scaled = self.scalers['schools_needed_2040'].transform(X_full)
                    pred = results['model'].predict(X_full_scaled)
                else:
                    pred = results['model'].predict(X_full)
                
                school_ensemble += pred * weight
                total_weight += weight
        
        school_ensemble /= total_weight
        df['schools_needed_2040_ensemble'] = np.maximum(0, school_ensemble.round().astype(int))
        
        print(f"   ✅ Ensemble predictions created")
        return df
    
    def optimize_investment_strategy(self, df):
        """Create optimized investment strategy based on ML predictions"""
        print(f"\n💰 Creating optimized investment strategy...")
        
        # Calculate infrastructure ROI score
        df['hospital_roi_score'] = (
            df['hospitals_needed_2040_ensemble'] * df['strain_weight'] /
            np.maximum(df['economic_infrastructure_capacity'], 0.1)
        )
        
        df['school_roi_score'] = (
            df['schools_needed_2040_ensemble'] * df['strain_weight'] /
            np.maximum(df['economic_infrastructure_capacity'], 0.1)
        )
        
        # Total infrastructure investment priority
        df['total_investment_priority'] = (
            df['hospital_roi_score'] * 0.4 +  # Hospitals are more expensive
            df['school_roi_score'] * 0.6 +    # Schools needed in larger numbers
            df['strain_weight'] * 0.5          # Overall strain weight
        )
        
        # Investment urgency categories
        df['investment_urgency'] = pd.cut(
            df['total_investment_priority'],
            bins=[0, df['total_investment_priority'].quantile(0.6), 
                  df['total_investment_priority'].quantile(0.85), 
                  df['total_investment_priority'].max()],
            labels=['Standard', 'Urgent', 'Critical']
        )
        
        print(f"   ✅ Investment optimization completed")
        return df
    
    def create_predictions_summary(self, df):
        """Create comprehensive predictions summary"""
        print(f"\n📊 INFRASTRUCTURE PREDICTIONS SUMMARY")
        print("="*60)
        
        # Overall predictions
        total_hospitals_ensemble = df['hospitals_needed_2040_ensemble'].sum()
        total_schools_ensemble = df['schools_needed_2040_ensemble'].sum()
        
        print(f"🏥 HOSPITAL INFRASTRUCTURE NEEDS (2040):")
        print(f"   • Total hospitals needed: {total_hospitals_ensemble:,}")
        print(f"   • Average per city: {df['hospitals_needed_2040_ensemble'].mean():.0f}")
        print(f"   • Cities needing 100+ hospitals: {(df['hospitals_needed_2040_ensemble'] >= 100).sum()}")
        
        print(f"\n🏫 SCHOOL INFRASTRUCTURE NEEDS (2040):")
        print(f"   • Total schools needed: {total_schools_ensemble:,}")
        print(f"   • Average per city: {df['schools_needed_2040_ensemble'].mean():.0f}")
        print(f"   • Cities needing 500+ schools: {(df['schools_needed_2040_ensemble'] >= 500).sum()}")
        
        # Investment urgency analysis
        urgency_stats = df.groupby('investment_urgency').agg({
            'hospitals_needed_2040_ensemble': 'sum',
            'schools_needed_2040_ensemble': 'sum',
            'total_investment_priority': 'mean',
            'strain_weight': 'mean'
        }).round(2)
        
        print(f"\n🚨 INVESTMENT URGENCY ANALYSIS:")
        for urgency in ['Critical', 'Urgent', 'Standard']:
            if urgency in urgency_stats.index:
                stats = urgency_stats.loc[urgency]
                city_count = (df['investment_urgency'] == urgency).sum()
                print(f"   • {urgency} ({city_count} cities): "
                      f"{stats['hospitals_needed_2040_ensemble']:.0f} hospitals, "
                      f"{stats['schools_needed_2040_ensemble']:.0f} schools, "
                      f"Avg Strain: {stats['strain_weight']:.3f}")
        
        # Top investment priorities
        print(f"\n🎯 TOP 10 INVESTMENT PRIORITY CITIES:")
        top_investment = df.nlargest(10, 'total_investment_priority')[
            ['city_name', 'country_name', 'hospitals_needed_2040_ensemble', 
             'schools_needed_2040_ensemble', 'strain_weight', 'investment_urgency']
        ]
        
        for i, (_, city) in enumerate(top_investment.iterrows(), 1):
            print(f"   {i:2d}. {city['city_name']}, {city['country_name']}: "
                  f"{city['hospitals_needed_2040_ensemble']} hospitals, "
                  f"{city['schools_needed_2040_ensemble']} schools "
                  f"(Strain: {city['strain_weight']:.3f}, {city['investment_urgency']})")
        
        # Regional breakdown
        print(f"\n🌍 REGIONAL INFRASTRUCTURE NEEDS:")
        regional_stats = df.groupby('region').agg({
            'hospitals_needed_2040_ensemble': 'sum',
            'schools_needed_2040_ensemble': 'sum',
            'strain_weight': 'mean',
            'total_investment_priority': 'mean'
        }).round(1)
        
        for region in df['region'].unique():
            if region in regional_stats.index:
                stats = regional_stats.loc[region]
                city_count = (df['region'] == region).sum()
                print(f"   • {region} ({city_count} cities): "
                      f"{stats['hospitals_needed_2040_ensemble']:.0f} hospitals, "
                      f"{stats['schools_needed_2040_ensemble']:.0f} schools, "
                      f"Avg Strain: {stats['strain_weight']:.3f}")
        
        return df
    
    def create_visualization_dashboard(self, df):
        """Create comprehensive visualization dashboard"""
        print(f"\n📊 Creating ML predictions visualization dashboard...")
        
        plt.figure(figsize=(20, 15))
        
        # 1. Hospital predictions vs actual strain
        plt.subplot(3, 3, 1)
        plt.scatter(df['strain_weight'], df['hospitals_needed_2040_ensemble'], 
                   c=df['population_2040_predicted'], cmap='viridis', alpha=0.7)
        plt.xlabel('Infrastructure Strain Weight')
        plt.ylabel('Hospitals Needed 2040')
        plt.title('Hospital Needs vs Infrastructure Strain')
        plt.colorbar(label='2040 Population')
        
        # 2. School predictions vs population growth
        plt.subplot(3, 3, 2)
        plt.scatter(df['population_growth_rate_annual'], df['schools_needed_2040_ensemble'],
                   c=df['strain_weight'], cmap='plasma', alpha=0.7)
        plt.xlabel('Annual Population Growth Rate (%)')
        plt.ylabel('Schools Needed 2040')
        plt.title('School Needs vs Population Growth')
        plt.colorbar(label='Strain Weight')
        
        # 3. Investment priority distribution
        plt.subplot(3, 3, 3)
        urgency_counts = df['investment_urgency'].value_counts()
        plt.pie(urgency_counts.values, labels=urgency_counts.index, autopct='%1.1f%%',
               colors=['#ff4444', '#ffaa44', '#44aa44'])
        plt.title('Investment Urgency Distribution')
        
        # 4. Feature importance for hospitals
        if 'hospitals_needed_2040' in self.feature_importance:
            plt.subplot(3, 3, 4)
            top_features = self.feature_importance['hospitals_needed_2040'].head(8)
            plt.barh(range(len(top_features)), top_features['importance'])
            plt.yticks(range(len(top_features)), top_features['feature'])
            plt.xlabel('Feature Importance')
            plt.title('Hospital Prediction - Feature Importance')
        
        # 5. Feature importance for schools
        if 'schools_needed_2040' in self.feature_importance:
            plt.subplot(3, 3, 5)
            top_features = self.feature_importance['schools_needed_2040'].head(8)
            plt.barh(range(len(top_features)), top_features['importance'])
            plt.yticks(range(len(top_features)), top_features['feature'])
            plt.xlabel('Feature Importance')
            plt.title('School Prediction - Feature Importance')
        
        # 6. Regional infrastructure needs
        plt.subplot(3, 3, 6)
        regional_hospitals = df.groupby('region')['hospitals_needed_2040_ensemble'].sum()
        regional_hospitals.plot(kind='bar', ax=plt.gca(), color='lightcoral')
        plt.title('Hospital Needs by Region')
        plt.xlabel('Region')
        plt.ylabel('Hospitals Needed')
        plt.xticks(rotation=45)
        
        # 7. Economic capacity vs infrastructure needs
        plt.subplot(3, 3, 7)
        plt.scatter(df['economic_infrastructure_capacity'], 
                   df['hospitals_needed_2040_ensemble'] + df['schools_needed_2040_ensemble'],
                   c=df['investment_urgency'].map({'Standard': 0, 'Urgent': 1, 'Critical': 2}),
                   cmap='Reds', alpha=0.7)
        plt.xlabel('Economic Infrastructure Capacity')
        plt.ylabel('Total Infrastructure Needed')
        plt.title('Economic Capacity vs Infrastructure Needs')
        
        # 8. Strain weight distribution
        plt.subplot(3, 3, 8)
        plt.hist(df['strain_weight'], bins=25, alpha=0.7, color='skyblue', edgecolor='black')
        plt.xlabel('Infrastructure Strain Weight')
        plt.ylabel('Number of Cities')
        plt.title('Distribution of Infrastructure Strain')
        plt.axvline(df['strain_weight'].mean(), color='red', linestyle='--',
                   label=f'Mean: {df["strain_weight"].mean():.3f}')
        plt.legend()
        
        # 9. ROI optimization
        plt.subplot(3, 3, 9)
        plt.scatter(df['hospital_roi_score'], df['school_roi_score'],
                   c=df['total_investment_priority'], cmap='coolwarm', alpha=0.7)
        plt.xlabel('Hospital ROI Score')
        plt.ylabel('School ROI Score')
        plt.title('Infrastructure Investment ROI Analysis')
        plt.colorbar(label='Investment Priority')
        
        plt.tight_layout()
        plt.savefig('infrastructure_ml_predictions_dashboard.png', dpi=300, bbox_inches='tight')
        print("   ✅ Dashboard saved as 'infrastructure_ml_predictions_dashboard.png'")
        
    def save_model_performance_report(self):
        """Save detailed model performance report"""
        print(f"\n📄 Saving model performance report...")
        
        with open('ml_model_performance_report.txt', 'w') as f:
            f.write("INFRASTRUCTURE ML MODELS PERFORMANCE REPORT\n")
            f.write("=" * 50 + "\n\n")
            
            for target, model_info in self.models.items():
                if target in ['hospitals_needed_2040', 'schools_needed_2040']:
                    f.write(f"{target.upper().replace('_', ' ')} PREDICTION MODELS:\n")
                    f.write("-" * 40 + "\n")
                    
                    for model_name, results in model_info['all_results'].items():
                        f.write(f"{model_name}:\n")
                        f.write(f"  • MAE: {results['mae']:.2f}\n")
                        f.write(f"  • RMSE: {results['rmse']:.2f}\n")
                        f.write(f"  • R²: {results['r2']:.3f}\n\n")
                    
                    f.write(f"BEST MODEL: {model_info['name']}\n")
                    f.write(f"PERFORMANCE: R² = {model_info['performance']['r2']:.3f}\n\n")
                    
                    # Feature importance
                    if target in self.feature_importance:
                        f.write("TOP 10 IMPORTANT FEATURES:\n")
                        for i, (_, row) in enumerate(self.feature_importance[target].head(10).iterrows(), 1):
                            f.write(f"  {i:2d}. {row['feature']}: {row['importance']:.4f}\n")
                        f.write("\n")
            
        print("   ✅ Performance report saved as 'ml_model_performance_report.txt'")
    
    def run_complete_ml_pipeline(self, filepath):
        """Run the complete ML pipeline"""
        print("🚀 STARTING INFRASTRUCTURE ML PREDICTION PIPELINE")
        print("="*60)
        
        # Load data
        df = self.load_data(filepath)
        df = self.prepare_features(df)
        
        # Train regression models
        for target_col, target_name in self.targets.items():
            self.train_regression_models(df, target_col, target_name)
        
        # Train strain classifier
        self.train_strain_classifier(df)
        
        # Create ensemble predictions
        df = self.create_ensemble_predictor(df)
        
        # Optimize investment strategy
        df = self.optimize_investment_strategy(df)
        
        # Create comprehensive summary
        df = self.create_predictions_summary(df)
        
        # Create visualizations
        self.create_visualization_dashboard(df)
        
        # Save performance report
        self.save_model_performance_report()
        
        print(f"\n✅ COMPLETE ML PIPELINE FINISHED!")
        return df

def main():
    """Main execution function"""
    print("🤖 INFRASTRUCTURE MACHINE LEARNING PREDICTION SYSTEM")
    print("="*60)
    
    # Initialize ML predictor
    ml_predictor = InfrastructureMLPredictor()
    
    # Run complete pipeline
    input_file = 'datasets/cities_2040_ml_features.csv'
    df_predictions = ml_predictor.run_complete_ml_pipeline(input_file)
    
    # Save final results
    output_file = 'datasets/cities_infrastructure_ml_predictions.csv'
    df_predictions.to_csv(output_file, index=False)
    print(f"\n💾 ML predictions saved to: {output_file}")
    
    # Save investment strategy dataset
    investment_columns = [
        'city_name', 'country_name', 'region',
        'hospitals_needed_2040_ensemble', 'schools_needed_2040_ensemble',
        'strain_weight', 'total_investment_priority', 'investment_urgency',
        'hospital_roi_score', 'school_roi_score',
        'economic_infrastructure_capacity', 'population_2040_predicted'
    ]
    
    investment_file = 'datasets/infrastructure_investment_strategy.csv'
    df_predictions[investment_columns].to_csv(investment_file, index=False)
    print(f"💾 Investment strategy saved to: {investment_file}")
    
    print(f"\n🎯 ML PREDICTION SYSTEM COMPLETE!")
    print(f"   • Full predictions: {output_file}")
    print(f"   • Investment strategy: {investment_file}")
    print(f"   • Visualization: infrastructure_ml_predictions_dashboard.png")
    print(f"   • Performance report: ml_model_performance_report.txt")
    
    return df_predictions

if __name__ == "__main__":
    df_predictions = main()
