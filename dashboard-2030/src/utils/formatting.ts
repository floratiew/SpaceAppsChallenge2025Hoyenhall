// Utility functions for formatting numbers and data

export const formatNumber = (num: number): string => {
  return new Intl.NumberFormat('en-US').format(num)
}

export const formatPopulation = (num: number): string => {
  if (num >= 1000000) {
    return `${(num / 1000000).toFixed(1)}M`
  }
  if (num >= 1000) {
    return `${(num / 1000).toFixed(0)}K`
  }
  return num.toString()
}

export const formatDensity = (num: number): string => {
  return `${formatNumber(Math.round(num))}/km²`
}

export const formatWaterUsage = (num: number): string => {
  if (num >= 1000000) {
    return `${(num / 1000000).toFixed(1)}M m³/day`
  }
  if (num >= 1000) {
    return `${(num / 1000).toFixed(0)}K m³/day`
  }
  return `${num} m³/day`
}

export const getTierColor = (tier: string): string => {
  switch (tier) {
    case 'Low':
      return 'bg-tier-low text-white'
    case 'Watch':
      return 'bg-tier-watch text-white'
    case 'Concern':
      return 'bg-tier-concern text-white'
    case 'High':
      return 'bg-tier-high text-white'
    case 'Critical':
      return 'bg-tier-critical text-white'
    default:
      return 'bg-gray-500 text-white'
  }
}

export const getSeverityColor = (severity: number): string => {
  if (severity < 20) return 'bg-green-500'
  if (severity < 40) return 'bg-yellow-500'
  if (severity < 60) return 'bg-orange-500'
  if (severity < 80) return 'bg-red-500'
  return 'bg-red-700'
}
