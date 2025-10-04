"""
Dataset Viewer - Shows World Bank data only
This script fetches data from the World Bank API and exports it to CSV files.
"""

import pandas as pd
import numpy as np
import requests
import json
import time
from datetime import datetime
import sys
import os
import urllib.parse

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

def get_world_bank_data(countries=None, indicators=None):
    """
    Fetch comprehensive data from World Bank API
    """
    print("🌍 Fetching World Bank Data...")
    
    if indicators is None:
        # Focused list of key indicators to avoid API overload
        indicators = [
            # Core population indicators
            'SP.POP.TOTL',      # Total population
            'SP.URB.TOTL',      # Urban population
            'SP.URB.GROW',      # Urban population growth
            'SP.URB.TOTL.IN.ZS', # Urban population (% of total)
            'SP.POP.GROW',      # Population growth (annual %)
            'SP.DYN.LE00.IN',   # Life expectancy at birth
            
            # Core economic indicators
            'NY.GDP.MKTP.CD',   # GDP (current US$)
            'NY.GDP.PCAP.CD',   # GDP per capita (current US$)
            'NY.GDP.MKTP.KD.ZG', # GDP growth (annual %)
            
            # Infrastructure indicators
            'EG.USE.ELEC.KH.PC', # Electric power consumption (kWh per capita)
            'EG.ELC.ACCS.ZS',   # Access to electricity (% of population)
            
            # Water and sanitation
            'SH.H2O.BASW.ZS',   # Access to basic drinking water services (% of population)
            'SH.STA.BASS.ZS',   # Access to basic sanitation services (% of population)
            
            # Health indicators
            'SH.MED.BEDS.ZS',   # Hospital beds (per 1,000 people)
            'SH.MED.PHYS.ZS',   # Physicians (per 1,000 people)
            
            # Education indicators
            'SE.ADT.LITR.ZS',   # Literacy rate, adult total (% of people ages 15 and above)
            'SE.PRM.NENR',      # School enrollment, primary (% net)
            
            # Environmental indicators
            'EN.ATM.CO2E.PC',   # CO2 emissions (metric tons per capita)
            
            # Land area
            'AG.LND.TOTL.K2',   # Land area (sq. km)
            
            # Technology
            'IT.NET.USER.ZS',   # Individuals using the Internet (% of population)
            'IT.CEL.SETS.P2',   # Mobile cellular subscriptions (per 100 people)
            
            # Labor
            'SL.UEM.TOTL.ZS',   # Unemployment, total (% of total labor force)
            
            # Poverty
            'SI.POV.GINI',      # GINI index (World Bank estimate)
        ]
    
    if countries is None:
        # Use specific major countries to avoid API rate limiting
        print("  📡 Fetching data for major countries...")
        countries = ['USA', 'CHN', 'IND', 'BRA', 'MEX', 'DEU', 'JPN', 'GBR', 'FRA', 'ITA', 'CAN', 'AUS', 'RUS', 'KOR', 'ESP', 'NLD', 'CHE', 'BEL', 'SWE', 'NOR']
    
    base_url = "https://api.worldbank.org/v2/country"
    all_data = []
    
    for indicator in indicators:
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
            if len(data) > 1 and data[1]:
                df = pd.DataFrame(data[1])
                df['indicator'] = indicator
                all_data.append(df)
                print(f"  ✅ {indicator}: {len(df)} records")
                time.sleep(0.5)  # Rate limiting
            else:
                print(f"  ⚠️  {indicator}: No data available")
                
        except Exception as e:
            print(f"  ❌ {indicator}: Error - {str(e)[:50]}...")
    
    if all_data:
        try:
            combined_df = pd.concat(all_data, ignore_index=True)
            return process_world_bank_data(combined_df)
        except Exception as e:
            print(f"  ❌ Data processing error: {str(e)[:50]}...")
            # Return raw data if processing fails
            return combined_df
    else:
        return pd.DataFrame()

