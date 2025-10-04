"""
Quick start script to demonstrate the urban strain prediction model
using sample data when API access is not available.
"""

import sys
import os
import pandas as pd
import numpy as np
from datetime import datetime

# Add src directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(current_dir, 'src'))

def create_sample_predictions():
    """Create sample predictions to demonstrate the model output"""
    
    print("Urban Infrastructure Strain Prediction - Quick Demo")
    print("=" * 55)
    print()
    
    # Generate sample city data
    np.random.seed(42)
    
    cities = [
        "Lagos", "Dhaka", "Kinshasa", "Delhi", "Manila", "Cairo", "Karachi", 
        "Mumbai", "Lima", "Bogotá", "Jakarta", "Ho Chi Minh City", "Luanda",
        "Nairobi", "Addis Ababa", "Dar es Salaam", "Chennai", "Hyderabad",
        "Ahmedabad", "Khartoum", "Kampala", "Accra", "Bamako", "Ouagadougou",
        "Abidjan", "Conakry", "Dakar", "Antananarivo", "Maputo", "Lusaka",
        "Harare", "Kigali", "Bujumbura", "N'Djamena", "Bangui", "Libreville",
        "Malabo", "Port-au-Prince", "Tegucigalpa", "Managua", "San Salvador",
        "Guatemala City", "La Paz", "Quito", "Asunción", "Montevideo", 
        "Paramaribo", "Georgetown", "Cayenne", "Kabul"
    ]
    
    countries = [
        "Nigeria", "Bangladesh", "DR Congo", "India", "Philippines", "Egypt", "Pakistan",
        "India", "Peru", "Colombia", "Indonesia", "Vietnam", "Angola", "Kenya", 
        "Ethiopia", "Tanzania", "India", "India", "India", "Sudan", "Uganda", "Ghana",
        "Mali", "Burkina Faso", "Côte d'Ivoire", "Guinea", "Senegal", "Madagascar",
        "Mozambique", "Zambia", "Zimbabwe", "Rwanda", "Burundi", "Chad", "CAR",
        "Gabon", "Equatorial Guinea", "Haiti", "Honduras", "Nicaragua", "El Salvador",
        "Guatemala", "Bolivia", "Ecuador", "Paraguay", "Uruguay", "Suriname", 
        "Guyana", "French Guiana", "Afghanistan"
    ]
    
    # Generate realistic city data
    n_cities = len(cities)
    
    data = {
        'city': cities,
        'country': countries,
        'urban_population': np.random.uniform(500000, 15000000, n_cities),
        'urban_growth_rate': np.random.uniform(1.0, 12.0, n_cities),
        'gdp_per_capita': np.random.uniform(500, 15000, n_cities),
        'population_density': np.random.uniform(2000, 25000, n_cities),
        'access_to_water_pct': np.random.uniform(35, 95, n_cities),
        'electricity_access_pct': np.random.uniform(40, 98, n_cities),
        'co2_per_capita': np.random.uniform(0.3, 8.0, n_cities),
        'infrastructure_score': np.random.uniform(25, 85, n_cities)
    }
    
    df = pd.DataFrame(data)
    
    # Calculate strain risk score (simplified model)
    # Higher risk = higher growth + lower GDP + higher density + lower infrastructure
    df['growth_factor'] = (df['urban_growth_rate'] - 1) / 11  # Normalize to 0-1
    df['economic_factor'] = 1 - (df['gdp_per_capita'] - 500) / 14500  # Inverse normalize
    df['density_factor'] = (df['population_density'] - 2000) / 23000  # Normalize
    df['infrastructure_factor'] = 1 - (df['infrastructure_score'] - 25) / 60  # Inverse normalize
    df['water_factor'] = 1 - (df['access_to_water_pct'] - 35) / 60  # Inverse normalize
    
    # Weighted strain risk score (0-100)
    df['strain_risk_score'] = (
        df['growth_factor'] * 25 +
        df['economic_factor'] * 25 +
        df['density_factor'] * 20 +
        df['infrastructure_factor'] * 20 +
        df['water_factor'] * 10
    ) * 100
    
    # Ensure scores are between 0-100
    df['strain_risk_score'] = np.clip(df['strain_risk_score'], 0, 100)
    
    # Add risk categories
    df['risk_category'] = pd.cut(
        df['strain_risk_score'],
        bins=[0, 25, 50, 75, 100],
        labels=['Low', 'Medium', 'High', 'Critical']
    )
    
    # Sort by risk score
    df = df.sort_values('strain_risk_score', ascending=False)
    
    return df

