import { CityScore } from '../types'
import { CityGeoJSONCollection } from '../types/map'

// Convert CityScore data to GeoJSON format for map visualization
export const convertToGeoJSON = (cities: CityScore[]): CityGeoJSONCollection => {
  return {
    type: 'FeatureCollection' as const,
    features: cities.map(city => {
      // Create a simple city boundary polygon around the point
      const buffer = 0.05 // degrees (roughly 5km)
      const cityPolygon = [
        [
          [city.lon - buffer, city.lat - buffer],
          [city.lon + buffer, city.lat - buffer],
          [city.lon + buffer, city.lat + buffer],
          [city.lon - buffer, city.lat + buffer],
          [city.lon - buffer, city.lat - buffer]
        ]
      ]

      return {
        type: 'Feature' as const,
        properties: {
          city_id: city.city_id,
          city_name: city.city_name,
          country: city.country,
          severity_2040: city.severity_2040,
          tier: city.tier,
          population_2040: city.population_2040,
          density_2040: city.density_2040,
          category: city.category,
          required: city.required,
          existing: city.existing,
          top_drivers: city.top_drivers,
          heatmap_weight: city.severity_2040 / 100
        },
        geometry: {
          type: 'Polygon' as const,
          coordinates: cityPolygon
        }
      }
    })
  }
}

// Tier color mapping for map visualization
export const getTierColor = (tier: string): string => {
  switch (tier) {
    case 'Low':
      return '#10b981' // green-500
    case 'Watch':
      return '#f59e0b' // amber-500
    case 'Concern':
      return '#f97316' // orange-500
    case 'High':
      return '#ef4444' // red-500
    case 'Critical':
      return '#dc2626' // red-600
    default:
      return '#6b7280' // gray-500
  }
}

// Heatmap color stops for severity visualization
export const getHeatmapColorStops = (): [number, string][] => {
  return [
    [0, '#10b981'], // Low - green
    [0.2, '#f59e0b'], // Watch - amber
    [0.4, '#f97316'], // Concern - orange
    [0.6, '#ef4444'], // High - red
    [0.8, '#dc2626'], // Critical - dark red
    [1, '#991b1b'] // Critical+ - darker red
  ]
}