def process_world_bank_data(df):
    """Process World Bank data"""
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
        'SP.URB.TOTL.IN.ZS': 'urban_population_pct',
        'SP.POP.GROW': 'population_growth_annual_pct',
        'SP.DYN.LE00.IN': 'life_expectancy_at_birth',
        'NY.GDP.MKTP.CD': 'gdp_current_usd',
        'NY.GDP.PCAP.CD': 'gdp_per_capita_current_usd',
        'NY.GDP.MKTP.KD.ZG': 'gdp_growth_annual_pct',
        'EG.USE.ELEC.KH.PC': 'electric_power_consumption_kwh_per_capita',
        'EG.ELC.ACCS.ZS': 'access_to_electricity_pct',
        'SH.H2O.BASW.ZS': 'access_to_basic_drinking_water_pct',
        'SH.STA.BASS.ZS': 'access_to_basic_sanitation_pct',
        'SH.MED.BEDS.ZS': 'hospital_beds_per_1000',
        'SH.MED.PHYS.ZS': 'physicians_per_1000',
        'SE.ADT.LITR.ZS': 'adult_literacy_rate_pct',
        'SE.PRM.NENR': 'primary_school_enrollment_net_pct',
        'EN.ATM.CO2E.PC': 'co2_emissions_per_capita',
        'AG.LND.TOTL.K2': 'land_area_sq_km',
        'IT.NET.USER.ZS': 'internet_users_pct',
        'IT.CEL.SETS.P2': 'mobile_cellular_subscriptions_per_100',
        'SL.UEM.TOTL.ZS': 'unemployment_total_pct',
        'SI.POV.GINI': 'gini_index',
    }
    
    df_pivot.rename(columns=column_mapping, inplace=True)
    df_pivot['date'] = pd.to_numeric(df_pivot['date'])
    
    return df_pivot