def display_results(df):
    """Display the prediction results"""
    
    print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Total Cities Analyzed: {len(df)}")
    print()
    
    # Summary statistics
    critical_cities = len(df[df['risk_category'] == 'Critical'])
    high_risk_cities = len(df[df['risk_category'] == 'High'])
    
    print("RISK SUMMARY:")
    print(f"• Critical Risk Cities: {critical_cities} ({critical_cities/len(df)*100:.1f}%)")
    print(f"• High Risk Cities: {high_risk_cities} ({high_risk_cities/len(df)*100:.1f}%)")
    print(f"• Average Risk Score: {df['strain_risk_score'].mean():.1f}")
    print(f"• Highest Risk Score: {df['strain_risk_score'].max():.1f}")
    print()
    
    # Top 15 highest risk cities
    print("TOP 15 CITIES AT HIGHEST RISK OF INFRASTRUCTURE STRAIN:")
    print("-" * 80)
    print(f"{'Rank':<4} {'City':<18} {'Country':<15} {'Risk Score':<10} {'Category':<10} {'Growth %':<8}")
    print("-" * 80)
    
    for i, (_, row) in enumerate(df.head(15).iterrows()):
        print(f"{i+1:<4} {row['city']:<18} {row['country']:<15} {row['strain_risk_score']:<10.1f} "
              f"{row['risk_category']:<10} {row['urban_growth_rate']:<8.1f}")
    
    print()
    
    # Risk factors analysis
    print("KEY RISK FACTORS (Top 10 cities):")
    print("-" * 50)
    top_10 = df.head(10)
    
    print(f"Average Urban Growth Rate: {top_10['urban_growth_rate'].mean():.1f}% per year")
    print(f"Average GDP per Capita: ${top_10['gdp_per_capita'].mean():.0f}")
    print(f"Average Population Density: {top_10['population_density'].mean():.0f} people/km²")
    print(f"Average Water Access: {top_10['access_to_water_pct'].mean():.1f}%")
    print(f"Average Infrastructure Score: {top_10['infrastructure_score'].mean():.1f}/100")
    print()
    
    # Regional analysis
    print("REGIONAL RISK DISTRIBUTION:")
    print("-" * 30)
    
    # Simple regional classification
    african_cities = df[df['country'].isin([
        'Nigeria', 'DR Congo', 'Egypt', 'Angola', 'Kenya', 'Ethiopia', 'Tanzania',
        'Sudan', 'Uganda', 'Ghana', 'Mali', 'Burkina Faso', 'Côte d\'Ivoire',
        'Guinea', 'Senegal', 'Madagascar', 'Mozambique', 'Zambia', 'Zimbabwe',
        'Rwanda', 'Burundi', 'Chad', 'CAR', 'Gabon', 'Equatorial Guinea'
    ])]
    
    asian_cities = df[df['country'].isin([
        'Bangladesh', 'India', 'Pakistan', 'Philippines', 'Indonesia',
        'Vietnam', 'Afghanistan'
    ])]
    
    latin_cities = df[df['country'].isin([
        'Peru', 'Colombia', 'Haiti', 'Honduras', 'Nicaragua', 'El Salvador',
        'Guatemala', 'Bolivia', 'Ecuador', 'Paraguay', 'Uruguay', 'Suriname',
        'Guyana', 'French Guiana'
    ])]
    
    if len(african_cities) > 0:
        print(f"Africa: {len(african_cities[african_cities['risk_category'].isin(['High', 'Critical'])])} high-risk cities")
        print(f"  Average risk score: {african_cities['strain_risk_score'].mean():.1f}")
    
    if len(asian_cities) > 0:
        print(f"Asia: {len(asian_cities[asian_cities['risk_category'].isin(['High', 'Critical'])])} high-risk cities")
        print(f"  Average risk score: {asian_cities['strain_risk_score'].mean():.1f}")
    
    if len(latin_cities) > 0:
        print(f"Latin America: {len(latin_cities[latin_cities['risk_category'].isin(['High', 'Critical'])])} high-risk cities")
        print(f"  Average risk score: {latin_cities['strain_risk_score'].mean():.1f}")
    
    print()
    
    # Save results
    os.makedirs('data/processed', exist_ok=True)
    output_file = 'data/processed/sample_predictions.csv'
    df.to_csv(output_file, index=False)
    print(f"✅ Results saved to: {output_file}")
    print()
    
    # Next steps
    print("NEXT STEPS:")
    print("1. Configure real API access in .env file")
    print("2. Run: python main.py (for full analysis with real data)")
    print("3. Launch dashboard: streamlit run dashboard/app.py")
    print("4. View detailed API guide: API_GUIDE.md")

def main():
    """Main function"""
    try:
        # Create sample predictions
        df = create_sample_predictions()
        
        # Display results
        display_results(df)
        
    except Exception as e:
        print(f"Error running demo: {e}")
        print("Please ensure all dependencies are installed: pip install -r requirements.txt")

if __name__ == "__main__":
    main()
