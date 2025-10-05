import { useState } from 'react'
import { ChevronUp, ChevronDown } from 'lucide-react'
import { CityScore } from '../types'
import { TierPill } from './TierPill'
import { formatPopulation, formatDensity, getSeverityColor } from '../utils/formatting'

interface RankingTableProps {
  data: CityScore[]
  onCityClick: (city: CityScore) => void
}

type SortField = 'city_name' | 'country' | 'population_2040' | 'severity_2040'
type SortDirection = 'asc' | 'desc'

export const RankingTable = ({ data, onCityClick }: RankingTableProps) => {
  const [sortField, setSortField] = useState<SortField>('severity_2040')
  const [sortDirection, setSortDirection] = useState<SortDirection>('desc')

  const handleSort = (field: SortField) => {
    if (sortField === field) {
      setSortDirection(sortDirection === 'asc' ? 'desc' : 'asc')
    } else {
      setSortField(field)
      setSortDirection('desc')
    }
  }

  const sortedData = [...data].sort((a, b) => {
    const aValue = a[sortField]
    const bValue = b[sortField]
    
    if (typeof aValue === 'string' && typeof bValue === 'string') {
      return sortDirection === 'asc' 
        ? aValue.localeCompare(bValue)
        : bValue.localeCompare(aValue)
    }
    
    if (typeof aValue === 'number' && typeof bValue === 'number') {
      return sortDirection === 'asc' ? aValue - bValue : bValue - aValue
    }
    
    return 0
  })

  const SortButton = ({ field, children }: { field: SortField; children: React.ReactNode }) => (
    <button
      onClick={() => handleSort(field)}
      className="flex items-center space-x-1 text-left font-medium text-gray-700 hover:text-gray-900"
    >
      <span>{children}</span>
      {sortField === field && (
        sortDirection === 'asc' ? <ChevronUp className="w-4 h-4" /> : <ChevronDown className="w-4 h-4" />
      )}
    </button>
  )

  if (data.length === 0) {
    return (
      <div className="text-center py-12">
        <div className="text-gray-500 text-lg">No results found</div>
        <div className="text-gray-400 text-sm mt-2">Try adjusting your filters</div>
      </div>
    )
  }

  return (
    <div className="overflow-x-auto">
      <table className="min-w-full divide-y divide-gray-200">
        <thead className="bg-gray-50">
          <tr>
            <th className="px-6 py-3 text-left">
              <SortButton field="city_name">City</SortButton>
            </th>
            <th className="px-6 py-3 text-left">
              <SortButton field="country">Country</SortButton>
            </th>
            <th className="px-6 py-3 text-left">
              <SortButton field="population_2040">Population 2040</SortButton>
            </th>
            <th className="px-6 py-3 text-left">
              <SortButton field="severity_2040">Severity</SortButton>
            </th>
            <th className="px-6 py-3 text-left">Tier</th>
          </tr>
        </thead>
        <tbody className="bg-white divide-y divide-gray-200">
          {sortedData.map((city) => (
            <tr
              key={city.city_id}
              onClick={() => onCityClick(city)}
              className="hover:bg-gray-50 cursor-pointer transition-colors"
            >
              <td className="px-6 py-4 whitespace-nowrap">
                <div className="text-sm font-medium text-gray-900">{city.city_name}</div>
                <div className="text-sm text-gray-500">{formatDensity(city.density_2040)} density</div>
              </td>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                {city.country}
              </td>
              <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                {formatPopulation(city.population_2040)}
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                <div className="flex items-center space-x-2">
                  <div className="w-16 bg-gray-200 rounded-full h-2">
                    <div
                      className={`h-2 rounded-full ${getSeverityColor(city.severity_2040)}`}
                      style={{ width: `${city.severity_2040}%` }}
                    />
                  </div>
                  <span className="text-sm font-medium text-gray-900">{city.severity_2040}</span>
                </div>
              </td>
              <td className="px-6 py-4 whitespace-nowrap">
                <TierPill tier={city.tier} />
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
