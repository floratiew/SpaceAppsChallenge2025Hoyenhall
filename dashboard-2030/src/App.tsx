import { useState, useEffect } from 'react'
import { Download, AlertTriangle } from 'lucide-react'
import { CityScore } from './types'
import { getCityScores } from './data/mockData'
import { FilterBar } from './components/FilterBar'
import { RankingTable } from './components/RankingTable'
import { CityDetailDrawer } from './components/CityDetailDrawer'
import { useFilters } from './hooks/useFilters'
import { exportToCSV } from './utils/csvExport'

function App() {
  const [data, setData] = useState<CityScore[]>([])
  const [loading, setLoading] = useState(true)
  const [selectedCity, setSelectedCity] = useState<CityScore | null>(null)
  const [isDrawerOpen, setIsDrawerOpen] = useState(false)

  const { filters, setFilters, filteredData, countries } = useFilters(data)

  useEffect(() => {
    const loadData = async () => {
      try {
        setLoading(true)
        const cityData = await getCityScores()
        setData(cityData)
      } catch (error) {
        console.error('Failed to load data:', error)
      } finally {
        setLoading(false)
      }
    }

    loadData()
  }, [])

  const handleCityClick = (city: CityScore) => {
    setSelectedCity(city)
    setIsDrawerOpen(true)
  }

  const handleCloseDrawer = () => {
    setIsDrawerOpen(false)
    setSelectedCity(null)
  }

  const handleExportCSV = () => {
    exportToCSV(filteredData)
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto"></div>
          <div className="mt-4 text-gray-600">Loading city data...</div>
        </div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between h-16">
            <div>
              <h1 className="text-2xl font-bold text-gray-900">
                Urban Resource Stress 2030
              </h1>
              <p className="text-sm text-gray-600">
                Placeholder scores today; ML API later
              </p>
            </div>
            <div className="flex items-center space-x-4">
              <div className="flex items-center space-x-2 text-yellow-600">
                <AlertTriangle className="w-4 h-4" />
                <span className="text-sm">Placeholder Data</span>
              </div>
              <button
                onClick={handleExportCSV}
                disabled={filteredData.length === 0}
                className="inline-flex items-center px-4 py-2 border border-transparent text-sm font-medium rounded-md text-white bg-blue-600 hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed"
              >
                <Download className="w-4 h-4 mr-2" />
                Export CSV
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Filters */}
      <FilterBar
        filters={filters}
        onFiltersChange={setFilters}
        countries={countries}
      />

      {/* Main Content */}
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="bg-white shadow rounded-lg">
          <div className="px-6 py-4 border-b border-gray-200">
            <h2 className="text-lg font-medium text-gray-900">
              City Rankings ({filteredData.length} cities)
            </h2>
            <p className="text-sm text-gray-600 mt-1">
              Sorted by severity score (highest stress first)
            </p>
          </div>
          
          <RankingTable
            data={filteredData}
            onCityClick={handleCityClick}
          />
        </div>
      </div>

      {/* City Detail Drawer */}
      <CityDetailDrawer
        city={selectedCity}
        isOpen={isDrawerOpen}
        onClose={handleCloseDrawer}
      />
    </div>
  )
}

export default App
