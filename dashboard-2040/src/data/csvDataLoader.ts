import { CityScore } from '../types'

// Real data from your CSV analysis - all 70 cities loaded
export const getCityScores = async (): Promise<CityScore[]> => {
  // Simulate API delay to match original mockData behavior
  await new Promise(resolve => setTimeout(resolve, 500))
  
  return [
    {
      city_id: 'mosta-042',
      city_name: 'Mosta',
      country: 'Malta',
      population_2040: 509975,
      density_2040: 4205.69,
      category: 'composite',
      severity_2040: 89,
      tier: 'High',
      required: {
        schools: 207,
        hospitals: 11
      },
      existing: {
        schools: 3,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: 14.4251701,
      lat: 35.9101754
    },
    {
      city_id: 'birkirkara-043',
      city_name: 'Birkirkara',
      country: 'Malta',
      population_2040: 382770,
      density_2040: 4208.87,
      category: 'composite',
      severity_2040: 89,
      tier: 'High',
      required: {
        schools: 155,
        hospitals: 8
      },
      existing: {
        schools: 1,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: 14.4684922,
      lat: 35.9024059
    },
    {
      city_id: 'qormi-044',
      city_name: 'Qormi',
      country: 'Malta',
      population_2040: 127752,
      density_2040: 3277.72,
      category: 'composite',
      severity_2040: 87,
      tier: 'High',
      required: {
        schools: 52,
        hospitals: 3
      },
      existing: {
        schools: 1,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: 14.4736179,
      lat: 35.8877745
    },
    {
      city_id: 'liège-010',
      city_name: 'Liège',
      country: 'Belgium',
      population_2040: 5368694,
      density_2040: 3221.43,
      category: 'composite',
      severity_2040: 84,
      tier: 'Watch',
      required: {
        schools: 2176,
        hospitals: 116
      },
      existing: {
        schools: 66,
        hospitals: 4
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 5.5648327,
      lat: 50.6297828
    },
    {
      city_id: 'gent-009',
      city_name: 'Gent',
      country: 'Belgium',
      population_2040: 2717594,
      density_2040: 3316.6,
      category: 'composite',
      severity_2040: 79,
      tier: 'Watch',
      required: {
        schools: 1102,
        hospitals: 59
      },
      existing: {
        schools: 21,
        hospitals: 6
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 3.7281783,
      lat: 51.0579284
    },
    {
      city_id: 'limassol-016',
      city_name: 'Limassol',
      country: 'Cyprus',
      population_2040: 726752,
      density_2040: 3589.24,
      category: 'composite',
      severity_2040: 79,
      tier: 'Watch',
      required: {
        schools: 295,
        hospitals: 13
      },
      existing: {
        schools: 2,
        hospitals: 1
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: 33.0344751,
      lat: 34.6815878
    },
    {
      city_id: 'antwerp-008',
      city_name: 'Antwerp',
      country: 'Belgium',
      population_2040: 3029889,
      density_2040: 3305.55,
      category: 'education',
      severity_2040: 78,
      tier: 'Watch',
      required: {
        schools: 1228,
        hospitals: 66
      },
      existing: {
        schools: 26,
        hospitals: 9
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: 4.4295905,
      lat: 51.2805259
    },
    {
      city_id: 'nicosia-017',
      city_name: 'Nicosia',
      country: 'Cyprus',
      population_2040: 280712,
      density_2040: 2703.42,
      category: 'composite',
      severity_2040: 78,
      tier: 'Watch',
      required: {
        schools: 114,
        hospitals: 5
      },
      existing: {
        schools: 4,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: 33.317107,
      lat: 35.156443
    },
    {
      city_id: 'brugge-011',
      city_name: 'Brugge',
      country: 'Belgium',
      population_2040: 752233,
      density_2040: 3385.27,
      category: 'composite',
      severity_2040: 77,
      tier: 'Watch',
      required: {
        schools: 305,
        hospitals: 16
      },
      existing: {
        schools: 9,
        hospitals: 1
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 3.2197735,
      lat: 51.2169673
    },
    {
      city_id: 'bruges-012',
      city_name: 'Bruges',
      country: 'Belgium',
      population_2040: 94658,
      density_2040: 1987.95,
      category: 'composite',
      severity_2040: 76,
      tier: 'Low',
      required: {
        schools: 38,
        hospitals: 2
      },
      existing: {
        schools: 1,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 3.7170485,
      lat: 50.5075828
    },
    {
      city_id: 'charleroi-014',
      city_name: 'Charleroi',
      country: 'Belgium',
      population_2040: 705555,
      density_2040: 3386.88,
      category: 'composite',
      severity_2040: 76,
      tier: 'Watch',
      required: {
        schools: 286,
        hospitals: 15
      },
      existing: {
        schools: 9,
        hospitals: 1
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 4.4507289,
      lat: 50.4148528
    },
    {
      city_id: 'ghent-013',
      city_name: 'Ghent',
      country: 'Belgium',
      population_2040: 47351,
      density_2040: 1988.9,
      category: 'composite',
      severity_2040: 74,
      tier: 'Low',
      required: {
        schools: 19,
        hospitals: 1
      },
      existing: {
        schools: 1,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 3.7102838,
      lat: 51.045359
    },
    {
      city_id: 'antwerpen-015',
      city_name: 'Antwerpen',
      country: 'Belgium',
      population_2040: 47351,
      density_2040: 1988.9,
      category: 'composite',
      severity_2040: 74,
      tier: 'Low',
      required: {
        schools: 19,
        hospitals: 1
      },
      existing: {
        schools: 1,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 3.9858889,
      lat: 50.9410247
    },
    {
      city_id: 'waterford-032',
      city_name: 'Waterford',
      country: 'Ireland',
      population_2040: 255113,
      density_2040: 2868.79,
      category: 'composite',
      severity_2040: 74,
      tier: 'Low',
      required: {
        schools: 103,
        hospitals: 6
      },
      existing: {
        schools: 9,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: -7.1215387,
      lat: 52.2434164
    },
    {
      city_id: 'amadora-050',
      city_name: 'Amadora',
      country: 'Portugal',
      population_2040: 706936,
      density_2040: 3790.98,
      category: 'health',
      severity_2040: 74,
      tier: 'Watch',
      required: {
        schools: 287,
        hospitals: 13
      },
      existing: {
        schools: 58,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: -9.2185253,
      lat: 38.7528434
    },
    {
      city_id: 'setúbal-051',
      city_name: 'Setúbal',
      country: 'Portugal',
      population_2040: 589737,
      density_2040: 2846.25,
      category: 'health',
      severity_2040: 73,
      tier: 'Watch',
      required: {
        schools: 239,
        hospitals: 11
      },
      existing: {
        schools: 47,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: -8.8226578,
      lat: 38.5222
    },
    {
      city_id: 'braga-046',
      city_name: 'Braga',
      country: 'Portugal',
      population_2040: 956129,
      density_2040: 3782.43,
      category: 'composite',
      severity_2040: 72,
      tier: 'Watch',
      required: {
        schools: 388,
        hospitals: 18
      },
      existing: {
        schools: 79,
        hospitals: 2
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: -8.4195136,
      lat: 41.5643575
    },
    {
      city_id: 'dublin-031',
      city_name: 'Dublin',
      country: 'Ireland',
      population_2040: 2826998,
      density_2040: 3736.22,
      category: 'education',
      severity_2040: 71,
      tier: 'Watch',
      required: {
        schools: 1146,
        hospitals: 61
      },
      existing: {
        schools: 108,
        hospitals: 17
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: -6.2572538,
      lat: 53.3270577
    },
    {
      city_id: 'galway-033',
      city_name: 'Galway',
      country: 'Ireland',
      population_2040: 421628,
      density_2040: 2864.53,
      category: 'composite',
      severity_2040: 70,
      tier: 'Low',
      required: {
        schools: 171,
        hospitals: 9
      },
      existing: {
        schools: 22,
        hospitals: 1
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: -9.1070439,
      lat: 53.267569
    },
    {
      city_id: 'lisboa-045',
      city_name: 'Lisboa',
      country: 'Portugal',
      population_2040: 3881544,
      density_2040: 4293.86,
      category: 'education',
      severity_2040: 70,
      tier: 'High',
      required: {
        schools: 1574,
        hospitals: 71
      },
      existing: {
        schools: 289,
        hospitals: 26
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: -9.161174,
      lat: 38.7722055
    },
    {
      city_id: 'porto-048',
      city_name: 'Porto',
      country: 'Portugal',
      population_2040: 1979794,
      density_2040: 3747.09,
      category: 'composite',
      severity_2040: 69,
      tier: 'Watch',
      required: {
        schools: 803,
        hospitals: 36
      },
      existing: {
        schools: 156,
        hospitals: 9
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: -8.6062129,
      lat: 41.1481141
    },
    {
      city_id: 'žilina-065',
      city_name: 'Žilina',
      country: 'Slovakia',
      population_2040: 73805,
      density_2040: 1788.24,
      category: 'health',
      severity_2040: 69,
      tier: 'Low',
      required: {
        schools: 30,
        hospitals: 1
      },
      existing: {
        schools: 5,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 18.7085238,
      lat: 49.2139703
    },
    {
      city_id: 'velenje-070',
      city_name: 'Velenje',
      country: 'Slovenia',
      population_2040: 48354,
      density_2040: 1927.4,
      category: 'health',
      severity_2040: 69,
      tier: 'Low',
      required: {
        schools: 20,
        hospitals: 1
      },
      existing: {
        schools: 4,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 15.1258619,
      lat: 46.3539319
    },
    {
      city_id: 'graz-005',
      city_name: 'Graz',
      country: 'Austria',
      population_2040: 1985480,
      density_2040: 3288.2,
      category: 'composite',
      severity_2040: 68,
      tier: 'Watch',
      required: {
        schools: 805,
        hospitals: 43
      },
      existing: {
        schools: 132,
        hospitals: 9
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 15.4008094,
      lat: 47.0740215
    },
    {
      city_id: 'daugavpils-036',
      city_name: 'Daugavpils',
      country: 'Latvia',
      population_2040: 407453,
      density_2040: 2008.96,
      category: 'composite',
      severity_2040: 68,
      tier: 'Low',
      required: {
        schools: 165,
        hospitals: 7
      },
      existing: {
        schools: 9,
        hospitals: 1
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 26.5330456,
      lat: 55.8674532
    },
    {
      city_id: 'cork-030',
      city_name: 'Cork',
      country: 'Ireland',
      population_2040: 666117,
      density_2040: 3811.01,
      category: 'education',
      severity_2040: 66,
      tier: 'Watch',
      required: {
        schools: 270,
        hospitals: 14
      },
      existing: {
        schools: 25,
        hospitals: 5
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: -8.476275,
      lat: 51.9055081
    },
    {
      city_id: 'coimbra-047',
      city_name: 'Coimbra',
      country: 'Portugal',
      population_2040: 979433,
      density_2040: 3781.63,
      category: 'education',
      severity_2040: 66,
      tier: 'Watch',
      required: {
        schools: 397,
        hospitals: 18
      },
      existing: {
        schools: 60,
        hospitals: 7
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: -8.444599,
      lat: 40.2529556
    },
    {
      city_id: 'bratislava-062',
      city_name: 'Bratislava',
      country: 'Slovakia',
      population_2040: 1373528,
      density_2040: 3020.31,
      category: 'education',
      severity_2040: 66,
      tier: 'Watch',
      required: {
        schools: 557,
        hospitals: 25
      },
      existing: {
        schools: 62,
        hospitals: 8
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 17.0514506,
      lat: 48.177941
    },
    {
      city_id: 'paphos-018',
      city_name: 'Paphos',
      country: 'Cyprus',
      population_2040: 84370,
      density_2040: 2106.58,
      category: 'education',
      severity_2040: 65,
      tier: 'Watch',
      required: {
        schools: 34,
        hospitals: 2
      },
      existing: {
        schools: 0,
        hospitals: 1
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 }
      ],
      lon: 32.4426894,
      lat: 34.7806598
    },
    {
      city_id: 'prešov-064',
      city_name: 'Prešov',
      country: 'Slovakia',
      population_2040: 772896,
      density_2040: 3041.31,
      category: 'education',
      severity_2040: 65,
      tier: 'Watch',
      required: {
        schools: 313,
        hospitals: 14
      },
      existing: {
        schools: 24,
        hospitals: 5
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: 21.2670248,
      lat: 48.9812622
    },
    {
      city_id: 'salzburg-002',
      city_name: 'Salzburg',
      country: 'Austria',
      population_2040: 658454,
      density_2040: 3334.41,
      category: 'education',
      severity_2040: 63,
      tier: 'Watch',
      required: {
        schools: 267,
        hospitals: 14
      },
      existing: {
        schools: 36,
        hospitals: 5
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 13.0450321,
      lat: 47.8090738
    },
    {
      city_id: 'innsbruck-003',
      city_name: 'Innsbruck',
      country: 'Austria',
      population_2040: 558666,
      density_2040: 3337.85,
      category: 'health',
      severity_2040: 63,
      tier: 'Watch',
      required: {
        schools: 226,
        hospitals: 12
      },
      existing: {
        schools: 71,
        hospitals: 1
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: 11.4428337,
      lat: 47.2708726
    },
    {
      city_id: 'narva-021',
      city_name: 'Narva',
      country: 'Estonia',
      population_2040: 84686,
      density_2040: 1827.88,
      category: 'health',
      severity_2040: 62,
      tier: 'Low',
      required: {
        schools: 34,
        hospitals: 2
      },
      existing: {
        schools: 11,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 28.1941757,
      lat: 59.3717728
    },
    {
      city_id: 'győr-024',
      city_name: 'Győr',
      country: 'Hungary',
      population_2040: 374316,
      density_2040: 2214.1,
      category: 'health',
      severity_2040: 62,
      tier: 'Low',
      required: {
        schools: 152,
        hospitals: 7
      },
      existing: {
        schools: 51,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 17.6368651,
      lat: 47.6150279
    },
    {
      city_id: 'linz-006',
      city_name: 'Linz',
      country: 'Austria',
      population_2040: 261105,
      density_2040: 3348.11,
      category: 'health',
      severity_2040: 61,
      tier: 'Low',
      required: {
        schools: 106,
        hospitals: 6
      },
      existing: {
        schools: 45,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: 14.2790239,
      lat: 48.2879437
    },
    {
      city_id: 'bucuresti-053',
      city_name: 'București',
      country: 'Romania',
      population_2040: 4389903,
      density_2040: 3477.1,
      category: 'education',
      severity_2040: 61,
      tier: 'Watch',
      required: {
        schools: 1780,
        hospitals: 80
      },
      existing: {
        schools: 223,
        hospitals: 51
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 26.0614585,
      lat: 44.4208153
    },
    {
      city_id: 'cluj-napoca-055',
      city_name: 'Cluj-Napoca',
      country: 'Romania',
      population_2040: 1579032,
      density_2040: 3080.87,
      category: 'education',
      severity_2040: 61,
      tier: 'Watch',
      required: {
        schools: 640,
        hospitals: 29
      },
      existing: {
        schools: 44,
        hospitals: 17
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Population Density', contribution: 20 }
      ],
      lon: 23.5856202,
      lat: 46.7776962
    },
    {
      city_id: 'debrecen-027',
      city_name: 'Debrecen',
      country: 'Hungary',
      population_2040: 363245,
      density_2040: 2214.39,
      category: 'health',
      severity_2040: 60,
      tier: 'Low',
      required: {
        schools: 147,
        hospitals: 7
      },
      existing: {
        schools: 56,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 21.6063764,
      lat: 47.555378
    },
    {
      city_id: 'limerick-029',
      city_name: 'Limerick',
      country: 'Ireland',
      population_2040: 202426,
      density_2040: 2870.14,
      category: 'education',
      severity_2040: 59,
      tier: 'Low',
      required: {
        schools: 82,
        hospitals: 4
      },
      existing: {
        schools: 10,
        hospitals: 2
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Urban Growth Pressure', contribution: 30 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: -8.613216,
      lat: 52.6655266
    },
    {
      city_id: 'maribor-067',
      city_name: 'Maribor',
      country: 'Slovenia',
      population_2040: 373481,
      density_2040: 2469.69,
      category: 'composite',
      severity_2040: 58,
      tier: 'Low',
      required: {
        schools: 151,
        hospitals: 7
      },
      existing: {
        schools: 44,
        hospitals: 2
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 15.6380781,
      lat: 46.5590902
    },
    {
      city_id: 'jelgava-035',
      city_name: 'Jelgava',
      country: 'Latvia',
      population_2040: 329764,
      density_2040: 2011.0,
      category: 'education',
      severity_2040: 57,
      tier: 'Low',
      required: {
        schools: 134,
        hospitals: 6
      },
      existing: {
        schools: 11,
        hospitals: 3
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 23.7408372,
      lat: 56.6726379
    },
    {
      city_id: 'constanta-059',
      city_name: 'Constanța',
      country: 'Romania',
      population_2040: 1305683,
      density_2040: 3090.46,
      category: 'education',
      severity_2040: 57,
      tier: 'Watch',
      required: {
        schools: 529,
        hospitals: 24
      },
      existing: {
        schools: 65,
        hospitals: 15
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 28.6414114,
      lat: 44.1865723
    },
    {
      city_id: 'tartu-020',
      city_name: 'Tartu',
      country: 'Estonia',
      population_2040: 299540,
      density_2040: 2344.57,
      category: 'composite',
      severity_2040: 55,
      tier: 'Low',
      required: {
        schools: 121,
        hospitals: 5
      },
      existing: {
        schools: 31,
        hospitals: 2
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 26.7098665,
      lat: 58.3726376
    },
    {
      city_id: 'budapest-023',
      city_name: 'Budapest',
      country: 'Hungary',
      population_2040: 4510019,
      density_2040: 3271.85,
      category: 'composite',
      severity_2040: 55,
      tier: 'Watch',
      required: {
        schools: 1828,
        hospitals: 83
      },
      existing: {
        schools: 530,
        hospitals: 43
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 19.0464129,
      lat: 47.5023484
    },
    {
      city_id: 'szeged-028',
      city_name: 'Szeged',
      country: 'Hungary',
      population_2040: 521654,
      density_2040: 2947.01,
      category: 'composite',
      severity_2040: 55,
      tier: 'Low',
      required: {
        schools: 211,
        hospitals: 10
      },
      existing: {
        schools: 57,
        hospitals: 4
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 20.19405,
      lat: 46.2029
    },
    {
      city_id: 'liepāja-034',
      city_name: 'Liepāja',
      country: 'Latvia',
      population_2040: 407453,
      density_2040: 2008.96,
      category: 'education',
      severity_2040: 54,
      tier: 'Low',
      required: {
        schools: 165,
        hospitals: 7
      },
      existing: {
        schools: 18,
        hospitals: 4
      },
      top_drivers: [
        { feature: 'Infrastructure Gap', contribution: 50 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 21.0255543,
      lat: 56.5238152
    },
    {
      city_id: 'craiova-057',
      city_name: 'Craiova',
      country: 'Romania',
      population_2040: 1207139,
      density_2040: 3093.9,
      category: 'education',
      severity_2040: 54,
      tier: 'Watch',
      required: {
        schools: 489,
        hospitals: 22
      },
      existing: {
        schools: 59,
        hospitals: 16
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 23.7872619,
      lat: 44.3087118
    },
    {
      city_id: 'košice-063',
      city_name: 'Košice',
      country: 'Slovakia',
      population_2040: 554612,
      density_2040: 3048.9,
      category: 'education',
      severity_2040: 54,
      tier: 'Low',
      required: {
        schools: 225,
        hospitals: 10
      },
      existing: {
        schools: 26,
        hospitals: 7
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 21.2314278,
      lat: 48.7056064
    },
    {
      city_id: 'lisbon-049',
      city_name: 'Lisbon',
      country: 'Portugal',
      population_2040: 15807,
      density_2040: 2225.18,
      category: 'education',
      severity_2040: 52,
      tier: 'Watch',
      required: {
        schools: 6,
        hospitals: 0
      },
      existing: {
        schools: 0,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Urban Growth Pressure', contribution: 30 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: -8.9737507,
      lat: 38.9940279
    },
    {
      city_id: 'wien-001',
      city_name: 'Wien',
      country: 'Austria',
      population_2040: 2352610,
      density_2040: 3821.17,
      category: 'composite',
      severity_2040: 50,
      tier: 'Watch',
      required: {
        schools: 954,
        hospitals: 51
      },
      existing: {
        schools: 431,
        hospitals: 22
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 16.3722157,
      lat: 48.2205017
    },
    {
      city_id: 'miskolc-026',
      city_name: 'Miskolc',
      country: 'Hungary',
      population_2040: 389073,
      density_2040: 2213.71,
      category: 'composite',
      severity_2040: 49,
      tier: 'Low',
      required: {
        schools: 158,
        hospitals: 7
      },
      existing: {
        schools: 57,
        hospitals: 3
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 20.7839408,
      lat: 48.0853434
    },
    {
      city_id: 'timisoara-058',
      city_name: 'Timișoara',
      country: 'Romania',
      population_2040: 618356,
      density_2040: 3114.41,
      category: 'education',
      severity_2040: 49,
      tier: 'Watch',
      required: {
        schools: 251,
        hospitals: 11
      },
      existing: {
        schools: 14,
        hospitals: 11
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 21.2209739,
      lat: 45.7646351
    },
    {
      city_id: 'galati-056',
      city_name: 'Galați',
      country: 'Romania',
      population_2040: 475308,
      density_2040: 2339.53,
      category: 'education',
      severity_2040: 47,
      tier: 'Low',
      required: {
        schools: 193,
        hospitals: 9
      },
      existing: {
        schools: 29,
        hospitals: 8
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 28.0075546,
      lat: 45.4139965
    },
    {
      city_id: 'vienna-007',
      city_name: 'Vienna',
      country: 'Austria',
      population_2040: 1530,
      density_2040: 306.2,
      category: 'education',
      severity_2040: 46,
      tier: 'Low',
      required: {
        schools: 1,
        hospitals: 0
      },
      existing: {
        schools: 0,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 16.4520535,
      lat: 48.2569045
    },
    {
      city_id: 'banská-bystrica-061',
      city_name: 'Banská Bystrica',
      country: 'Slovakia',
      population_2040: 196542,
      density_2040: 2295.98,
      category: 'education',
      severity_2040: 45,
      tier: 'Low',
      required: {
        schools: 80,
        hospitals: 4
      },
      existing: {
        schools: 8,
        hospitals: 4
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 19.1557479,
      lat: 48.7387894
    },
    {
      city_id: 'tallinn-019',
      city_name: 'Tallinn',
      country: 'Estonia',
      population_2040: 536227,
      density_2040: 3117.9,
      category: 'education',
      severity_2040: 41,
      tier: 'Low',
      required: {
        schools: 217,
        hospitals: 10
      },
      existing: {
        schools: 33,
        hospitals: 11
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 24.7734083,
      lat: 59.4360397
    },
    {
      city_id: 'klagenfurt-004',
      city_name: 'Klagenfurt',
      country: 'Austria',
      population_2040: 216922,
      density_2040: 2512.22,
      category: 'composite',
      severity_2040: 37,
      tier: 'Low',
      required: {
        schools: 88,
        hospitals: 5
      },
      existing: {
        schools: 38,
        hospitals: 4
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 14.2961,
      lat: 46.6358949
    },
    {
      city_id: 'ljubljana-066',
      city_name: 'Ljubljana',
      country: 'Slovenia',
      population_2040: 759932,
      density_2040: 3279.56,
      category: 'composite',
      severity_2040: 37,
      tier: 'Watch',
      required: {
        schools: 308,
        hospitals: 14
      },
      existing: {
        schools: 64,
        hospitals: 17
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 14.4950057,
      lat: 46.0458175
    },
    {
      city_id: 'kaunas-038',
      city_name: 'Kaunas',
      country: 'Lithuania',
      population_2040: 565353,
      density_2040: 2558.16,
      category: 'composite',
      severity_2040: 35,
      tier: 'Watch',
      required: {
        schools: 229,
        hospitals: 10
      },
      existing: {
        schools: 74,
        hospitals: 11
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 23.9522604,
      lat: 54.9185884
    },
    {
      city_id: 'bucharest-060',
      city_name: 'Bucharest',
      country: 'Romania',
      population_2040: 7238,
      density_2040: 1447.8,
      category: 'composite',
      severity_2040: 34,
      tier: 'Low',
      required: {
        schools: 3,
        hospitals: 0
      },
      existing: {
        schools: 1,
        hospitals: 0
      },
      top_drivers: [
        { feature: 'Complete Hospital Infrastructure Gap', contribution: 70 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 26.0479027,
      lat: 44.4450577
    },
    {
      city_id: 'pécs-025',
      city_name: 'Pécs',
      country: 'Hungary',
      population_2040: 488548,
      density_2040: 2211.12,
      category: 'composite',
      severity_2040: 33,
      tier: 'Low',
      required: {
        schools: 198,
        hospitals: 9
      },
      existing: {
        schools: 56,
        hospitals: 10
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 18.1989685,
      lat: 46.0726989
    },
    {
      city_id: 'brasov-052',
      city_name: 'Brașov',
      country: 'Romania',
      population_2040: 604072,
      density_2040: 3114.91,
      category: 'education',
      severity_2040: 32,
      tier: 'Watch',
      required: {
        schools: 245,
        hospitals: 11
      },
      existing: {
        schools: 19,
        hospitals: 17
      },
      top_drivers: [
        { feature: 'School Infrastructure Gap', contribution: 55 },
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 }
      ],
      lon: 25.6136594,
      lat: 45.6525835
    },
    {
      city_id: 'iasi-054',
      city_name: 'Iași',
      country: 'Romania',
      population_2040: 446644,
      density_2040: 2340.28,
      category: 'education',
      severity_2040: 31,
      tier: 'Low',
      required: {
        schools: 181,
        hospitals: 8
      },
      existing: {
        schools: 20,
        hospitals: 12
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 27.5694686,
      lat: 47.1732727
    },
    {
      city_id: 'celje-068',
      city_name: 'Celje',
      country: 'Slovenia',
      population_2040: 76539,
      density_2040: 1926.83,
      category: 'composite',
      severity_2040: 31,
      tier: 'Low',
      required: {
        schools: 31,
        hospitals: 1
      },
      existing: {
        schools: 13,
        hospitals: 1
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 15.2641829,
      lat: 46.2324838
    },
    {
      city_id: 'klaipėda-040',
      city_name: 'Klaipėda',
      country: 'Lithuania',
      population_2040: 282398,
      density_2040: 2565.46,
      category: 'composite',
      severity_2040: 30,
      tier: 'Watch',
      required: {
        schools: 114,
        hospitals: 5
      },
      existing: {
        schools: 41,
        hospitals: 6
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 21.1653074,
      lat: 55.6756158
    },
    {
      city_id: 'vilnius-037',
      city_name: 'Vilnius',
      country: 'Lithuania',
      population_2040: 1075300,
      density_2040: 3393.25,
      category: 'composite',
      severity_2040: 24,
      tier: 'Watch',
      required: {
        schools: 436,
        hospitals: 20
      },
      existing: {
        schools: 153,
        hospitals: 30
      },
      top_drivers: [
        { feature: 'Population Density', contribution: 20 },
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 }
      ],
      lon: 25.348838,
      lat: 54.7279775
    },
    {
      city_id: 'parnu-022',
      city_name: 'Pärnu',
      country: 'Estonia',
      population_2040: 79558,
      density_2040: 1827.99,
      category: 'composite',
      severity_2040: 3,
      tier: 'Low',
      required: {
        schools: 32,
        hospitals: 1
      },
      existing: {
        schools: 13,
        hospitals: 2
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 24.5368828,
      lat: 58.3692929
    },
    {
      city_id: 'šiauliai-039',
      city_name: 'Šiauliai',
      country: 'Lithuania',
      population_2040: 239056,
      density_2040: 2566.58,
      category: 'composite',
      severity_2040: 1,
      tier: 'Watch',
      required: {
        schools: 97,
        hospitals: 4
      },
      existing: {
        schools: 50,
        hospitals: 8
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 23.3148145,
      lat: 55.9287611
    },
    {
      city_id: 'panevėžys-041',
      city_name: 'Panevėžys',
      country: 'Lithuania',
      population_2040: 97934,
      density_2040: 1999.05,
      category: 'composite',
      severity_2040: -15,
      tier: 'Low',
      required: {
        schools: 40,
        hospitals: 2
      },
      existing: {
        schools: 23,
        hospitals: 5
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 24.3679851,
      lat: 55.733062
    },
    {
      city_id: 'kranj-069',
      city_name: 'Kranj',
      country: 'Slovenia',
      population_2040: 56409,
      density_2040: 1927.23,
      category: 'composite',
      severity_2040: -15,
      tier: 'Low',
      required: {
        schools: 23,
        hospitals: 1
      },
      existing: {
        schools: 5,
        hospitals: 3
      },
      top_drivers: [
        { feature: 'Economic Development Pressure', contribution: 15 },
        { feature: 'Regional Growth', contribution: 15 },
        { feature: 'Service Capacity Gap', contribution: 15 }
      ],
      lon: 14.3460966,
      lat: 46.232446
    }
  ]
}
