import { Info } from 'lucide-react'
import { useState } from 'react'

interface MapLegendProps {
  layerMode: 'heatmap' | 'circles'
  onToggleMode: () => void
}

export const MapLegend = ({ layerMode, onToggleMode }: MapLegendProps) => {
  const [showInfo, setShowInfo] = useState(false)

  const tierThresholds = [
    { label: 'Low', min: 0, max: 19, color: '#10b981' },
    { label: 'Watch', min: 20, max: 39, color: '#f59e0b' },
    { label: 'Concern', min: 40, max: 59, color: '#f97316' },
    { label: 'High', min: 60, max: 79, color: '#ef4444' },
    { label: 'Critical', min: 80, max: 100, color: '#dc2626' }
  ]

  return (
    <div className="absolute bottom-4 right-4 bg-white rounded-lg shadow-lg p-4 max-w-xs">
      <div className="flex items-center justify-between mb-3">
        <h3 className="text-sm font-medium text-gray-900">Legend</h3>
        <button
          onClick={() => setShowInfo(!showInfo)}
          className="p-1 hover:bg-gray-100 rounded"
          title="Info"
        >
          <Info className="w-4 h-4 text-gray-500" />
        </button>
      </div>

      {showInfo && (
        <div className="mb-3 p-2 bg-blue-50 rounded text-xs text-blue-800">
          {layerMode === 'heatmap' 
            ? 'High contrast view: City boundaries + heatmap overlay show severity patterns.'
            : 'High contrast view: City boundaries + circles show individual city severity.'
          }
        </div>
      )}

      {layerMode === 'heatmap' ? (
        <div className="space-y-2">
          <div className="text-xs text-gray-600 mb-2">City Boundaries</div>
          <div className="space-y-1">
            <div className="flex items-center space-x-2">
              <div className="w-3 h-3 bg-green-500 rounded"></div>
              <div className="text-xs text-gray-600">Low (0-19)</div>
            </div>
            <div className="flex items-center space-x-2">
              <div className="w-3 h-3 bg-yellow-500 rounded"></div>
              <div className="text-xs text-gray-600">Watch (20-39)</div>
            </div>
            <div className="flex items-center space-x-2">
              <div className="w-3 h-3 bg-orange-500 rounded"></div>
              <div className="text-xs text-gray-600">Concern (40-59)</div>
            </div>
            <div className="flex items-center space-x-2">
              <div className="w-3 h-3 bg-red-500 rounded"></div>
              <div className="text-xs text-gray-600">High (60-79)</div>
            </div>
            <div className="flex items-center space-x-2">
              <div className="w-3 h-3 bg-red-600 rounded"></div>
              <div className="text-xs text-gray-600">Critical (80+)</div>
            </div>
          </div>
        </div>
      ) : (
        <div className="space-y-2">
          <div className="text-xs text-gray-600 mb-2">City Tiers</div>
          {tierThresholds.map((tier) => (
            <div key={tier.label} className="flex items-center space-x-2">
              <div 
                className="w-3 h-3 rounded-full"
                style={{ backgroundColor: tier.color }}
              ></div>
              <div className="text-xs text-gray-600">
                {tier.label} ({tier.min}-{tier.max})
              </div>
            </div>
          ))}
        </div>
      )}

      <button
        onClick={onToggleMode}
        className="w-full mt-3 px-3 py-1 text-xs font-medium text-gray-700 bg-gray-100 border border-gray-300 rounded hover:bg-gray-200 focus:outline-none focus:ring-2 focus:ring-blue-500"
      >
        {layerMode === 'heatmap' ? 'Hide Heatmap Overlay' : 'Show Heatmap Overlay'}
      </button>
    </div>
  )
}
