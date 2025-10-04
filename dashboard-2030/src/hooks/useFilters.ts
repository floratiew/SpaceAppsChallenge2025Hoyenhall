import { useState, useMemo } from 'react'
import { CityScore, FilterState, Category, POPULATION_BANDS } from '../types'

export const useFilters = (data: CityScore[]) => {
  const [filters, setFilters] = useState<FilterState>({
    country: '',
    category: 'all',
    populationBand: 'all',
    search: ''
  })

  const filteredData = useMemo(() => {
    return data.filter(city => {
      // Search filter
      if (filters.search && !city.city_name.toLowerCase().includes(filters.search.toLowerCase())) {
        return false
      }

      // Country filter
      if (filters.country && city.country !== filters.country) {
        return false
      }

      // Category filter
      if (filters.category !== 'all' && city.category !== filters.category) {
        return false
      }

      // Population band filter
      if (filters.populationBand !== 'all') {
        const band = POPULATION_BANDS.find(b => b.value === filters.populationBand)
        if (band) {
          if (band.min && city.population_2030 < band.min) return false
          if (band.max && city.population_2030 > band.max) return false
        }
      }

      return true
    })
  }, [data, filters])

  const countries = useMemo(() => {
    return Array.from(new Set(data.map(city => city.country))).sort()
  }, [data])

  return {
    filters,
    setFilters,
    filteredData,
    countries
  }
}
