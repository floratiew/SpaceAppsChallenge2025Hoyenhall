"""
Infrastructure and OpenStreetMap Data Collection

This module collects infrastructure data from OpenStreetMap and other sources
to assess current infrastructure capacity in cities.
"""

import requests
import pandas as pd
import geopandas as gpd
from typing import Dict, List, Tuple, Optional
import json
import time
import logging
from shapely.geometry import box, Point
import overpy

logger = logging.getLogger(__name__)

class InfrastructureDataCollector:
    """Collects infrastructure data from OpenStreetMap and other sources"""
    
    def __init__(self):
        self.overpass_api = overpy.Overpass()
        self.osm_base_url = "https://overpass-api.de/api/interpreter"
        
    def get_city_boundary(self, city_name: str, country: str) -> Optional[gpd.GeoDataFrame]:
        """
        Get city boundary from OpenStreetMap
        
        Args:
            city_name: Name of the city
            country: Country name
            
        Returns:
            GeoDataFrame with city boundary
        """
        query = f"""
        [out:json][timeout:25];
        (
          relation["name"="{city_name}"]["place"="city"]["admin_level"~"^[4-8]$"];
          relation["name"="{city_name}"]["boundary"="administrative"]["admin_level"~"^[4-8]$"];
        );
        out geom;
        """
        
        try:
            response = requests.post(self.osm_base_url, data=query)
            response.raise_for_status()
            
            data = response.json()
            if data['elements']:
                # Process the boundary data
                # This is a simplified version - in practice you'd need more robust geometry processing
                element = data['elements'][0]
                
                # Create a sample boundary (placeholder)
                bounds = self._extract_bounds_from_osm_data(element)
                geometry = box(*bounds)
                
                gdf = gpd.GeoDataFrame([{
                    'city': city_name,
                    'country': country,
                    'osm_id': element['id'],
                    'geometry': geometry
                }])
                
                return gdf
                
        except Exception as e:
            logger.error(f"Error fetching city boundary for {city_name}: {e}")
            
        return None
    
    def _extract_bounds_from_osm_data(self, element: Dict) -> Tuple[float, float, float, float]:
        """Extract bounding box from OSM element"""
        # Placeholder implementation
        # In practice, you'd extract coordinates from the geometry
        return (-74.1, 40.6, -73.9, 40.8)  # Example: NYC bounds
    
    def get_infrastructure_data(self, bbox: Tuple[float, float, float, float], 
                              infrastructure_types: List[str] = None) -> Dict[str, gpd.GeoDataFrame]:
        """
        Get infrastructure data within bounding box
        
        Args:
            bbox: (west, south, east, north) bounding box
            infrastructure_types: Types of infrastructure to collect
            
        Returns:
            Dictionary of GeoDataFrames for each infrastructure type
        """
        if infrastructure_types is None:
            infrastructure_types = [
                'hospitals', 'schools', 'roads', 'public_transport',
                'water_infrastructure', 'power_infrastructure', 'parks'
            ]
            
        infrastructure_data = {}
        
        for infra_type in infrastructure_types:
            try:
                logger.info(f"Collecting {infra_type} data...")
                gdf = self._get_infrastructure_by_type(bbox, infra_type)
                if gdf is not None and len(gdf) > 0:
                    infrastructure_data[infra_type] = gdf
                    
                time.sleep(1)  # Rate limiting
                
            except Exception as e:
                logger.error(f"Error collecting {infra_type} data: {e}")
        
        return infrastructure_data
    
    def _get_infrastructure_by_type(self, bbox: Tuple[float, float, float, float], 
                                  infra_type: str) -> Optional[gpd.GeoDataFrame]:
        """Get specific infrastructure type data"""
        
        queries = {
            'hospitals': """
                [out:json][timeout:25];
                (
                  node["amenity"="hospital"]({},{},{},{});
                  way["amenity"="hospital"]({},{},{},{});
                  relation["amenity"="hospital"]({},{},{},{});
                );
                out center;
            """,
            'schools': """
                [out:json][timeout:25];
                (
                  node["amenity"~"^(school|university|college)$"]({},{},{},{});
                  way["amenity"~"^(school|university|college)$"]({},{},{},{});
                );
                out center;
            """,
            'roads': """
                [out:json][timeout:25];
                (
                  way["highway"~"^(primary|secondary|trunk|motorway)$"]({},{},{},{});
                );
                out;
            """,
            'public_transport': """
                [out:json][timeout:25];
                (
                  node["public_transport"~"^(station|stop_position)$"]({},{},{},{});
                  node["railway"="station"]({},{},{},{});
                  node["amenity"="bus_station"]({},{},{},{});
                );
                out;
            """,
            'parks': """
                [out:json][timeout:25];
                (
                  way["leisure"="park"]({},{},{},{});
                  way["landuse"="recreation_ground"]({},{},{},{});
                );
                out;
            """,
        }
        
        if infra_type not in queries:
            logger.warning(f"No query defined for infrastructure type: {infra_type}")
            return None
            
        query = queries[infra_type].format(*bbox, *bbox, *bbox)
        
        try:
            response = requests.post(self.osm_base_url, data=query)
            response.raise_for_status()
            
            data = response.json()
            
            if not data['elements']:
                return None
                
            # Convert to GeoDataFrame
            features = []
            for element in data['elements']:
                feature = self._osm_element_to_feature(element, infra_type)
                if feature:
                    features.append(feature)
            
            if features:
                return gpd.GeoDataFrame(features)
            
        except Exception as e:
            logger.error(f"Error in OSM query for {infra_type}: {e}")
            
        return None
    
    def _osm_element_to_feature(self, element: Dict, infra_type: str) -> Optional[Dict]:
        """Convert OSM element to GeoDataFrame feature"""
        try:
            # Extract coordinates
            if element['type'] == 'node':
                lat, lon = element['lat'], element['lon']
                geometry = Point(lon, lat)
            elif element['type'] == 'way' and 'center' in element:
                lat, lon = element['center']['lat'], element['center']['lon']
                geometry = Point(lon, lat)
            else:
                return None
                
            # Extract tags
            tags = element.get('tags', {})
            
            feature = {
                'osm_id': element['id'],
                'osm_type': element['type'],
                'infrastructure_type': infra_type,
                'name': tags.get('name', 'Unknown'),
                'geometry': geometry
            }
            
            # Add type-specific attributes
            if infra_type == 'hospitals':
                feature['beds'] = tags.get('beds')
                feature['emergency'] = tags.get('emergency')
            elif infra_type == 'schools':
                feature['school_type'] = tags.get('amenity')
                feature['capacity'] = tags.get('capacity')
            elif infra_type == 'roads':
                feature['highway_type'] = tags.get('highway')
                feature['maxspeed'] = tags.get('maxspeed')
                
            return feature
            
        except Exception as e:
            logger.error(f"Error processing OSM element: {e}")
            return None
    
    def calculate_infrastructure_density(self, infrastructure_data: Dict[str, gpd.GeoDataFrame],
                                       area_km2: float) -> Dict[str, float]:
        """
        Calculate infrastructure density metrics
        
        Args:
            infrastructure_data: Dictionary of infrastructure GeoDataFrames
            area_km2: Area in square kilometers
            
        Returns:
            Dictionary of density metrics
        """
        density_metrics = {}
        
        for infra_type, gdf in infrastructure_data.items():
            count = len(gdf)
            density = count / area_km2
            
            density_metrics[f'{infra_type}_count'] = count
            density_metrics[f'{infra_type}_density_per_km2'] = density
            
        return density_metrics
    
    def assess_infrastructure_adequacy(self, city_data: pd.Series, 
                                     infrastructure_metrics: Dict[str, float]) -> Dict[str, str]:
        """
        Assess infrastructure adequacy based on population and WHO/UN standards
        
        Args:
            city_data: Series with city population and other data
            infrastructure_metrics: Infrastructure density metrics
            
        Returns:
            Dictionary of adequacy assessments
        """
        population = city_data.get('population', 0)
        
        # WHO/UN recommended standards (per 1000 people)
        standards = {
            'hospitals': 0.3,      # 0.3 hospitals per 1000 people
            'schools': 1.0,        # 1 school per 1000 people  
            'parks': 0.5,          # 0.5 parks per 1000 people
        }
        
        adequacy_assessment = {}
        
        for infra_type, standard in standards.items():
            count = infrastructure_metrics.get(f'{infra_type}_count', 0)
            
            if population > 0:
                current_ratio = (count / population) * 1000
                adequacy_ratio = current_ratio / standard
                
                if adequacy_ratio >= 1.0:
                    status = 'Adequate'
                elif adequacy_ratio >= 0.7:
                    status = 'Borderline'
                elif adequacy_ratio >= 0.4:
                    status = 'Insufficient'
                else:
                    status = 'Severely Inadequate'
                    
                adequacy_assessment[infra_type] = {
                    'status': status,
                    'current_ratio_per_1000': current_ratio,
                    'standard_ratio': standard,
                    'adequacy_score': min(adequacy_ratio, 2.0)  # Cap at 2.0
                }
                
        return adequacy_assessment

def main():
    """Test infrastructure data collection"""
    collector = InfrastructureDataCollector()
    
    # Test with New York City bounds
    nyc_bbox = (-74.1, 40.6, -73.9, 40.8)
    
    # Collect infrastructure data
    infra_data = collector.get_infrastructure_data(nyc_bbox, ['hospitals', 'schools'])
    
    for infra_type, gdf in infra_data.items():
        print(f"{infra_type}: {len(gdf)} features found")
        if len(gdf) > 0:
            print(gdf.head())

if __name__ == "__main__":
    main()
