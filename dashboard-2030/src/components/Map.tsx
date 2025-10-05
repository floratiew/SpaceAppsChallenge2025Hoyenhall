import { useEffect, useRef, useState, useCallback } from 'react'
import maplibregl from 'maplibre-gl'
import 'maplibre-gl/dist/maplibre-gl.css'
import { CityScore } from '../types'

interface MapProps {
  data: CityScore[]
  onCityClick: (city: CityScore) => void
  onCityHover: (city: CityScore | null) => void
  className?: string
}

export const Map = ({ data, onCityClick, onCityHover, className = '' }: MapProps) => {
  const mapContainer = useRef<HTMLDivElement>(null)
  const map = useRef<maplibregl.Map | null>(null)
  const [viewState, setViewState] = useState({
    center: [10, 50] as [number, number],
    zoom: 4
  })
  const [layerMode, setLayerMode] = useState<'heatmap' | 'circles'>('heatmap')
  const [hoveredCity, setHoveredCity] = useState<CityScore | null>(null)

  // Initialize map
  useEffect(() => {
    if (!mapContainer.current || map.current) return

    const basemapStyleUrl = (import.meta as any).env?.VITE_BASEMAP_STYLE_URL || 
      'https://api.maptiler.com/maps/streets-v2/style.json?key=get_your_own_OpIi9ZULNHzrESv6T2vL'

    map.current = new maplibregl.Map({
      container: mapContainer.current,
      style: basemapStyleUrl,
      center: viewState.center,
      zoom: viewState.zoom,
      pixelRatio: window.devicePixelRatio || 1
    })

    map.current.on('load', () => {
      if (!map.current) return
      

      // Add point data source for circles
      const pointData = {
        type: 'FeatureCollection' as const,
        features: data.map(city => ({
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
            type: 'Point' as const,
            coordinates: [city.lon, city.lat] as [number, number]
          }
        }))
      }

      map.current.addSource('cities-points', {
        type: 'geojson',
        data: pointData
      })


      // Add heatmap layer (always visible, high contrast)
      map.current.addLayer({
        id: 'cities-heatmap',
        type: 'heatmap',
        source: 'cities-points',
        paint: {
          'heatmap-weight': ['get', 'heatmap_weight'],
          'heatmap-intensity': 2,
          'heatmap-color': [
            'interpolate',
            ['linear'],
            ['heatmap-density'],
            0, 'rgba(16, 185, 129, 0.3)',
            0.1, 'rgba(16, 185, 129, 0.6)',
            0.3, 'rgba(245, 158, 11, 0.8)',
            0.5, 'rgba(249, 115, 22, 0.9)',
            0.7, 'rgba(239, 68, 68, 1)',
            1, 'rgba(220, 38, 38, 1)'
          ],
          'heatmap-radius': 30,
          'heatmap-opacity': 0.9
        }
      })

      // Add circle layer (always visible, high contrast)
      map.current.addLayer({
        id: 'cities-circles',
        type: 'circle',
        source: 'cities-points',
        paint: {
          'circle-color': [
            'case',
            ['==', ['get', 'tier'], 'Low'], '#10b981',
            ['==', ['get', 'tier'], 'Watch'], '#f59e0b',
            ['==', ['get', 'tier'], 'Concern'], '#f97316',
            ['==', ['get', 'tier'], 'High'], '#ef4444',
            ['==', ['get', 'tier'], 'Critical'], '#dc2626',
            '#6b7280'
          ],
          'circle-radius': [
            'interpolate',
            ['linear'],
            ['get', 'severity_2040'],
            0, 6,
            100, 25
          ],
          'circle-stroke-width': 3,
          'circle-stroke-color': '#ffffff',
          'circle-opacity': 1,
          'circle-stroke-opacity': 1
        }
      })

      // Add hover effects
      map.current.on('mouseenter', 'cities-circles', (e) => {
        if (!map.current) return
        map.current.getCanvas().style.cursor = 'pointer'
        
        const feature = e.features?.[0]
        if (feature) {
          const cityData = data.find(city => city.city_id === feature.properties.city_id)
          if (cityData) {
            setHoveredCity(cityData)
            onCityHover(cityData)
          }
        }
      })

      map.current.on('mouseleave', 'cities-circles', () => {
        if (!map.current) return
        map.current.getCanvas().style.cursor = ''
        setHoveredCity(null)
        onCityHover(null)
      })

      // Add click handler
      map.current.on('click', 'cities-circles', (e) => {
        const feature = e.features?.[0]
        if (feature) {
          const cityData = data.find(city => city.city_id === feature.properties.city_id)
          if (cityData) {
            onCityClick(cityData)
          }
        }
      })

      // Add click handler for heatmap (find nearest city)
      map.current.on('click', 'cities-heatmap', (e) => {
        if (!map.current) return
        
        const features = map.current.queryRenderedFeatures(e.point, {
          layers: ['cities-circles']
        })
        
        if (features.length > 0) {
          const feature = features[0]
          const cityData = data.find(city => city.city_id === feature.properties.city_id)
          if (cityData) {
            onCityClick(cityData)
          }
        }
      })
    })

    // Update view state
    map.current.on('move', () => {
      if (!map.current) return
      const center = map.current.getCenter()
      const zoom = map.current.getZoom()
      setViewState({
        center: [center.lng, center.lat],
        zoom
      })
    })

    return () => {
      if (map.current) {
        map.current.remove()
        map.current = null
      }
    }
  }, [])

  // Update data when it changes
  useEffect(() => {
    if (!map.current || !map.current.isStyleLoaded()) return

    const pointData = {
      type: 'FeatureCollection' as const,
      features: data.map(city => ({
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
          type: 'Point' as const,
          coordinates: [city.lon, city.lat] as [number, number]
        }
      }))
    }

    const pointSource = map.current.getSource('cities-points') as maplibregl.GeoJSONSource
    if (pointSource) {
      pointSource.setData(pointData)
    }
  }, [data])

  // Toggle layer mode (toggles between heatmap and circles)
  const toggleLayerMode = useCallback(() => {
    if (!map.current) return
    
    const newMode = layerMode === 'heatmap' ? 'circles' : 'heatmap'
    setLayerMode(newMode)
    
    if (newMode === 'heatmap') {
      // Show heatmap overlay
      map.current.setLayoutProperty('cities-heatmap', 'visibility', 'visible')
    } else {
      // Hide heatmap overlay, show only circles
      map.current.setLayoutProperty('cities-heatmap', 'visibility', 'none')
    }
  }, [layerMode])

  return (
    <div className={`relative ${className}`}>
      {/* Map Container */}
      <div 
        ref={mapContainer} 
        className="w-full h-full rounded-lg overflow-hidden map-container focus:outline-none"
        style={{ minHeight: '400px' }}
        tabIndex={0}
        role="application"
        aria-label="Interactive map showing city stress levels"
        aria-describedby="map-instructions"
      />
      
      {/* Screen reader instructions */}
      <div id="map-instructions" className="sr-only">
        Interactive map showing city stress levels. Use mouse to pan and zoom. 
        Click on cities to view details. Use Tab to navigate to map controls.
      </div>
      
      {/* Layer Toggle */}
      <div className="absolute top-4 right-4 bg-white rounded-lg shadow-lg p-2">
        <button
          onClick={toggleLayerMode}
          className="px-3 py-2 text-sm font-medium text-gray-700 bg-white border border-gray-300 rounded-md hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-blue-500"
        >
          {layerMode === 'heatmap' ? 'Show Circles' : 'Show Heatmap'}
        </button>
      </div>

      {/* Hover Tooltip */}
      {hoveredCity && (
        <div className="absolute bottom-4 left-4 bg-white rounded-lg shadow-lg p-3 max-w-xs">
          <div className="text-sm font-medium text-gray-900">{hoveredCity.city_name}</div>
          <div className="text-xs text-gray-600">{hoveredCity.country}</div>
          <div className="text-xs text-gray-500">
            Severity: {hoveredCity.severity_2040} ({hoveredCity.tier})
          </div>
        </div>
      )}
    </div>
  )
}
