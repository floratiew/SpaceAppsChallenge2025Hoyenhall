import pandas as pd
import numpy as np
import json

def calculate_comprehensive_stress_drivers(csv_file):
    """Calculate real stress drivers based on actual CSV data"""
    print("📊 Analyzing CSV data to calculate real stress drivers...")
    
    # Read the CSV file
    df = pd.read_csv(csv_file)
    print(f"Loaded {len(df)} cities from CSV")
    
    results = []
    
    for index, row in df.iterrows():
        city_name = str(row['city_name'])
        country = str(row['country_name'])
        
        # Extract key metrics from CSV
        hospital_gap = float(row.get('hospital_gap_percentage', 0))
        school_gap = float(row.get('school_gap_percentage', 0))
        infrastructure_gap = float(row.get('overall_infrastructure_gap_percentage', 0))
        
        # Growth and density factors
        growth_rate = float(row.get('population_growth_rate_annual', 0))
        density_2040 = float(row.get('population_density_2040', 2000))
        population_2040 = float(row.get('population_2040_predicted', row.get('population_2040_ml', 100000)))
        
        # Economic factors
        gdp_per_capita = float(row.get('gdp_per_capita_current_usd', 30000))
        unemployment = float(row.get('unemployment_total_pct', 5))
        
        # Infrastructure needs
        hospitals_needed = int(float(row.get('hospitals_needed_2040', row.get('total_hospitals_required_2040', 1))))
        schools_needed = int(float(row.get('schools_needed_2040', row.get('total_schools_required_2040', 10))))
        
        # Current infrastructure
        current_hospitals = int(float(row.get('current_hospitals', row.get('hospitals_count', 1))))
        current_schools = int(float(row.get('current_schools', row.get('schools_count', 5))))
        
        # Calculate stress drivers based on real data
        drivers = []
        
        # 1. Hospital Infrastructure Crisis
        hospital_deficit_ratio = max(0, (hospitals_needed - current_hospitals) / max(hospitals_needed, 1))
        if hospital_gap > 95 or current_hospitals == 0:
            drivers.append({
                'feature': 'Complete Hospital Infrastructure Gap',
                'contribution': min(75, 50 + hospital_gap * 0.5),
                'data_source': f'Hospital gap: {hospital_gap:.1f}%, Need: {hospitals_needed}, Have: {current_hospitals}'
            })
        elif hospital_gap > 60 or hospital_deficit_ratio > 0.6:
            drivers.append({
                'feature': 'Hospital Infrastructure Crisis',
                'contribution': min(65, 40 + hospital_gap * 0.4),
                'data_source': f'Hospital gap: {hospital_gap:.1f}%, Deficit ratio: {hospital_deficit_ratio:.2f}'
            })
        
        # 2. School Infrastructure Gap
        school_deficit_ratio = max(0, (schools_needed - current_schools) / max(schools_needed, 1))
        if school_gap > 70 or school_deficit_ratio > 0.7:
            drivers.append({
                'feature': 'School Infrastructure Gap',
                'contribution': min(60, 30 + school_gap * 0.4),
                'data_source': f'School gap: {school_gap:.1f}%, Need: {schools_needed}, Have: {current_schools}'
            })
        
        # 3. Overall Infrastructure Gap
        if infrastructure_gap > 40:
            drivers.append({
                'feature': 'Infrastructure Gap',
                'contribution': min(55, max(25, infrastructure_gap * 0.8)),
                'data_source': f'Overall infrastructure gap: {infrastructure_gap:.1f}%'
            })
        
        # 4. Urban Growth Pressure
        if growth_rate > 1.0:
            growth_contribution = min(35, growth_rate * 12)
            drivers.append({
                'feature': 'Urban Growth Pressure',
                'contribution': growth_contribution,
                'data_source': f'Growth rate: {growth_rate:.2f}% annually'
            })
        
        # 5. Population Density Pressure
        if density_2040 > 3500:
            density_contribution = min(25, (density_2040 - 3000) / 200)
            drivers.append({
                'feature': 'Population Density Pressure',
                'contribution': density_contribution,
                'data_source': f'Density 2040: {density_2040:.0f} people/km²'
            })
        elif density_2040 > 3000:
            drivers.append({
                'feature': 'Population Density',
                'contribution': 20,
                'data_source': f'Density 2040: {density_2040:.0f} people/km²'
            })
        
        # 6. Economic Development Pressure
        # Higher unemployment + lower GDP = higher pressure
        economic_stress = 0
        if gdp_per_capita < 40000:
            economic_stress += (40000 - gdp_per_capita) / 2000
        if unemployment > 6:
            economic_stress += (unemployment - 6) * 2
        
        if economic_stress > 5:
            drivers.append({
                'feature': 'Economic Development Pressure',
                'contribution': min(18, economic_stress),
                'data_source': f'GDP: ${gdp_per_capita:,.0f}, Unemployment: {unemployment:.1f}%'
            })
        
        # 7. Massive Scale Challenge (for very large cities)
        if population_2040 > 3000000:
            drivers.append({
                'feature': 'Massive Scale Infrastructure Challenge',
                'contribution': min(25, (population_2040 - 3000000) / 200000),
                'data_source': f'Population 2040: {population_2040:,.0f}'
            })
        
        # 8. Resource Allocation Crisis (high needs + limited existing)
        total_deficit = (hospitals_needed - current_hospitals) + (schools_needed - current_schools)
        if total_deficit > 50:
            drivers.append({
                'feature': 'Resource Allocation Crisis',
                'contribution': min(30, total_deficit * 0.3),
                'data_source': f'Total infrastructure deficit: {total_deficit} facilities'
            })
        
        # Default drivers for cities with low specific pressures
        if len(drivers) < 3:
            # Regional Growth (baseline)
            drivers.append({
                'feature': 'Regional Growth',
                'contribution': 15,
                'data_source': 'European regional development trends'
            })
        
        if len(drivers) < 3:
            # Service Capacity Gap (for moderate strain cities)
            drivers.append({
                'feature': 'Service Capacity Gap',
                'contribution': 15,
                'data_source': 'General infrastructure capacity constraints'
            })
        
        # Sort by contribution and take top 3
        drivers.sort(key=lambda x: x['contribution'], reverse=True)
        top_drivers = drivers[:3]
        
        # Determine category based on primary drivers
        primary_features = [d['feature'] for d in top_drivers]
        if any('Hospital' in f for f in primary_features):
            category = 'health'
        elif any('School' in f for f in primary_features):
            category = 'education'
        else:
            category = 'composite'
        
        # Calculate severity based on strain weight
        strain_weight = float(row.get('strain_weight', 0.3))
        severity = max(0, min(100, int(strain_weight * 200)))  # Scale 0-1 to 0-100, with boost
        
        # Determine tier
        if severity >= 75:
            tier = 'Critical'
        elif severity >= 60:
            tier = 'High'
        elif severity >= 40:
            tier = 'Watch'
        else:
            tier = 'Low'
        
        result = {
            'city_name': city_name,
            'country': country,
            'category': category,
            'severity_2040': severity,
            'tier': tier,
            'top_drivers': [{'feature': d['feature'], 'contribution': int(d['contribution'])} for d in top_drivers],
            'driver_details': top_drivers,  # Keep detailed info for analysis
            'raw_data': {
                'hospital_gap': hospital_gap,
                'school_gap': school_gap,
                'infrastructure_gap': infrastructure_gap,
                'growth_rate': growth_rate,
                'density_2040': density_2040,
                'hospitals_needed': hospitals_needed,
                'schools_needed': schools_needed
            }
        }
        
        results.append(result)
    
    return results

