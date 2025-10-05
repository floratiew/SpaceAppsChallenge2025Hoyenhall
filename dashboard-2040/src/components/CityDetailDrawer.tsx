import { X } from 'lucide-react'
import { CityScore } from '../types'
import { TierPill } from './TierPill'
import { ProgressBar } from './ProgressBar'
import { formatPopulation, formatDensity } from '../utils/formatting'

interface CityDetailDrawerProps {
  city: CityScore | null
  isOpen: boolean
  onClose: () => void
}

export const CityDetailDrawer = ({ city, isOpen, onClose }: CityDetailDrawerProps) => {
  if (!isOpen || !city) return null

  return (
    <div className="fixed inset-0 z-50 overflow-hidden">
      {/* Backdrop */}
      <div 
        className="absolute inset-0 bg-black bg-opacity-50 transition-opacity"
        onClick={onClose}
      />
      
      {/* Drawer */}
      <div className="absolute right-0 top-0 h-full w-full max-w-md bg-white shadow-xl transform transition-transform">
        <div className="flex flex-col h-full">
          {/* Header */}
          <div className="flex items-center justify-between p-6 border-b border-gray-200">
            <div>
              <h2 className="text-xl font-semibold text-gray-900">{city.city_name}</h2>
              <p className="text-sm text-gray-600">{city.country}</p>
            </div>
            <button
              onClick={onClose}
              className="p-2 hover:bg-gray-100 rounded-full transition-colors"
            >
              <X className="w-5 h-5" />
            </button>
          </div>

          {/* Content */}
          <div className="flex-1 overflow-y-auto p-6 space-y-6">
            {/* Severity & Tier */}
            <div className="space-y-3">
              <h3 className="text-lg font-medium text-gray-900">Resource Stress Level</h3>
              <div className="flex items-center space-x-3">
                <TierPill tier={city.tier} severity={city.severity_2040} />
                <div className="flex-1">
                  <div className="w-full bg-gray-200 rounded-full h-2">
                    <div
                      className="bg-red-500 h-2 rounded-full transition-all duration-300"
                      style={{ width: `${city.severity_2040}%` }}
                    />
                  </div>
                </div>
              </div>
            </div>

            {/* Population & Density */}
            <div className="space-y-3">
              <h3 className="text-lg font-medium text-gray-900">Demographics (2040)</h3>
              <div className="grid grid-cols-2 gap-4">
                <div className="bg-gray-50 p-3 rounded-lg">
                  <div className="text-sm text-gray-600">Population</div>
                  <div className="text-lg font-semibold">{formatPopulation(city.population_2040)}</div>
                </div>
                <div className="bg-gray-50 p-3 rounded-lg">
                  <div className="text-sm text-gray-600">Density</div>
                  <div className="text-lg font-semibold">{formatDensity(city.density_2040)}</div>
                </div>
              </div>
            </div>

            {/* Resource Requirements vs Existing */}
            <div className="space-y-4">
              <h3 className="text-lg font-medium text-gray-900">Resource Analysis</h3>
              
              <ProgressBar
                label="Schools"
                required={city.required.schools}
                existing={city.existing.schools}
                unit="schools"
              />
              
              <ProgressBar
                label="Hospitals"
                required={city.required.hospitals}
                existing={city.existing.hospitals}
                unit="hospitals"
              />
            </div>

            {/* Top Drivers */}
            <div className="space-y-3">
              <h3 className="text-lg font-medium text-gray-900">Top Stress Drivers</h3>
              <div className="space-y-2">
                {city.top_drivers.map((driver, index) => (
                  <div key={index} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                    <span className="text-sm font-medium text-gray-700">{driver.feature}</span>
                    <span className="text-sm text-gray-600">{driver.contribution}%</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Data Source Notice */}
            <div className="bg-green-50 border border-green-200 rounded-lg p-4">
              <div className="text-sm text-green-800">
                <strong>Real Data:</strong> Infrastructure analysis based on ML predictions from comprehensive demographic and economic indicators.
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}
