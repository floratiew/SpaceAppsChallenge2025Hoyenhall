import { CityScore } from '../types'

export const exportToCSV = (data: CityScore[], filename: string = 'urban-resource-stress-2030.csv') => {
  if (data.length === 0) return

  const headers = [
    'City',
    'Country',
    'Population 2040',
    'Density 2040',
    'Severity Score',
    'Tier',
    'Required Schools',
    'Existing Schools',
    'School Gap',
    'Required Hospitals',
    'Existing Hospitals',
    'Hospital Gap',
    'Top Driver 1',
    'Top Driver 1 Contribution',
    'Top Driver 2',
    'Top Driver 2 Contribution',
    'Top Driver 3',
    'Top Driver 3 Contribution',
    'Latitude',
    'Longitude'
  ]

  const csvContent = [
    headers.join(','),
    ...data.map(city => [
      `"${city.city_name}"`,
      `"${city.country}"`,
      city.population_2040,
      city.density_2040,
      city.severity_2040,
      city.tier,
      city.required.schools,
      city.existing.schools,
      city.required.schools - city.existing.schools,
      city.required.hospitals,
      city.existing.hospitals,
      city.required.hospitals - city.existing.hospitals,
      `"${city.top_drivers[0]?.feature || ''}"`,
      city.top_drivers[0]?.contribution || 0,
      `"${city.top_drivers[1]?.feature || ''}"`,
      city.top_drivers[1]?.contribution || 0,
      `"${city.top_drivers[2]?.feature || ''}"`,
      city.top_drivers[2]?.contribution || 0,
      city.lat,
      city.lon
    ].join(','))
  ].join('\n')

  const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' })
  const link = document.createElement('a')
  
  if (link.download !== undefined) {
    const url = URL.createObjectURL(blob)
    link.setAttribute('href', url)
    link.setAttribute('download', filename)
    link.style.visibility = 'hidden'
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
  }
}
