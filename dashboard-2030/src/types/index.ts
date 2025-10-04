export type Category = 'health' | 'education' | 'utilities' | 'composite'

export type Tier = 'Low' | 'Watch' | 'Concern' | 'High' | 'Critical'

export interface TopDriver {
  feature: string
  contribution: number // 0-100
}

export interface RequiredResources {
  schools: number
  hospitals: number
}

export interface ExistingResources {
  schools: number
  hospitals: number
}

export interface CityScore {
  city_id: string
  city_name: string
  country: string
  population_2030: number
  density_2030: number
  category: Category
  severity_2030: number // 0-100
  tier: Tier
  required: RequiredResources
  existing: ExistingResources
  top_drivers: TopDriver[]
  lon: number
  lat: number
}

export interface FilterState {
  country: string
  category: Category | 'all'
  populationBand: string
  search: string
}

export interface PopulationBand {
  label: string
  value: string
  min?: number
  max?: number
}

export const POPULATION_BANDS: PopulationBand[] = [
  { label: 'All', value: 'all' },
  { label: '< 1M', value: 'under-1m', max: 1000000 },
  { label: '1M - 5M', value: '1m-5m', min: 1000000, max: 5000000 },
  { label: '> 5M', value: 'over-5m', min: 5000000 }
]