def get_osm_data_eu_countries():
    """
    Fetch OpenStreetMap data for EU countries (schools, hospitals, utilities)
    """
    print("🗺️ Fetching OpenStreetMap Data for EU Countries...")
    
    # EU country codes for OpenStreetMap
    eu_countries = [
        {'name': 'Austria', 'code': 'AT', 'iso': 'AUT'},
        {'name': 'Belgium', 'code': 'BE', 'iso': 'BEL'},
        {'name': 'Bulgaria', 'code': 'BG', 'iso': 'BGR'},
        {'name': 'Croatia', 'code': 'HR', 'iso': 'HRV'},
        {'name': 'Cyprus', 'code': 'CY', 'iso': 'CYP'},
        {'name': 'Czech Republic', 'code': 'CZ', 'iso': 'CZE'},
        {'name': 'Denmark', 'code': 'DK', 'iso': 'DNK'},
        {'name': 'Estonia', 'code': 'EE', 'iso': 'EST'},
        {'name': 'Finland', 'code': 'FI', 'iso': 'FIN'},
        {'name': 'France', 'code': 'FR', 'iso': 'FRA'},
        {'name': 'Germany', 'code': 'DE', 'iso': 'DEU'},
        {'name': 'Greece', 'code': 'GR', 'iso': 'GRC'},
        {'name': 'Hungary', 'code': 'HU', 'iso': 'HUN'},
        {'name': 'Ireland', 'code': 'IE', 'iso': 'IRL'},
        {'name': 'Italy', 'code': 'IT', 'iso': 'ITA'},
        {'name': 'Latvia', 'code': 'LV', 'iso': 'LVA'},
        {'name': 'Lithuania', 'code': 'LT', 'iso': 'LTU'},
        {'name': 'Luxembourg', 'code': 'LU', 'iso': 'LUX'},
        {'name': 'Malta', 'code': 'MT', 'iso': 'MLT'},
        {'name': 'Netherlands', 'code': 'NL', 'iso': 'NLD'},
        {'name': 'Poland', 'code': 'PL', 'iso': 'POL'},
        {'name': 'Portugal', 'code': 'PT', 'iso': 'PRT'},
        {'name': 'Romania', 'code': 'RO', 'iso': 'ROU'},
        {'name': 'Slovakia', 'code': 'SK', 'iso': 'SVK'},
        {'name': 'Slovenia', 'code': 'SI', 'iso': 'SVN'},
        {'name': 'Spain', 'code': 'ES', 'iso': 'ESP'},
        {'name': 'Sweden', 'code': 'SE', 'iso': 'SWE'},
        {'name': 'United Kingdom', 'code': 'GB', 'iso': 'GBR'}
    ]
    
    all_osm_data = []
    overpass_url = "http://overpass-api.de/api/interpreter"
    
    for country in eu_countries:
        print(f"  📡 Fetching data for {country['name']} ({country['code']})...")
        
        try:
            # Query for schools and hospitals with city information
            overpass_query = f"""
            [out:json][timeout:30];
            (
              area["ISO3166-1"="{country['code']}"]["admin_level"="2"]->.country;
              (
                node["amenity"~"^(school|hospital|clinic|university|college)$"](area.country);
                way["amenity"~"^(school|hospital|clinic|university|college)$"](area.country);
                relation["amenity"~"^(school|hospital|clinic|university|college)$"](area.country);
              );
            );
            out center;
            """
            
            response = requests.post(overpass_url, data=overpass_query)
            response.raise_for_status()
            
            data = response.json()
            
            # Debug: Print what we got
            print(f"    🔍 Debug: Got {len(data.get('elements', []))} elements for {country['name']}")
            
            if 'elements' in data and data['elements']:
                # Process city-level data
                city_data = {}
                
                for element in data['elements']:
                    if 'tags' in element and 'amenity' in element['tags']:
                        amenity = element['tags']['amenity']
                        
                        # Get city name from tags
                        city_name = element['tags'].get('addr:city', 
                                                      element['tags'].get('city', 
                                                                         element['tags'].get('place', 'Unknown')))
                        
                        if city_name not in city_data:
                            city_data[city_name] = {
                                'city_name': city_name,
                                'country_name': country['name'],
                                'country_code': country['code'],
                                'country_iso': country['iso'],
                                'schools_count': 0,
                                'hospitals_count': 0,
                                'latitude': element.get('lat', 0),
                                'longitude': element.get('lon', 0)
                            }
                        
                        if amenity in ['school', 'university', 'college']:
                            city_data[city_name]['schools_count'] += 1
                        elif amenity in ['hospital', 'clinic']:
                            city_data[city_name]['hospitals_count'] += 1
                
                # Add city data to results
                for city_info in city_data.values():
                    city_info['total_amenities'] = city_info['schools_count'] + city_info['hospitals_count']
                    all_osm_data.append(city_info)
                
                total_schools = sum(city['schools_count'] for city in city_data.values())
                total_hospitals = sum(city['hospitals_count'] for city in city_data.values())
                total_cities = len(city_data)
                
                print(f"    ✅ {country['name']}: {total_schools} schools, {total_hospitals} hospitals across {total_cities} cities")
            else:
                print(f"    ⚠️  {country['name']}: No data available")
                
        except Exception as e:
            print(f"    ❌ {country['name']}: Error - {str(e)[:50]}...")
        
        time.sleep(1)  # Rate limiting for Overpass API
    
    if all_osm_data:
        df = pd.DataFrame(all_osm_data)
        print(f"  ✅ Total OSM Data: {len(df)} countries")
        return df
    else:
        return pd.DataFrame()

