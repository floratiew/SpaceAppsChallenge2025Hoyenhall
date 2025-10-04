import { Search, Filter } from 'lucide-react'
import { FilterState, Category, POPULATION_BANDS } from '../types'

interface FilterBarProps {
  filters: FilterState
  onFiltersChange: (filters: FilterState) => void
  countries: string[]
}

export const FilterBar = ({ filters, onFiltersChange, countries }: FilterBarProps) => {
  const categories: (Category | 'all')[] = ['all', 'composite', 'health', 'education', 'utilities']

  return (
    <div className="bg-white p-4 border-b border-gray-200 space-y-4">
      <div className="flex items-center space-x-2 text-gray-600">
        <Filter className="w-4 h-4" />
        <span className="text-sm font-medium">Filters</span>
      </div>
      
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {/* Search */}
        <div className="relative">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 text-gray-400 w-4 h-4" />
          <input
            type="text"
            placeholder="Search cities..."
            value={filters.search}
            onChange={(e) => onFiltersChange({ ...filters, search: e.target.value })}
            className="w-full pl-10 pr-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          />
        </div>

        {/* Country */}
        <select
          value={filters.country}
          onChange={(e) => onFiltersChange({ ...filters, country: e.target.value })}
          className="px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        >
          <option value="">All Countries</option>
          {countries.map(country => (
            <option key={country} value={country}>{country}</option>
          ))}
        </select>

        {/* Category */}
        <select
          value={filters.category}
          onChange={(e) => onFiltersChange({ ...filters, category: e.target.value as Category | 'all' })}
          className="px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        >
          {categories.map(category => (
            <option key={category} value={category}>
              {category === 'all' ? 'All Categories' : category.charAt(0).toUpperCase() + category.slice(1)}
            </option>
          ))}
        </select>

        {/* Population Band */}
        <select
          value={filters.populationBand}
          onChange={(e) => onFiltersChange({ ...filters, populationBand: e.target.value })}
          className="px-3 py-2 border border-gray-300 rounded-md focus:ring-2 focus:ring-blue-500 focus:border-transparent"
        >
          {POPULATION_BANDS.map(band => (
            <option key={band.value} value={band.value}>{band.label}</option>
          ))}
        </select>
      </div>
    </div>
  )
}
