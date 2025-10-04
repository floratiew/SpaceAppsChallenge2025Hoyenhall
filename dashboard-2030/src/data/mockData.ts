import { CityScore } from '../types'

// Mock data provider - easily swappable for API later
export const getCityScores = async (): Promise<CityScore[]> => {
  // Simulate API delay
  await new Promise(resolve => setTimeout(resolve, 500))
  
  return [
    {
      city_id: 'vienna-001',
      city_name: 'Vienna',
      country: 'Austria',
      population_2030: 2200000,
      density_2030: 4500,
      category: 'composite',
      severity_2030: 25,
      tier: 'Watch',
      required: {
        schools: 320,
        hospitals: 85
      },
      existing: {
        schools: 280,
        hospitals: 72
      },
      top_drivers: [
        { feature: 'Aging Population', contribution: 35 },
        { feature: 'Tourism Pressure', contribution: 30 },
        { feature: 'Housing Affordability', contribution: 35 }
      ],
      lon: 16.3738,
      lat: 48.2082
    },
    {
      city_id: 'sofia-002',
      city_name: 'Sofia',
      country: 'Bulgaria',
      population_2030: 1500000,
      density_2030: 3200,
      category: 'composite',
      severity_2030: 45,
      tier: 'Concern',
      required: {
        schools: 180,
        hospitals: 45
      },
      existing: {
        schools: 120,
        hospitals: 28
      },
      top_drivers: [
        { feature: 'EU Migration', contribution: 40 },
        { feature: 'Infrastructure Modernization', contribution: 35 },
        { feature: 'Economic Development', contribution: 25 }
      ],
      lon: 23.3219,
      lat: 42.6977
    },
    {
      city_id: 'nicosia-003',
      city_name: 'Nicosia',
      country: 'Cyprus',
      population_2030: 350000,
      density_2030: 1800,
      category: 'composite',
      severity_2030: 35,
      tier: 'Watch',
      required: {
        schools: 45,
        hospitals: 12
      },
      existing: {
        schools: 35,
        hospitals: 9
      },
      top_drivers: [
        { feature: 'Water Scarcity', contribution: 45 },
        { feature: 'Tourism Growth', contribution: 30 },
        { feature: 'Climate Change', contribution: 25 }
      ],
      lon: 33.3647,
      lat: 35.1856
    },
    {
      city_id: 'prague-004',
      city_name: 'Prague',
      country: 'Czech Republic',
      population_2030: 1400000,
      density_2030: 2800,
      category: 'composite',
      severity_2030: 30,
      tier: 'Watch',
      required: {
        schools: 180,
        hospitals: 42
      },
      existing: {
        schools: 150,
        hospitals: 35
      },
      top_drivers: [
        { feature: 'Tourism Overload', contribution: 40 },
        { feature: 'Housing Crisis', contribution: 35 },
        { feature: 'Air Quality', contribution: 25 }
      ],
      lon: 14.4378,
      lat: 50.0755
    },
    {
      city_id: 'tallinn-005',
      city_name: 'Tallinn',
      country: 'Estonia',
      population_2030: 500000,
      density_2030: 1200,
      category: 'composite',
      severity_2030: 20,
      tier: 'Low',
      required: {
        schools: 65,
        hospitals: 18
      },
      existing: {
        schools: 55,
        hospitals: 15
      },
      top_drivers: [
        { feature: 'Digital Transformation', contribution: 40 },
        { feature: 'Startup Ecosystem', contribution: 35 },
        { feature: 'Urban Planning', contribution: 25 }
      ],
      lon: 24.7536,
      lat: 59.4370
    },
    {
      city_id: 'helsinki-006',
      city_name: 'Helsinki',
      country: 'Finland',
      population_2030: 800000,
      density_2030: 2000,
      category: 'composite',
      severity_2030: 15,
      tier: 'Low',
      required: {
        schools: 100,
        hospitals: 28
      },
      existing: {
        schools: 90,
        hospitals: 25
      },
      top_drivers: [
        { feature: 'Climate Adaptation', contribution: 35 },
        { feature: 'Tech Innovation', contribution: 30 },
        { feature: 'Sustainable Development', contribution: 35 }
      ],
      lon: 24.9384,
      lat: 60.1699
    },
    {
      city_id: 'valletta-007',
      city_name: 'Valletta',
      country: 'Malta',
      population_2030: 200000,
      density_2030: 8000,
      category: 'composite',
      severity_2030: 40,
      tier: 'Concern',
      required: {
        schools: 25,
        hospitals: 7
      },
      existing: {
        schools: 18,
        hospitals: 5
      },
      top_drivers: [
        { feature: 'Tourism Density', contribution: 45 },
        { feature: 'Water Resources', contribution: 35 },
        { feature: 'Urban Sprawl', contribution: 20 }
      ],
      lon: 14.5144,
      lat: 35.8989
    },
    {
      city_id: 'lisbon-008',
      city_name: 'Lisbon',
      country: 'Portugal',
      population_2030: 2800000,
      density_2030: 3500,
      category: 'composite',
      severity_2030: 55,
      tier: 'Concern',
      required: {
        schools: 350,
        hospitals: 85
      },
      existing: {
        schools: 220,
        hospitals: 52
      },
      top_drivers: [
        { feature: 'Tourism Boom', contribution: 40 },
        { feature: 'Digital Nomads', contribution: 30 },
        { feature: 'Climate Change', contribution: 30 }
      ],
      lon: -9.1393,
      lat: 38.7223
    },
    {
      city_id: 'bucharest-009',
      city_name: 'Bucharest',
      country: 'Romania',
      population_2030: 2200000,
      density_2030: 4500,
      category: 'composite',
      severity_2030: 65,
      tier: 'High',
      required: {
        schools: 320,
        hospitals: 75
      },
      existing: {
        schools: 180,
        hospitals: 42
      },
      top_drivers: [
        { feature: 'Rapid Urbanization', contribution: 40 },
        { feature: 'Infrastructure Gap', contribution: 35 },
        { feature: 'Economic Development', contribution: 25 }
      ],
      lon: 26.1025,
      lat: 44.4268
    },
    {
      city_id: 'bratislava-010',
      city_name: 'Bratislava',
      country: 'Slovakia',
      population_2030: 650000,
      density_2030: 1800,
      category: 'composite',
      severity_2030: 28,
      tier: 'Watch',
      required: {
        schools: 85,
        hospitals: 22
      },
      existing: {
        schools: 70,
        hospitals: 18
      },
      top_drivers: [
        { feature: 'Cross-border Development', contribution: 35 },
        { feature: 'Automotive Industry', contribution: 30 },
        { feature: 'Urban Planning', contribution: 35 }
      ],
      lon: 17.1077,
      lat: 48.1486
    },
    {
      city_id: 'stockholm-011',
      city_name: 'Stockholm',
      country: 'Sweden',
      population_2030: 1200000,
      density_2030: 2500,
      category: 'composite',
      severity_2030: 22,
      tier: 'Watch',
      required: {
        schools: 150,
        hospitals: 42
      },
      existing: {
        schools: 130,
        hospitals: 36
      },
      top_drivers: [
        { feature: 'Tech Innovation', contribution: 40 },
        { feature: 'Sustainability Goals', contribution: 35 },
        { feature: 'Housing Affordability', contribution: 25 }
      ],
      lon: 18.0686,
      lat: 59.3293
    }
  ]
}

// Helper function to get tier from severity score
export const getTierFromSeverity = (severity: number): string => {
  if (severity < 20) return 'Low'
  if (severity < 40) return 'Watch'
  if (severity < 60) return 'Concern'
  if (severity < 80) return 'High'
  return 'Critical'
}