def join_world_bank_osm_data(wb_data, osm_data):
    """
    Join World Bank data with OpenStreetMap data using country codes
    Filter to countries that have OSM data
    """
    print("🔗 Joining World Bank and OpenStreetMap data...")
    
    if wb_data.empty or osm_data.empty:
        print("  ⚠️  Cannot join: One or both datasets are empty")
        return pd.DataFrame()
    
    try:
        # Filter OSM data to countries with data
        osm_with_data = osm_data[osm_data['total_amenities'] > 0].copy()
        print(f"  📊 Countries with OSM data: {osm_with_data['country_iso'].nunique()}")
        print(f"  🏙️ Cities with OSM data: {len(osm_with_data)}")
        
        if osm_with_data.empty:
            print("  ⚠️  No countries with OSM data found")
            return pd.DataFrame()
        
        # Get list of countries that have OSM data
        countries_with_osm = osm_with_data['country_iso'].unique()
        print(f"  🌍 Countries with data: {list(countries_with_osm)}")
        
        # Filter World Bank data to countries with OSM data
        wb_filtered = wb_data[wb_data['countryiso3code'].isin(countries_with_osm)].copy()
        print(f"  📈 World Bank records for countries with OSM data: {len(wb_filtered)}")
        
        # Prepare data for joining
        wb_join = wb_filtered.copy()
        wb_join['country_iso'] = wb_join['countryiso3code']
        
        # Aggregate OSM data by country (sum across cities)
        osm_country_agg = osm_with_data.groupby('country_iso').agg({
            'schools_count': 'sum',
            'hospitals_count': 'sum',
            'total_amenities': 'sum',
            'city_name': 'count'  # Count of cities
        }).reset_index()
        osm_country_agg.rename(columns={'city_name': 'cities_count'}, inplace=True)
        
        # Join on country ISO codes
        joined_data = pd.merge(
            wb_join, 
            osm_country_agg, 
            on='country_iso', 
            how='left'
        )
        
        # Fill NaN values (shouldn't happen since we filtered)
        joined_data['schools_count'] = joined_data['schools_count'].fillna(0)
        joined_data['hospitals_count'] = joined_data['hospitals_count'].fillna(0)
        joined_data['total_amenities'] = joined_data['total_amenities'].fillna(0)
        joined_data['cities_count'] = joined_data['cities_count'].fillna(0)
        
        print(f"  ✅ Joined data: {len(joined_data)} records")
        print(f"  📊 Countries in final dataset: {joined_data['country_iso'].nunique()}")
        
        return joined_data
        
    except Exception as e:
        print(f"  ❌ Join failed: {str(e)[:50]}...")
        return pd.DataFrame()

def create_city_level_data(wb_data, osm_data):
    """
    Create city-level dataset by joining World Bank country data with OSM city data
    """
    print("🏙️ Creating city-level dataset...")
    
    if wb_data.empty or osm_data.empty:
        print("  ⚠️  Cannot create city data: One or both datasets are empty")
        return pd.DataFrame()
    
    try:
        # Filter OSM data to cities with data
        osm_cities = osm_data[osm_data['total_amenities'] > 0].copy()
        print(f"  🏙️ Cities with OSM data: {len(osm_cities)}")
        
        if osm_cities.empty:
            print("  ⚠️  No cities with OSM data found")
            return pd.DataFrame()
        
        # Get unique countries from OSM data
        countries_with_osm = osm_cities['country_iso'].unique()
        
        # Filter World Bank data to countries with OSM data
        wb_filtered = wb_data[wb_data['countryiso3code'].isin(countries_with_osm)].copy()
        
        # Create city-level dataset by joining OSM city data with WB country data
        city_data = []
        
        for _, city_row in osm_cities.iterrows():
            # Find matching WB data for this country
            wb_country_data = wb_filtered[wb_filtered['countryiso3code'] == city_row['country_iso']]
            
            if not wb_country_data.empty:
                # Take the most recent year of WB data for this country
                latest_wb = wb_country_data.loc[wb_country_data['date'].idxmax()]
                
                # Create city record
                city_record = {
                    'city_name': city_row['city_name'],
                    'country_name': city_row['country_name'],
                    'country_code': city_row['country_code'],
                    'country_iso': city_row['country_iso'],
                    'latitude': city_row['latitude'],
                    'longitude': city_row['longitude'],
                    'schools_count': city_row['schools_count'],
                    'hospitals_count': city_row['hospitals_count'],
                    'total_amenities': city_row['total_amenities'],
                    # Add WB data
                    'wb_date': latest_wb['date'],
                    'total_population': latest_wb.get('total_population', 0),
                    'urban_population': latest_wb.get('urban_population', 0),
                    'gdp_per_capita_current_usd': latest_wb.get('gdp_per_capita_current_usd', 0),
                    'life_expectancy_at_birth': latest_wb.get('life_expectancy_at_birth', 0),
                    'access_to_electricity_pct': latest_wb.get('access_to_electricity_pct', 0),
                    'hospital_beds_per_1000': latest_wb.get('hospital_beds_per_1000', 0),
                    'physicians_per_1000': latest_wb.get('physicians_per_1000', 0)
                }
                
                city_data.append(city_record)
        
        if city_data:
            city_df = pd.DataFrame(city_data)
            print(f"  ✅ City-level dataset: {len(city_df)} cities")
            print(f"  🌍 Countries represented: {city_df['country_iso'].nunique()}")
            return city_df
        else:
            print("  ⚠️  No city-level data created")
            return pd.DataFrame()
            
    except Exception as e:
        print(f"  ❌ City-level data creation failed: {str(e)[:50]}...")
        return pd.DataFrame()

