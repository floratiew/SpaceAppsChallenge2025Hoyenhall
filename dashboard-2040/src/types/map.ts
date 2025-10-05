// Map-specific types and interfaces

export interface MapViewState {
  center: [number, number]
  zoom: number
  bearing?: number
  pitch?: number
}

export interface CityGeoJSON {
  type: 'Feature'
  properties: {
    city_id: string
    city_name: string
    country: string
    severity_2040: number
    tier: string
    population_2040: number
    density_2040: number
    category: string
    required: {
      schools: number
      hospitals: number
    }
    existing: {
      schools: number
      hospitals: number
    }
    top_drivers: Array<{
      feature: string
      contribution: number
    }>
    heatmap_weight: number
  }
  geometry: {
    type: 'Polygon'
    coordinates: number[][][]
  }
}

export interface CityGeoJSONCollection {
  type: 'FeatureCollection'
  features: CityGeoJSON[]
}

export interface MapLayerConfig {
  id: string
  type: 'heatmap' | 'circle'
  source: string
  paint: any
  layout?: any
}

export interface LegendConfig {
  type: 'heatmap' | 'circles'
  colors: string[]
  labels: string[]
  thresholds: number[]
}
