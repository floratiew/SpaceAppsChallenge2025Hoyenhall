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
        # Focused list of key indicators matching api_collector.py + additional useful ones
        indicators = [
            # Core population indicators (from api_collector.py)
            'SP.POP.TOTL',      # Total population
            'SP.URB.TOTL',      # Urban population
            'SP.URB.GROW',      # Urban population growth
            'SP.URB.TOTL.IN.ZS', # Urban population (% of total)
            'SP.POP.GROW',      # Population growth (annual %)
            'SP.DYN.LE00.IN',   # Life expectancy at birth
            
            # Core economic indicators (from api_collector.py)
            'NY.GDP.MKTP.CD',   # GDP (current US$)
            'NY.GDP.PCAP.CD',   # GDP per capita (current US$)
            'NY.GDP.MKTP.KD.ZG', # GDP growth (annual %)
            
            # Infrastructure indicators (from api_collector.py)
            'EG.USE.ELEC.KH.PC', # Electric power consumption (kWh per capita)
            'EG.ELC.ACCS.ZS',   # Access to electricity (% of population)
            
            # Water and sanitation (from api_collector.py)
            'SH.H2O.BASW.ZS',   # Access to basic drinking water services (% of population)
            'SH.STA.BASS.ZS',   # Access to basic sanitation services (% of population)
            'ER.H2O.INTR.PC',   # Renewable internal freshwater per capita (from api_collector.py)
            
            # Health indicators
            'SH.MED.BEDS.ZS',   # Hospital beds (per 1,000 people)
            'SH.MED.PHYS.ZS',   # Physicians (per 1,000 people)
            
            # Education indicators
            'SE.ADT.LITR.ZS',   # Literacy rate, adult total (% of people ages 15 and above)
            'SE.PRM.NENR',      # School enrollment, primary (% net)
            
            # Environmental indicators (from api_collector.py)
            'EN.ATM.CO2E.PC',   # CO2 emissions (metric tons per capita)
            
            # Land area (from api_collector.py)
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
    if 'country' in df.columns and isinstance(df.iloc[0]['country'], dict):
        df['country'] = df['country'].apply(lambda x: x.get('value', '') if isinstance(x, dict) else x)
    if 'countryiso3code' in df.columns and pd.isna(df.iloc[0]['countryiso3code']):
        # Try to get from country dict if available
        pass
    
    # Pivot to have indicators as columns
    df_pivot = df.pivot_table(
        index=['country', 'countryiso3code', 'date'],
        columns='indicator',
        values='value',
        aggfunc='mean'  # In case of duplicates
    ).reset_index()
    
    # Rename columns for clarity - matching api_collector.py naming conventions
    column_mapping = {
        # Core indicators from api_collector.py (using same names for consistency)
        'SP.POP.TOTL': 'total_population',
        'SP.URB.TOTL': 'urban_population', 
        'SP.URB.GROW': 'urban_growth_rate',
        'NY.GDP.MKTP.CD': 'gdp_usd',  # Changed to match api_collector.py
        'EG.USE.ELEC.KH.PC': 'electricity_consumption_per_capita',  # Changed to match api_collector.py
        'SH.H2O.BASW.ZS': 'access_to_water_pct',  # Changed to match api_collector.py
        'EN.ATM.CO2E.PC': 'co2_per_capita',  # Changed to match api_collector.py
        'AG.LND.TOTL.K2': 'land_area_km2',  # Changed to match api_collector.py
        'ER.H2O.INTR.PC': 'renewable_water_per_capita',  # Added from api_collector.py
        
        # Additional indicators with descriptive names
        'SP.URB.TOTL.IN.ZS': 'urban_population_pct',
        'SP.POP.GROW': 'population_growth_annual_pct',
        'SP.DYN.LE00.IN': 'life_expectancy_at_birth',
        'NY.GDP.PCAP.CD': 'gdp_per_capita_current_usd',
        'NY.GDP.MKTP.KD.ZG': 'gdp_growth_annual_pct',
        'EG.ELC.ACCS.ZS': 'access_to_electricity_pct',
        'SH.STA.BASS.ZS': 'access_to_basic_sanitation_pct',
        'SH.MED.BEDS.ZS': 'hospital_beds_per_1000',
        'SH.MED.PHYS.ZS': 'physicians_per_1000',
        'SE.ADT.LITR.ZS': 'adult_literacy_rate_pct',
        'SE.PRM.NENR': 'primary_school_enrollment_net_pct',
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
    Fetch infrastructure data for MAJOR cities in EU countries 
    Focus: Target major cities and urban centers for more focused analysis
    """
    print("🗺️ Fetching Major Cities Infrastructure Data for EU Countries...")
    print("   🎯 Focus: Major cities and urban centers (capitals + largest cities)")
    
    # EU countries with their major cities (capital + largest urban centers)
    eu_countries = [
        {'name': 'Austria', 'code': 'AT', 'iso': 'AUT', 
         'major_cities': ['Wien', 'Vienna', 'Graz', 'Linz', 'Salzburg', 'Innsbruck', 'Klagenfurt']},
        {'name': 'Belgium', 'code': 'BE', 'iso': 'BEL', 
         'major_cities': ['Brussels', 'Bruxelles', 'Antwerp', 'Antwerpen', 'Ghent', 'Gent', 'Charleroi', 'Liège', 'Bruges', 'Brugge']},
        {'name': 'Bulgaria', 'code': 'BG', 'iso': 'BGR', 
         'major_cities': ['Sofia', 'Plovdiv', 'Varna', 'Burgas', 'Ruse', 'Stara Zagora']},
        {'name': 'Croatia', 'code': 'HR', 'iso': 'HRV', 
         'major_cities': ['Zagreb', 'Split', 'Rijeka', 'Osijek', 'Zadar', 'Pula']},
        {'name': 'Cyprus', 'code': 'CY', 'iso': 'CYP', 
         'major_cities': ['Nicosia', 'Limassol', 'Larnaca', 'Paphos']},
        {'name': 'Czech Republic', 'code': 'CZ', 'iso': 'CZE', 
         'major_cities': ['Prague', 'Praha', 'Brno', 'Ostrava', 'Plzen', 'Liberec', 'Olomouc']},
        {'name': 'Denmark', 'code': 'DK', 'iso': 'DNK', 
         'major_cities': ['Copenhagen', 'København', 'Aarhus', 'Odense', 'Aalborg', 'Esbjerg']},
        {'name': 'Estonia', 'code': 'EE', 'iso': 'EST', 
         'major_cities': ['Tallinn', 'Tartu', 'Narva', 'Pärnu']},
        {'name': 'Finland', 'code': 'FI', 'iso': 'FIN', 
         'major_cities': ['Helsinki', 'Espoo', 'Tampere', 'Vantaa', 'Oulu', 'Turku']},
        {'name': 'France', 'code': 'FR', 'iso': 'FRA', 
         'major_cities': ['Paris', 'Marseille', 'Lyon', 'Toulouse', 'Nice', 'Nantes', 'Strasbourg', 'Montpellier', 'Bordeaux', 'Lille']},
        {'name': 'Germany', 'code': 'DE', 'iso': 'DEU', 
         'major_cities': ['Berlin', 'Hamburg', 'München', 'Munich', 'Köln', 'Cologne', 'Frankfurt', 'Stuttgart', 'Düsseldorf', 'Dortmund', 'Essen', 'Leipzig', 'Bremen', 'Dresden', 'Hannover']},
        {'name': 'Greece', 'code': 'GR', 'iso': 'GRC', 
         'major_cities': ['Athens', 'Athina', 'Thessaloniki', 'Patras', 'Heraklion', 'Larissa', 'Volos']},
        {'name': 'Hungary', 'code': 'HU', 'iso': 'HUN', 
         'major_cities': ['Budapest', 'Debrecen', 'Szeged', 'Miskolc', 'Pécs', 'Győr']},
        {'name': 'Ireland', 'code': 'IE', 'iso': 'IRL', 
         'major_cities': ['Dublin', 'Cork', 'Limerick', 'Galway', 'Waterford']},
        {'name': 'Italy', 'code': 'IT', 'iso': 'ITA', 
         'major_cities': ['Rome', 'Roma', 'Milan', 'Milano', 'Naples', 'Napoli', 'Turin', 'Torino', 'Palermo', 'Genoa', 'Genova', 'Bologna', 'Florence', 'Firenze', 'Bari', 'Catania', 'Venice', 'Venezia']},
        {'name': 'Latvia', 'code': 'LV', 'iso': 'LVA', 
         'major_cities': ['Riga', 'Daugavpils', 'Liepāja', 'Jelgava']},
        {'name': 'Lithuania', 'code': 'LT', 'iso': 'LTU', 
         'major_cities': ['Vilnius', 'Kaunas', 'Klaipėda', 'Šiauliai', 'Panevėžys']},
        {'name': 'Luxembourg', 'code': 'LU', 'iso': 'LUX', 
         'major_cities': ['Luxembourg', 'Esch-sur-Alzette', 'Differdange', 'Dudelange']},
        {'name': 'Malta', 'code': 'MT', 'iso': 'MLT', 
         'major_cities': ['Valletta', 'Birkirkara', 'Qormi', 'Mosta', 'Żabbar']},
        {'name': 'Netherlands', 'code': 'NL', 'iso': 'NLD', 
         'major_cities': ['Amsterdam', 'Rotterdam', 'The Hague', 'Den Haag', 'Utrecht', 'Eindhoven', 'Tilburg', 'Groningen', 'Almere', 'Breda']},
        {'name': 'Poland', 'code': 'PL', 'iso': 'POL', 
         'major_cities': ['Warsaw', 'Warszawa', 'Kraków', 'Cracow', 'Łódź', 'Wrocław', 'Poznań', 'Gdańsk', 'Szczecin', 'Bydgoszcz', 'Lublin']},
        {'name': 'Portugal', 'code': 'PT', 'iso': 'PRT', 
         'major_cities': ['Lisbon', 'Lisboa', 'Porto', 'Amadora', 'Braga', 'Setúbal', 'Coimbra']},
        {'name': 'Romania', 'code': 'RO', 'iso': 'ROU', 
         'major_cities': ['Bucharest', 'București', 'Cluj-Napoca', 'Timișoara', 'Iași', 'Constanța', 'Craiova', 'Brașov', 'Galați']},
        {'name': 'Slovakia', 'code': 'SK', 'iso': 'SVK', 
         'major_cities': ['Bratislava', 'Košice', 'Prešov', 'Žilina', 'Banská Bystrica', 'Nitra']},
        {'name': 'Slovenia', 'code': 'SI', 'iso': 'SVN', 
         'major_cities': ['Ljubljana', 'Maribor', 'Celje', 'Kranj', 'Velenje']},
        {'name': 'Spain', 'code': 'ES', 'iso': 'ESP', 
         'major_cities': ['Madrid', 'Barcelona', 'Valencia', 'Seville', 'Sevilla', 'Zaragoza', 'Málaga', 'Murcia', 'Palma', 'Las Palmas', 'Bilbao', 'Alicante', 'Valladolid']},
        {'name': 'Sweden', 'code': 'SE', 'iso': 'SWE', 
         'major_cities': ['Stockholm', 'Gothenburg', 'Göteborg', 'Malmö', 'Uppsala', 'Västerås', 'Örebro', 'Linköping']},
        {'name': 'United Kingdom', 'code': 'GB', 'iso': 'GBR', 
         'major_cities': ['London', 'Birmingham', 'Manchester', 'Glasgow', 'Liverpool', 'Leeds', 'Sheffield', 'Edinburgh', 'Bristol', 'Cardiff', 'Belfast']},
        {'name': 'Norway', 'code': 'NO', 'iso': 'NOR', 
         'major_cities': ['Oslo', 'Bergen', 'Stavanger', 'Trondheim', 'Drammen', 'Fredrikstad', 'Kristiansand', 'Sandnes', 'Tromsø', 'Sarpsborg']}
    ]
    
    all_osm_data = []
    overpass_url = "http://overpass-api.de/api/interpreter"
    
    for country in eu_countries:
        print(f"  📡 Fetching data for {country['name']} ({country['code']})...")
        
        try:
            # Enhanced query to get schools and hospitals with better city/location information
            overpass_query = f"""
            [out:json][timeout:45];
            (
              area["ISO3166-1"="{country['code']}"]["admin_level"="2"]->.country;
              (
                node["amenity"~"^(school|hospital|clinic|university|college|kindergarten|doctors)$"](area.country);
                way["amenity"~"^(school|hospital|clinic|university|college|kindergarten|doctors)$"](area.country);
                relation["amenity"~"^(school|hospital|clinic|university|college|kindergarten|doctors)$"](area.country);
              );
            );
            out center meta;
            """
            
            response = requests.post(overpass_url, data=overpass_query)
            response.raise_for_status()
            
            data = response.json()
            
            # Debug: Print what we got
            print(f"    🔍 Got {len(data.get('elements', []))} infrastructure elements for {country['name']}")
            
            if 'elements' in data and data['elements']:
                # Process city-level data with better city name extraction
                city_data = {}
                
                for element in data['elements']:
                    if 'tags' in element and 'amenity' in element['tags']:
                        amenity = element['tags']['amenity']
                        
                        # Enhanced city name extraction - try multiple address fields
                        city_name = None
                        facility_name = element['tags'].get('name', '').strip()
                        
                        # Priority order for city name extraction - ONLY use proper address fields
                        city_fields = ['addr:city', 'addr:town', 'addr:village']
                        
                        for field in city_fields:
                            if element['tags'].get(field):
                                city_name = element['tags'][field].strip()
                                break
                        
                        # Skip this facility if no proper city address is found
                        # This prevents facility names from being used as city names
                        if not city_name:
                            continue
                        
                        # Additional validation: skip if city name looks like a facility name
                        facility_keywords = ['schule', 'kindergarten', 'hospital', 'krankenhaus', 'klinik', 'ambulatorium', 'volksschule', 'hauptschule', 'mittelschule', 'gymnasium']
                        if any(keyword.lower() in city_name.lower() for keyword in facility_keywords):
                            continue
                        
                        # MAJOR CITY FILTER: Only include facilities from major cities
                        is_major_city = False
                        for major_city in country['major_cities']:
                            if major_city.lower() in city_name.lower() or city_name.lower() in major_city.lower():
                                city_name = major_city  # Standardize to the major city name
                                is_major_city = True
                                break
                        
                        # Skip facilities not in major cities
                        if not is_major_city:
                            continue
                        
                        # Clean city name
                        city_name = city_name[:50]  # Limit length
                        
                        # Get coordinates (use center for ways/relations)
                        lat = element.get('lat', element.get('center', {}).get('lat', 0))
                        lon = element.get('lon', element.get('center', {}).get('lon', 0))
                        
                        # Initialize city data if not exists
                        if city_name not in city_data:
                            city_data[city_name] = {
                                'city_name': city_name,
                                'country_name': country['name'],
                                'country_code': country['code'],
                                'country_iso': country['iso'],
                                'schools_count': 0,
                                'hospitals_count': 0,
                                'universities_count': 0,
                                'kindergartens_count': 0,
                                'clinics_count': 0,
                                'doctors_count': 0,
                                'latitude': lat,
                                'longitude': lon,
                                'facility_names': []  # Store names of facilities
                            }
                        
                        # Count facilities by type
                        facility_name = element['tags'].get('name', f'{amenity.title()}')
                        city_data[city_name]['facility_names'].append(f"{amenity}: {facility_name}")
                        
                        if amenity in ['school', 'kindergarten']:
                            if amenity == 'school':
                                city_data[city_name]['schools_count'] += 1
                            else:
                                city_data[city_name]['kindergartens_count'] += 1
                        elif amenity in ['hospital', 'clinic', 'doctors']:
                            if amenity == 'hospital':
                                city_data[city_name]['hospitals_count'] += 1
                            elif amenity == 'clinic':
                                city_data[city_name]['clinics_count'] += 1
                            else:
                                city_data[city_name]['doctors_count'] += 1
                        elif amenity in ['university', 'college']:
                            city_data[city_name]['universities_count'] += 1
                
                # Process and add city data to results (no minimum threshold - we're targeting specific major cities)
                for city_info in city_data.values():
                    # Calculate totals
                    city_info['total_educational'] = (city_info['schools_count'] + 
                                                     city_info['universities_count'] + 
                                                     city_info['kindergartens_count'])
                    city_info['total_healthcare'] = (city_info['hospitals_count'] + 
                                                    city_info['clinics_count'] + 
                                                    city_info['doctors_count'])
                    city_info['total_amenities'] = city_info['total_educational'] + city_info['total_healthcare']
                    
                    # Include all major cities (even if they have few facilities in OSM data)
                    # Convert facility names to summary string (first 5 facilities)
                    if city_info['facility_names']:
                        city_info['sample_facilities'] = '; '.join(city_info['facility_names'][:5])
                        if len(city_info['facility_names']) > 5:
                            city_info['sample_facilities'] += f" ... and {len(city_info['facility_names'])-5} more"
                    else:
                        city_info['sample_facilities'] = ""
                    
                    # Remove the list to avoid JSON issues
                    del city_info['facility_names']
                    
                    all_osm_data.append(city_info)
                
                # Enhanced summary statistics
                total_schools = sum(city['schools_count'] for city in city_data.values())
                total_hospitals = sum(city['hospitals_count'] for city in city_data.values())
                total_universities = sum(city['universities_count'] for city in city_data.values())
                total_clinics = sum(city['clinics_count'] for city in city_data.values())
                total_cities = len(city_data)
                
                print(f"    ✅ {country['name']}: {total_cities} cities found")
                print(f"       📚 Educational: {total_schools} schools, {total_universities} universities")
                print(f"       🏥 Healthcare: {total_hospitals} hospitals, {total_clinics} clinics")
            else:
                print(f"    ⚠️  {country['name']}: No data available")
                
        except Exception as e:
            print(f"    ❌ {country['name']}: Error - {str(e)[:50]}...")
        
        time.sleep(1)  # Rate limiting for Overpass API
    
    if all_osm_data:
        df = pd.DataFrame(all_osm_data)
        
        # Create summary statistics
        total_cities = len(df)
        countries_with_data = df['country_iso'].nunique()
        total_educational = df['total_educational'].sum()
        total_healthcare = df['total_healthcare'].sum()
        
        print(f"  ✅ COMPREHENSIVE CITY DATA COLLECTED:")
        print(f"     🌍 {countries_with_data} countries processed")
        print(f"     🏙️ {total_cities:,} cities with infrastructure data")
        print(f"     📚 {total_educational:,} educational facilities")
        print(f"     🏥 {total_healthcare:,} healthcare facilities")
        print(f"     📊 Total facilities: {total_educational + total_healthcare:,}")
        
        return df
    else:
        print("  ⚠️  No city-level infrastructure data collected")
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
    Enhanced with population distribution and land size estimates
    """
    print("🏙️ Creating enhanced city-level dataset with population and land data...")
    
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
        
        # Calculate population distribution for each country
        country_city_counts = osm_cities.groupby('country_iso').size()
        
        for _, city_row in osm_cities.iterrows():
            # Find matching WB data for this country
            wb_country_data = wb_filtered[wb_filtered['countryiso3code'] == city_row['country_iso']]
            
            if not wb_country_data.empty:
                # Take the most recent year of WB data for this country
                latest_wb = wb_country_data.loc[wb_country_data['date'].idxmax()]
                
                # Calculate estimated city population based on infrastructure density
                country_urban_pop = latest_wb.get('urban_population', 0)
                country_total_pop = latest_wb.get('total_population', 0)
                country_land_area = latest_wb.get('land_area_km2', 0)
                
                # Estimate city population based on infrastructure facilities
                city_amenities = city_row['total_amenities']
                country_total_amenities = osm_cities[osm_cities['country_iso'] == city_row['country_iso']]['total_amenities'].sum()
                
                # Population estimation based on infrastructure share
                if country_total_amenities > 0 and country_urban_pop > 0:
                    estimated_city_population = (city_amenities / country_total_amenities) * country_urban_pop
                else:
                    estimated_city_population = 0
                
                # Estimate city land area (assuming urban density varies by infrastructure)
                # Higher infrastructure density = smaller area per capita
                if estimated_city_population > 0 and country_land_area > 0:
                    # Estimate based on infrastructure density - more facilities = more dense = smaller area per person
                    facilities_per_1000_pop = (city_amenities / max(estimated_city_population, 1)) * 1000
                    # Urban areas typically use 0.01-0.1% of country land area per 1000 people
                    urban_density_factor = min(max(facilities_per_1000_pop / 100, 0.5), 2.0)  # Density multiplier
                    estimated_city_area_km2 = (estimated_city_population / country_total_pop) * country_land_area * (1/urban_density_factor)
                else:
                    estimated_city_area_km2 = 0
                
                # Calculate population density
                if estimated_city_area_km2 > 0:
                    population_density = estimated_city_population / estimated_city_area_km2
                else:
                    population_density = 0
                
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
                    
                    # Enhanced population and land data
                    'estimated_population': estimated_city_population,
                    'estimated_area_km2': estimated_city_area_km2,
                    'population_density_per_km2': population_density,
                    'population_share_of_country': (estimated_city_population / max(country_total_pop, 1)) * 100,
                    'urban_population_share': (estimated_city_population / max(country_urban_pop, 1)) * 100 if country_urban_pop > 0 else 0,
                    
                    # Infrastructure ratios
                    'facilities_per_1000_people': (city_amenities / max(estimated_city_population, 1)) * 1000,
                    'schools_per_1000_people': (city_row['schools_count'] / max(estimated_city_population, 1)) * 1000,
                    'hospitals_per_1000_people': (city_row['hospitals_count'] / max(estimated_city_population, 1)) * 1000,
                    
                    # Add WB country data for context
                    'wb_date': latest_wb['date'],
                    'country_total_population': latest_wb.get('total_population', 0),
                    'country_urban_population': latest_wb.get('urban_population', 0),
                    'country_land_area_km2': latest_wb.get('land_area_km2', 0),
                    'gdp_per_capita_current_usd': latest_wb.get('gdp_per_capita_current_usd', 0),
                    'life_expectancy_at_birth': latest_wb.get('life_expectancy_at_birth', 0),
                    'access_to_electricity_pct': latest_wb.get('access_to_electricity_pct', 0),
                    'hospital_beds_per_1000': latest_wb.get('hospital_beds_per_1000', 0),
                    'physicians_per_1000': latest_wb.get('physicians_per_1000', 0)
                }
                
                city_data.append(city_record)
        
        if city_data:
            city_df = pd.DataFrame(city_data)
            print(f"  ✅ Enhanced city-level dataset: {len(city_df)} cities")
            print(f"  🌍 Countries represented: {city_df['country_iso'].nunique()}")
            print(f"  👥 Total estimated urban population: {city_df['estimated_population'].sum():,.0f}")
            print(f"  🏞️ Total estimated urban area: {city_df['estimated_area_km2'].sum():,.1f} km²")
            return city_df
        else:
            print("  ⚠️  No city-level data created")
            return pd.DataFrame()
            
    except Exception as e:
        print(f"  ❌ City-level data creation failed: {str(e)[:50]}...")
        return pd.DataFrame()

def create_country_population_summary(city_df):
    """
    Create country-level summary of population and land distribution across cities
    """
    print("📊 Creating country-level population and land distribution summary...")
    
    if city_df.empty:
        print("  ⚠️  No city data available for aggregation")
        return pd.DataFrame()
    
    try:
        # Group by country and calculate aggregations
        country_summary = city_df.groupby(['country_iso', 'country_name']).agg({
            # Population aggregations
            'estimated_population': ['sum', 'mean', 'std', 'count'],
            'estimated_area_km2': ['sum', 'mean'],
            'population_density_per_km2': ['mean', 'median'],
            
            # Infrastructure aggregations
            'total_amenities': ['sum', 'mean'],
            'schools_count': 'sum',
            'hospitals_count': 'sum',
            'facilities_per_1000_people': 'mean',
            
            # Country totals (should be same for all cities in country)
            'country_total_population': 'first',
            'country_urban_population': 'first',
            'country_land_area_km2': 'first',
            'gdp_per_capita_current_usd': 'first'
        }).round(2)
        
        # Flatten column names
        country_summary.columns = [
            'total_cities_population', 'avg_city_population', 'city_population_std', 'cities_count',
            'total_cities_area_km2', 'avg_city_area_km2',
            'avg_population_density', 'median_population_density',
            'total_facilities', 'avg_facilities_per_city',
            'total_schools', 'total_hospitals',
            'avg_facilities_per_1000_people',
            'country_total_population', 'country_urban_population', 'country_land_area_km2',
            'gdp_per_capita_usd'
        ]
        
        # Calculate additional metrics
        country_summary['urban_coverage_pct'] = (country_summary['total_cities_population'] / 
                                               country_summary['country_urban_population'] * 100).round(1)
        country_summary['land_coverage_pct'] = (country_summary['total_cities_area_km2'] / 
                                              country_summary['country_land_area_km2'] * 100).round(3)
        country_summary['largest_city_population'] = city_df.groupby('country_iso')['estimated_population'].max()
        country_summary['population_concentration_index'] = (country_summary['largest_city_population'] / 
                                                           country_summary['total_cities_population'] * 100).round(1)
        
        # Reset index to make country columns regular columns
        country_summary = country_summary.reset_index()
        
        print(f"  ✅ Country summary created for {len(country_summary)} countries")
        print(f"  📊 Average cities per country: {country_summary['cities_count'].mean():.1f}")
        print(f"  👥 Average urban coverage: {country_summary['urban_coverage_pct'].mean():.1f}%")
        
        return country_summary
        
    except Exception as e:
        print(f"  ❌ Country summary creation failed: {str(e)[:50]}...")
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
        # Focus on EU countries + Norway for World Bank data
        eu_countries_wb = ['AUT', 'BEL', 'BGR', 'HRV', 'CYP', 'CZE', 'DNK', 'EST', 'FIN', 'FRA', 'DEU', 'GRC', 'HUN', 'IRL', 'ITA', 'LVA', 'LTU', 'LUX', 'MLT', 'NLD', 'POL', 'PRT', 'ROU', 'SVK', 'SVN', 'ESP', 'SWE', 'GBR', 'NOR']
        wb_data = get_world_bank_data(countries=eu_countries_wb)
        datasets['world_bank'] = wb_data
    except Exception as e:
        print(f"❌ World Bank data failed: {e}")
        datasets['world_bank'] = pd.DataFrame()
    
    # 2. Major Cities Infrastructure Data (Schools & Hospitals for EU major cities)
    print("\n🗺️ Step 2: Collecting Major Cities Infrastructure Data for EU Countries...")
    print("   🎯 Target: Major cities and urban centers (capitals + largest cities)")
    print("   🔍 Filtering: Only major cities, standardized city names")
    try:
        osm_data = get_osm_data_eu_countries()
        datasets['city_infrastructure'] = osm_data
    except Exception as e:
        print(f"❌ City infrastructure data failed: {e}")
        datasets['city_infrastructure'] = pd.DataFrame()
    
    # 3. Join the datasets (country-level summary)
    print("\n🔗 Step 3: Creating Country-Level Infrastructure Summary...")
    try:
        joined_data = join_world_bank_osm_data(datasets['world_bank'], datasets['city_infrastructure'])
        datasets['country_summary'] = joined_data
    except Exception as e:
        print(f"❌ Country summary creation failed: {e}")
        datasets['country_summary'] = pd.DataFrame()
    
    # 4. Create enriched city-level dataset with population and land data
    print("\n🏙️ Step 4: Enriching City Data with Population & Land Estimates...")
    try:
        city_data = create_city_level_data(datasets['world_bank'], datasets['city_infrastructure'])
        datasets['cities_with_population'] = city_data
    except Exception as e:
        print(f"❌ City data enrichment failed: {e}")
        datasets['cities_with_population'] = pd.DataFrame()
    
    # 5. Create country-level population and land distribution summary
    print("\n📊 Step 5: Creating Country Population & Land Distribution Summary...")
    try:
        if not datasets['cities_with_population'].empty:
            country_pop_summary = create_country_population_summary(datasets['cities_with_population'])
            datasets['country_population_summary'] = country_pop_summary
        else:
            print("  ⚠️  No city data available for country summary")
            datasets['country_population_summary'] = pd.DataFrame()
    except Exception as e:
        print(f"❌ Country population summary failed: {e}")
        datasets['country_population_summary'] = pd.DataFrame()
    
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
    print("\n📊 FINAL DATA SUMMARY:")
    if not datasets['city_infrastructure'].empty:
        city_df = datasets['city_infrastructure']
        print(f"  ✅ City Infrastructure Data: {len(city_df):,} cities collected")
        print(f"  🌍 Countries covered: {city_df['country_iso'].nunique()}")
        print(f"  📚 Total educational facilities: {city_df['total_educational'].sum():,}")
        print(f"  🏥 Total healthcare facilities: {city_df['total_healthcare'].sum():,}")
        
        # Show top cities by infrastructure
        top_cities = city_df.nlargest(5, 'total_amenities')[['city_name', 'country_name', 'total_amenities', 'schools_count', 'hospitals_count']]
        print(f"\n  🏆 TOP 5 CITIES BY INFRASTRUCTURE:")
        for _, city in top_cities.iterrows():
            print(f"     {city['city_name']}, {city['country_name']}: {city['total_amenities']} facilities ({city['schools_count']} schools, {city['hospitals_count']} hospitals)")
    
    if not datasets['cities_with_population'].empty:
        pop_df = datasets['cities_with_population']
        print(f"\n  👥 POPULATION & LAND DATA:")
        print(f"     🏙️ {len(pop_df):,} cities with population estimates")
        print(f"     👥 Total urban population: {pop_df['estimated_population'].sum():,.0f}")
        print(f"     🏞️ Total urban land area: {pop_df['estimated_area_km2'].sum():,.1f} km²")
        print(f"     🏘️ Average population density: {pop_df['population_density_per_km2'].mean():,.0f} people/km²")
        
        # Show top cities by population
        top_pop_cities = pop_df.nlargest(5, 'estimated_population')[['city_name', 'country_name', 'estimated_population', 'estimated_area_km2']]
        print(f"\n  🏆 TOP 5 CITIES BY ESTIMATED POPULATION:")
        for _, city in top_pop_cities.iterrows():
            print(f"     {city['city_name']}, {city['country_name']}: {city['estimated_population']:,.0f} people, {city['estimated_area_km2']:.1f} km²")
    
    if not datasets['country_population_summary'].empty:
        country_df = datasets['country_population_summary']
        print(f"\n  🌍 COUNTRY POPULATION SUMMARY:")
        print(f"     📊 {len(country_df)} countries analyzed")
        print(f"     🏙️ Average cities per country: {country_df['cities_count'].mean():.1f}")
        print(f"     � Average urban coverage: {country_df['urban_coverage_pct'].mean():.1f}% of country urban population")
        
        # Show countries with highest urban concentration
        top_countries = country_df.nlargest(3, 'population_concentration_index')[['country_name', 'cities_count', 'population_concentration_index']]
        print(f"\n  🏙️ MOST CONCENTRATED URBAN POPULATIONS:")
        for _, country in top_countries.iterrows():
            print(f"     {country['country_name']}: {country['population_concentration_index']:.1f}% in largest city ({country['cities_count']:.0f} cities total)")
            
    if not datasets['country_summary'].empty:
        print(f"\n  ✅ Country Summary: {len(datasets['country_summary'])} records with World Bank indicators")
    else:
        print("  ⚠️  No combined country data available")

if __name__ == "__main__":
    main()