def display_dataset_summary(datasets):
    """Display a summary of all collected datasets"""
    print("\n================================================================================")
    print("📊 DATASET SUMMARY")
    print("================================================================================")
    
    total_records = 0
    for name, df in datasets.items():
        if not df.empty:
            print(f"\n📁 {name.upper()}:")
            print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")
            print(f"   Columns: {list(df.columns)}")
            print(f"   Sample data:")
            print(df.head(3).to_string())
            total_records += len(df)
        else:
            print(f"\n📁 {name.upper()}: No data available")
    
    print(f"\n📈 TOTAL RECORDS: {total_records:,}")
    print("="*80)

def save_datasets(datasets):
    """Save datasets to files"""
    print("\n💾 Saving datasets...")
    
    # Create dedicated datasets folder
    datasets_folder = 'datasets'
    os.makedirs(datasets_folder, exist_ok=True)
    
    # Also create data folders for compatibility
    os.makedirs('data/raw', exist_ok=True)
    os.makedirs('data/processed', exist_ok=True)
    
    saved_files = []
    
    for name, df in datasets.items():
        if not df.empty:
            # Save to dedicated datasets folder
            csv_file = f'{datasets_folder}/{name}.csv'
            df.to_csv(csv_file, index=False)
            saved_files.append(csv_file)
            print(f"  ✅ {name}: Saved to {csv_file}")
            
            # Also save to data/raw for compatibility
            backup_file = f'data/raw/{name}.csv'
            df.to_csv(backup_file, index=False)
    
    # Create a combined CSV with all data
    print("\n📊 Creating combined dataset...")
    combined_data = []
    
    for name, df in datasets.items():
        if not df.empty:
            # Add source column to identify dataset
            df_copy = df.copy()
            df_copy['data_source'] = name
            combined_data.append(df_copy)
    
    if combined_data:
        combined_df = pd.concat(combined_data, ignore_index=True)
        combined_file = f'{datasets_folder}/all_datasets_combined.csv'
        combined_df.to_csv(combined_file, index=False)
        saved_files.append(combined_file)
        print(f"  ✅ Combined dataset: Saved to {combined_file}")
    
    # Save as pickle for Python compatibility
    pickle_file = f'{datasets_folder}/all_datasets.pkl'
    pd.to_pickle(datasets, pickle_file)
    saved_files.append(pickle_file)
    print(f"  ✅ Python pickle: Saved to {pickle_file}")
    
    # Create a summary file
    create_summary_file(datasets, datasets_folder)
    
    return saved_files