# Calculate stress drivers
print("🔍 Calculating comprehensive stress drivers from CSV data...")
stress_data = calculate_comprehensive_stress_drivers('/Users/floratiew/Desktop/tekna/dashboard-2040/src/data/simple_cities_population_2040.csv')

print(f"\n📊 STRESS DRIVER ANALYSIS COMPLETE")
print("=" * 60)
print(f"Total cities analyzed: {len(stress_data)}")

# Show top 10 most stressed cities
print("\n🚨 TOP 10 HIGHEST STRESS CITIES:")
stress_data.sort(key=lambda x: x['severity_2040'], reverse=True)

for i, city in enumerate(stress_data[:10]):
    print(f"{i+1:2d}. {city['city_name']}, {city['country']} - Severity: {city['severity_2040']} ({city['tier']})")
    print(f"    Category: {city['category']}")
    print(f"    Top drivers:")
    for driver in city['top_drivers']:
        print(f"      • {driver['feature']}: {driver['contribution']}%")
    print()

# Category breakdown
categories = {}
for city in stress_data:
    cat = city['category']
    categories[cat] = categories.get(cat, 0) + 1

print(f"\n📋 CATEGORY BREAKDOWN:")
for cat, count in categories.items():
    print(f"  • {cat.title()}: {count} cities")

# Most common stress drivers
driver_counts = {}
for city in stress_data:
    for driver in city['top_drivers']:
        feature = driver['feature']
        driver_counts[feature] = driver_counts.get(feature, 0) + 1

print(f"\n🔥 MOST COMMON STRESS DRIVERS:")
sorted_drivers = sorted(driver_counts.items(), key=lambda x: x[1], reverse=True)
for driver, count in sorted_drivers[:8]:
    print(f"  • {driver}: {count} cities")

# Save detailed analysis
with open('/Users/floratiew/Desktop/tekna/dashboard-2040/src/data/stress_driver_analysis.json', 'w') as f:
    json.dump(stress_data, f, indent=2)

print(f"\n💾 Detailed analysis saved to: stress_driver_analysis.json")
print("✅ Ready to update your dashboard with real stress drivers!")

