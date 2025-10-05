import { useState, useEffect } from 'react'
import { Download, AlertTriangle, Map as MapIcon, Table as TableIcon } from 'lucide-react'
import { CityScore } from './types'
import { getCityScores } from './data/csvDataLoader'
import { FilterBar } from './components/FilterBar'
import { RankingTable } from './components/RankingTable'
import { CityDetailDrawer } from './components/CityDetailDrawer'
import { Map } from './components/Map'
import { MapLegend } from './components/MapLegend'
import { useFilters } from './hooks/useFilters'
import { exportToCSV } from './utils/csvExport'

function App() {
  const [data, setData] = useState<CityScore[]>([])
  const [loading, setLoading] = useState(true)
  const [selectedCity, setSelectedCity] = useState<CityScore | null>(null)
  const [isDrawerOpen, setIsDrawerOpen] = useState(false)
  const [viewMode, setViewMode] = useState<'table' | 'map'>('table')
  const [layerMode, setLayerMode] = useState<'heatmap' | 'circles'>('heatmap')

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

  const handleCityHover = (_city: CityScore | null) => {
    // Handle city hover for map interactions
    // Currently not implemented, but parameter kept for future use
  }

  const handleExportCSV = () => {
    exportToCSV(filteredData)
  }

  const toggleViewMode = () => {
    setViewMode(viewMode === 'table' ? 'map' : 'table')
  }

  const toggleLayerMode = () => {
    setLayerMode(layerMode === 'heatmap' ? 'circles' : 'heatmap')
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
                Urban Resource Stress 2040
              </h1>
              <p className="text-sm text-gray-600">
                Real infrastructure analysis from ML predictions
              </p>
            </div>
            <div className="flex items-center space-x-4">
              <div className="flex items-center space-x-2 text-green-600">
                <AlertTriangle className="w-4 h-4" />
                <span className="text-sm">Real Data Analysis</span>
              </div>
              <div className="flex items-center space-x-2">
                <button
                  onClick={toggleViewMode}
                  className={`inline-flex items-center px-3 py-2 text-sm font-medium rounded-md ${
                    viewMode === 'table' 
                      ? 'bg-blue-600 text-white' 
                      : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                  }`}
                >
                  <TableIcon className="w-4 h-4 mr-2" />
                  Table
                </button>
                <button
                  onClick={toggleViewMode}
                  className={`inline-flex items-center px-3 py-2 text-sm font-medium rounded-md ${
                    viewMode === 'map' 
                      ? 'bg-blue-600 text-white' 
                      : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                  }`}
                >
                  <MapIcon className="w-4 h-4 mr-2" />
                  Map
                </button>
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
        {viewMode === 'table' ? (
          <div className="bg-white shadow rounded-lg">
            <div className="px-6 py-4 border-b border-gray-200">
            <h2 className="text-lg font-medium text-gray-900">
              City Rankings ({filteredData.length} cities)
            </h2>
            <p className="text-sm text-gray-600 mt-1">
              Sorted by severity score (highest stress first) - 2040 projections
            </p>
            </div>
            
            <RankingTable
              data={filteredData}
              onCityClick={handleCityClick}
            />
          </div>
        ) : (
          <div className="bg-white shadow rounded-lg">
            <div className="px-6 py-4 border-b border-gray-200">
            <h2 className="text-lg font-medium text-gray-900">
              City Map ({filteredData.length} cities)
            </h2>
            <p className="text-sm text-gray-600 mt-1">
              Interactive map showing city stress levels - 2040 projections
            </p>
            </div>
            
            <div className="relative" style={{ height: '600px' }}>
              <Map
                data={filteredData}
                onCityClick={handleCityClick}
                onCityHover={handleCityHover}
                className="w-full h-full"
              />
              <MapLegend
                layerMode={layerMode}
                onToggleMode={toggleLayerMode}
              />
            </div>
          </div>
        )}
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