def create_summary_file(datasets, datasets_folder):
    """Create a summary file with dataset information"""
    summary_file = f'{datasets_folder}/dataset_summary.txt'
    
    with open(summary_file, 'w') as f:
        f.write("WORLD BANK + OPENSTREETMAP DATA - DATASET SUMMARY\n")
        f.write("=" * 60 + "\n")
        f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("Focus: EU Countries Only\n\n")
        
        total_records = 0
        for name, df in datasets.items():
            if not df.empty:
                f.write(f"DATASET: {name.upper()}\n")
                f.write(f"  Records: {len(df):,}\n")
                f.write(f"  Columns: {len(df.columns)}\n")
                f.write(f"  File: {name}.csv\n")
                f.write(f"  Columns: {', '.join(df.columns)}\n\n")
                total_records += len(df)
            else:
                f.write(f"DATASET: {name.upper()}\n")
                f.write(f"  Status: No data available\n\n")
        
        f.write(f"TOTAL RECORDS: {total_records:,}\n")
        f.write(f"TOTAL DATASETS: {len([d for d in datasets.values() if not d.empty])}\n")
    
    print(f"  ✅ Summary file: Saved to {summary_file}")

def main():
    """Main function to collect and display World Bank + OpenStreetMap data"""
    print("🌍 WORLD BANK + OPENSTREETMAP DATA COLLECTOR")
    print("="*60)
    print(f"Analysis Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    datasets = {}
    
    # 1. World Bank Data (EU countries only)
    print("📊 Step 1: Collecting World Bank Data for EU Countries...")
    try:
        # Focus on EU countries for World Bank data
        eu_countries_wb = ['AUT', 'BEL', 'BGR', 'HRV', 'CYP', 'CZE', 'DNK', 'EST', 'FIN', 'FRA', 'DEU', 'GRC', 'HUN', 'IRL', 'ITA', 'LVA', 'LTU', 'LUX', 'MLT', 'NLD', 'POL', 'PRT', 'ROU', 'SVK', 'SVN', 'ESP', 'SWE', 'GBR']
        wb_data = get_world_bank_data(countries=eu_countries_wb)
        datasets['world_bank'] = wb_data
    except Exception as e:
        print(f"❌ World Bank data failed: {e}")
        datasets['world_bank'] = pd.DataFrame()
    
    # 2. OpenStreetMap Data (EU countries)
    print("\n🗺️ Step 2: Collecting OpenStreetMap Data for EU Countries...")
    try:
        osm_data = get_osm_data_eu_countries()
        datasets['osm_data'] = osm_data
    except Exception as e:
        print(f"❌ OpenStreetMap data failed: {e}")
        datasets['osm_data'] = pd.DataFrame()
    
    # 3. Join the datasets (country-level)
    print("\n🔗 Step 3: Joining World Bank and OpenStreetMap data...")
    try:
        joined_data = join_world_bank_osm_data(datasets['world_bank'], datasets['osm_data'])
        datasets['combined_data'] = joined_data
    except Exception as e:
        print(f"❌ Data joining failed: {e}")
        datasets['combined_data'] = pd.DataFrame()
    
    # 4. Create city-level dataset
    print("\n🏙️ Step 4: Creating city-level dataset...")
    try:
        city_data = create_city_level_data(datasets['world_bank'], datasets['osm_data'])
        datasets['city_data'] = city_data
    except Exception as e:
        print(f"❌ City-level data creation failed: {e}")
        datasets['city_data'] = pd.DataFrame()
    
    # Display summary
    display_dataset_summary(datasets)
    
    # Save datasets
    saved_files = save_datasets(datasets)
    
    print("\n📁 FILES CREATED:")
    print("-" * 40)
    for file in saved_files:
        print(f"  📄 {file}")
    
    print("\n🎯 NEXT STEPS:")
    print("1. View individual CSV files in datasets/ folder")
    print("2. Check datasets/dataset_summary.txt for overview")
    print("3. Run: python main.py (for full analysis)")
    print("4. Launch dashboard: streamlit run dashboard/app.py")
    print("\n📊 DATA JOINING SUMMARY:")
    if not datasets['combined_data'].empty:
        print(f"  ✅ Combined dataset: {len(datasets['combined_data'])} records")
        print(f"  🌍 Countries with both WB and OSM data: {len(datasets['combined_data'][datasets['combined_data']['total_amenities'] > 0])}")
        print(f"  📈 Total amenities found: {datasets['combined_data']['total_amenities'].sum()}")
    else:
        print("  ⚠️  No combined data available")

if __name__ == "__main__":
    main()