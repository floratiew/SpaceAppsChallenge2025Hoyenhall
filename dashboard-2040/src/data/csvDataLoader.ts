import { CityScore } from '../types';

/**
 * Real European city data with calculated stress drivers
 * Data source: ML predictions from comprehensive infrastructure analysis
 * Updated with real stress drivers calculated from actual infrastructure gaps
 * Corrected to match CityScore interface
 */
export const cities: CityScore[] = [

  {
    city_id: 'porto-portugal',
    city_name: 'Porto',
    country: 'Portugal',
    population_2040: 1979794,
    density_2040: 3747,
    category: 'health' as const,
    severity_2040: 92,
    tier: 'Critical' as const,
    required: {
      schools: 112,
      hospitals: 27
    },
    existing: {
      schools: 156,
      hospitals: 9
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'Infrastructure Gap', contribution: 44 },
      { feature: 'Urban Growth Pressure', contribution: 16 }
    ],
    lon: -8.606213,
    lat: 41.148114
  },
  {
    city_id: 'antwerp-belgium',
    city_name: 'Antwerp',
    country: 'Belgium',
    population_2040: 3029889,
    density_2040: 3305,
    category: 'health' as const,
    severity_2040: 90,
    tier: 'Critical' as const,
    required: {
      schools: 383,
      hospitals: 57
    },
    existing: {
      schools: 26,
      hospitals: 9
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 4.429590,
    lat: 51.280526
  },
  {
    city_id: 'coimbra-portugal',
    city_name: 'Coimbra',
    country: 'Portugal',
    population_2040: 979433,
    density_2040: 3781,
    category: 'health' as const,
    severity_2040: 89,
    tier: 'Critical' as const,
    required: {
      schools: 72,
      hospitals: 11
    },
    existing: {
      schools: 60,
      hospitals: 7
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 64 },
      { feature: 'Infrastructure Gap', contribution: 45 },
      { feature: 'Urban Growth Pressure', contribution: 17 }
    ],
    lon: -8.444599,
    lat: 40.252956
  },
  {
    city_id: 'gent-belgium',
    city_name: 'Gent',
    country: 'Belgium',
    population_2040: 2717594,
    density_2040: 3316,
    category: 'health' as const,
    severity_2040: 87,
    tier: 'Critical' as const,
    required: {
      schools: 346,
      hospitals: 53
    },
    existing: {
      schools: 21,
      hospitals: 6
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 3.728178,
    lat: 51.057928
  },
  {
    city_id: 'braga-portugal',
    city_name: 'Braga',
    country: 'Portugal',
    population_2040: 956129,
    density_2040: 3782,
    category: 'health' as const,
    severity_2040: 87,
    tier: 'Critical' as const,
    required: {
      schools: 50,
      hospitals: 16
    },
    existing: {
      schools: 79,
      hospitals: 2
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'Infrastructure Gap', contribution: 47 },
      { feature: 'Urban Growth Pressure', contribution: 17 }
    ],
    lon: -8.419514,
    lat: 41.564357
  },
  {
    city_id: 'amadora-portugal',
    city_name: 'Amadora',
    country: 'Portugal',
    population_2040: 706936,
    density_2040: 3790,
    category: 'health' as const,
    severity_2040: 87,
    tier: 'Critical' as const,
    required: {
      schools: 38,
      hospitals: 13
    },
    existing: {
      schools: 58,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'Infrastructure Gap', contribution: 51 },
      { feature: 'Urban Growth Pressure', contribution: 17 }
    ],
    lon: -9.218525,
    lat: 38.752843
  },
  {
    city_id: 'bucurești-romania',
    city_name: 'București',
    country: 'Romania',
    population_2040: 4389903,
    density_2040: 3477,
    category: 'composite' as const,
    severity_2040: 87,
    tier: 'Critical' as const,
    required: {
      schools: 370,
      hospitals: 29
    },
    existing: {
      schools: 223,
      hospitals: 51
    },
    top_drivers: [
      { feature: 'Infrastructure Gap', contribution: 41 },
      { feature: 'Resource Allocation Crisis', contribution: 30 },
      { feature: 'Population Density', contribution: 20 }
    ],
    lon: 26.061459,
    lat: 44.420815
  },
  {
    city_id: 'dublin-ireland',
    city_name: 'Dublin',
    country: 'Ireland',
    population_2040: 2826998,
    density_2040: 3736,
    category: 'health' as const,
    severity_2040: 83,
    tier: 'Critical' as const,
    required: {
      schools: 274,
      hospitals: 44
    },
    existing: {
      schools: 108,
      hospitals: 17
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 58 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: -6.257254,
    lat: 53.327058
  },
  {
    city_id: 'limassol-cyprus',
    city_name: 'Limassol',
    country: 'Cyprus',
    population_2040: 726752,
    density_2040: 3589,
    category: 'health' as const,
    severity_2040: 80,
    tier: 'Critical' as const,
    required: {
      schools: 96,
      hospitals: 12
    },
    existing: {
      schools: 2,
      hospitals: 1
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 33.034475,
    lat: 34.681588
  },
  {
    city_id: 'setúbal-portugal',
    city_name: 'Setúbal',
    country: 'Portugal',
    population_2040: 589737,
    density_2040: 2846,
    category: 'health' as const,
    severity_2040: 77,
    tier: 'Critical' as const,
    required: {
      schools: 33,
      hospitals: 11
    },
    existing: {
      schools: 47,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'Infrastructure Gap', contribution: 51 },
      { feature: 'Urban Growth Pressure', contribution: 17 }
    ],
    lon: -8.822658,
    lat: 38.522200
  },
  {
    city_id: 'cluj-napoca-romania',
    city_name: 'Cluj-Napoca',
    country: 'Romania',
    population_2040: 1579032,
    density_2040: 3080,
    category: 'education' as const,
    severity_2040: 70,
    tier: 'High' as const,
    required: {
      schools: 169,
      hospitals: 12
    },
    existing: {
      schools: 44,
      hospitals: 17
    },
    top_drivers: [
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 51 },
      { feature: 'Resource Allocation Crisis', contribution: 30 }
    ],
    lon: 23.585620,
    lat: 46.777696
  },
  {
    city_id: 'lisbon-portugal',
    city_name: 'Lisbon',
    country: 'Portugal',
    population_2040: 15807,
    density_2040: 2225,
    category: 'health' as const,
    severity_2040: 69,
    tier: 'High' as const,
    required: {
      schools: 2,
      hospitals: 0
    },
    existing: {
      schools: 0,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 50 },
      { feature: 'Infrastructure Gap', contribution: 48 }
    ],
    lon: -8.973751,
    lat: 38.994028
  },
  {
    city_id: 'graz-austria',
    city_name: 'Graz',
    country: 'Austria',
    population_2040: 1985480,
    density_2040: 3288,
    category: 'health' as const,
    severity_2040: 68,
    tier: 'High' as const,
    required: {
      schools: 136,
      hospitals: 34
    },
    existing: {
      schools: 132,
      hospitals: 9
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'Infrastructure Gap', contribution: 49 },
      { feature: 'Population Density', contribution: 20 }
    ],
    lon: 15.400809,
    lat: 47.074022
  },
  {
    city_id: 'brugge-belgium',
    city_name: 'Brugge',
    country: 'Belgium',
    population_2040: 752233,
    density_2040: 3385,
    category: 'health' as const,
    severity_2040: 67,
    tier: 'High' as const,
    required: {
      schools: 93,
      hospitals: 15
    },
    existing: {
      schools: 9,
      hospitals: 1
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 3.219774,
    lat: 51.216967
  },
  {
    city_id: 'charleroi-belgium',
    city_name: 'Charleroi',
    country: 'Belgium',
    population_2040: 705555,
    density_2040: 3386,
    category: 'health' as const,
    severity_2040: 67,
    tier: 'High' as const,
    required: {
      schools: 86,
      hospitals: 14
    },
    existing: {
      schools: 9,
      hospitals: 1
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 4.450729,
    lat: 50.414853
  },
  {
    city_id: 'nicosia-cyprus',
    city_name: 'Nicosia',
    country: 'Cyprus',
    population_2040: 280712,
    density_2040: 2703,
    category: 'health' as const,
    severity_2040: 67,
    tier: 'High' as const,
    required: {
      schools: 34,
      hospitals: 5
    },
    existing: {
      schools: 4,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 33.317107,
    lat: 35.156443
  },
  {
    city_id: 'cork-ireland',
    city_name: 'Cork',
    country: 'Ireland',
    population_2040: 666117,
    density_2040: 3811,
    category: 'health' as const,
    severity_2040: 67,
    tier: 'High' as const,
    required: {
      schools: 65,
      hospitals: 9
    },
    existing: {
      schools: 25,
      hospitals: 5
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 58 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: -8.476275,
    lat: 51.905508
  },
  {
    city_id: 'vilnius-lithuania',
    city_name: 'Vilnius',
    country: 'Lithuania',
    population_2040: 1075300,
    density_2040: 3393,
    category: 'composite' as const,
    severity_2040: 66,
    tier: 'High' as const,
    required: {
      schools: 0,
      hospitals: 0
    },
    existing: {
      schools: 153,
      hospitals: 30
    },
    top_drivers: [
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 25.348838,
    lat: 54.727978
  },
  {
    city_id: 'craiova-romania',
    city_name: 'Craiova',
    country: 'Romania',
    population_2040: 1207139,
    density_2040: 3093,
    category: 'composite' as const,
    severity_2040: 65,
    tier: 'High' as const,
    required: {
      schools: 104,
      hospitals: 6
    },
    existing: {
      schools: 59,
      hospitals: 16
    },
    top_drivers: [
      { feature: 'Infrastructure Gap', contribution: 39 },
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Economic Development Pressure', contribution: 9 }
    ],
    lon: 23.787262,
    lat: 44.308712
  },
  {
    city_id: 'constanța-romania',
    city_name: 'Constanța',
    country: 'Romania',
    population_2040: 1305683,
    density_2040: 3090,
    category: 'composite' as const,
    severity_2040: 65,
    tier: 'High' as const,
    required: {
      schools: 111,
      hospitals: 9
    },
    existing: {
      schools: 65,
      hospitals: 15
    },
    top_drivers: [
      { feature: 'Infrastructure Gap', contribution: 42 },
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Economic Development Pressure', contribution: 9 }
    ],
    lon: 28.641411,
    lat: 44.186572
  },
  {
    city_id: 'ljubljana-slovenia',
    city_name: 'Ljubljana',
    country: 'Slovenia',
    population_2040: 759932,
    density_2040: 3279,
    category: 'composite' as const,
    severity_2040: 63,
    tier: 'High' as const,
    required: {
      schools: 39,
      hospitals: 0
    },
    existing: {
      schools: 64,
      hospitals: 17
    },
    top_drivers: [
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 }
    ],
    lon: 14.495006,
    lat: 46.045817
  },
  {
    city_id: 'brașov-romania',
    city_name: 'Brașov',
    country: 'Romania',
    population_2040: 604072,
    density_2040: 3114,
    category: 'education' as const,
    severity_2040: 62,
    tier: 'High' as const,
    required: {
      schools: 63,
      hospitals: 0
    },
    existing: {
      schools: 19,
      hospitals: 17
    },
    top_drivers: [
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Economic Development Pressure', contribution: 9 }
    ],
    lon: 25.613659,
    lat: 45.652583
  },
  {
    city_id: 'timișoara-romania',
    city_name: 'Timișoara',
    country: 'Romania',
    population_2040: 618356,
    density_2040: 3114,
    category: 'education' as const,
    severity_2040: 62,
    tier: 'High' as const,
    required: {
      schools: 70,
      hospitals: 0
    },
    existing: {
      schools: 14,
      hospitals: 11
    },
    top_drivers: [
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 40 },
      { feature: 'Population Density', contribution: 20 }
    ],
    lon: 21.220974,
    lat: 45.764635
  },
  {
    city_id: 'bratislava-slovakia',
    city_name: 'Bratislava',
    country: 'Slovakia',
    population_2040: 1373528,
    density_2040: 3020,
    category: 'health' as const,
    severity_2040: 62,
    tier: 'High' as const,
    required: {
      schools: 124,
      hospitals: 17
    },
    existing: {
      schools: 62,
      hospitals: 8
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'Infrastructure Gap', contribution: 53 },
      { feature: 'Resource Allocation Crisis', contribution: 21 }
    ],
    lon: 17.051451,
    lat: 48.177941
  },
  {
    city_id: 'wien-austria',
    city_name: 'Wien',
    country: 'Austria',
    population_2040: 2352610,
    density_2040: 3821,
    category: 'composite' as const,
    severity_2040: 61,
    tier: 'High' as const,
    required: {
      schools: 0,
      hospitals: 29
    },
    existing: {
      schools: 431,
      hospitals: 22
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Population Density Pressure', contribution: 4 }
    ],
    lon: 16.372216,
    lat: 48.220502
  },
  {
    city_id: 'salzburg-austria',
    city_name: 'Salzburg',
    country: 'Austria',
    population_2040: 658454,
    density_2040: 3334,
    category: 'health' as const,
    severity_2040: 61,
    tier: 'High' as const,
    required: {
      schools: 53,
      hospitals: 9
    },
    existing: {
      schools: 36,
      hospitals: 5
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'Infrastructure Gap', contribution: 49 },
      { feature: 'Population Density', contribution: 20 }
    ],
    lon: 13.045032,
    lat: 47.809074
  },
  {
    city_id: 'paphos-cyprus',
    city_name: 'Paphos',
    country: 'Cyprus',
    population_2040: 84370,
    density_2040: 2106,
    category: 'education' as const,
    severity_2040: 60,
    tier: 'High' as const,
    required: {
      schools: 11,
      hospitals: 1
    },
    existing: {
      schools: 0,
      hospitals: 1
    },
    top_drivers: [
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 },
      { feature: 'Urban Growth Pressure', contribution: 13 }
    ],
    lon: 32.442689,
    lat: 34.780660
  },
  {
    city_id: 'šiauliai-lithuania',
    city_name: 'Šiauliai',
    country: 'Lithuania',
    population_2040: 239056,
    density_2040: 2566,
    category: 'composite' as const,
    severity_2040: 60,
    tier: 'High' as const,
    required: {
      schools: 0,
      hospitals: 0
    },
    existing: {
      schools: 50,
      hospitals: 8
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 23.314815,
    lat: 55.928761
  },
  {
    city_id: 'klaipėda-lithuania',
    city_name: 'Klaipėda',
    country: 'Lithuania',
    population_2040: 282398,
    density_2040: 2565,
    category: 'composite' as const,
    severity_2040: 60,
    tier: 'High' as const,
    required: {
      schools: 0,
      hospitals: 0
    },
    existing: {
      schools: 41,
      hospitals: 6
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 21.165307,
    lat: 55.675616
  },
  {
    city_id: 'kaunas-lithuania',
    city_name: 'Kaunas',
    country: 'Lithuania',
    population_2040: 565353,
    density_2040: 2558,
    category: 'composite' as const,
    severity_2040: 59,
    tier: 'Watch' as const,
    required: {
      schools: 2,
      hospitals: 0
    },
    existing: {
      schools: 74,
      hospitals: 11
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 23.952260,
    lat: 54.918588
  },
  {
    city_id: 'prešov-slovakia',
    city_name: 'Prešov',
    country: 'Slovakia',
    population_2040: 772896,
    density_2040: 3041,
    category: 'health' as const,
    severity_2040: 59,
    tier: 'Watch' as const,
    required: {
      schools: 80,
      hospitals: 9
    },
    existing: {
      schools: 24,
      hospitals: 5
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 21.267025,
    lat: 48.981262
  },
  {
    city_id: 'innsbruck-austria',
    city_name: 'Innsbruck',
    country: 'Austria',
    population_2040: 558666,
    density_2040: 3337,
    category: 'health' as const,
    severity_2040: 58,
    tier: 'Watch' as const,
    required: {
      schools: 4,
      hospitals: 11
    },
    existing: {
      schools: 71,
      hospitals: 1
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Regional Growth', contribution: 15 }
    ],
    lon: 11.442834,
    lat: 47.270873
  },
  {
    city_id: 'linz-austria',
    city_name: 'Linz',
    country: 'Austria',
    population_2040: 261105,
    density_2040: 3348,
    category: 'health' as const,
    severity_2040: 57,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 6
    },
    existing: {
      schools: 45,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Regional Growth', contribution: 15 }
    ],
    lon: 14.279024,
    lat: 48.287944
  },
  {
    city_id: 'tallinn-estonia',
    city_name: 'Tallinn',
    country: 'Estonia',
    population_2040: 536227,
    density_2040: 3117,
    category: 'composite' as const,
    severity_2040: 57,
    tier: 'Watch' as const,
    required: {
      schools: 39,
      hospitals: 0
    },
    existing: {
      schools: 33,
      hospitals: 11
    },
    top_drivers: [
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 24.773408,
    lat: 59.436040
  },
  {
    city_id: 'galway-ireland',
    city_name: 'Galway',
    country: 'Ireland',
    population_2040: 421628,
    density_2040: 2864,
    category: 'health' as const,
    severity_2040: 56,
    tier: 'Watch' as const,
    required: {
      schools: 35,
      hospitals: 8
    },
    existing: {
      schools: 22,
      hospitals: 1
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'Infrastructure Gap', contribution: 55 },
      { feature: 'Urban Growth Pressure', contribution: 18 }
    ],
    lon: -9.107044,
    lat: 53.267569
  },
  {
    city_id: 'košice-slovakia',
    city_name: 'Košice',
    country: 'Slovakia',
    population_2040: 554612,
    density_2040: 3048,
    category: 'composite' as const,
    severity_2040: 56,
    tier: 'Watch' as const,
    required: {
      schools: 49,
      hospitals: 3
    },
    existing: {
      schools: 26,
      hospitals: 7
    },
    top_drivers: [
      { feature: 'Infrastructure Gap', contribution: 40 },
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Economic Development Pressure', contribution: 6 }
    ],
    lon: 21.231428,
    lat: 48.705606
  },
  {
    city_id: 'budapest-hungary',
    city_name: 'Budapest',
    country: 'Hungary',
    population_2040: 4510019,
    density_2040: 3271,
    category: 'composite' as const,
    severity_2040: 55,
    tier: 'Watch' as const,
    required: {
      schools: 79,
      hospitals: 40
    },
    existing: {
      schools: 530,
      hospitals: 43
    },
    top_drivers: [
      { feature: 'Population Density', contribution: 20 },
      { feature: 'Economic Development Pressure', contribution: 8 },
      { feature: 'Massive Scale Infrastructure Challenge', contribution: 7 }
    ],
    lon: 19.046413,
    lat: 47.502348
  },
  {
    city_id: 'limerick-ireland',
    city_name: 'Limerick',
    country: 'Ireland',
    population_2040: 202426,
    density_2040: 2870,
    category: 'composite' as const,
    severity_2040: 55,
    tier: 'Watch' as const,
    required: {
      schools: 17,
      hospitals: 2
    },
    existing: {
      schools: 10,
      hospitals: 2
    },
    top_drivers: [
      { feature: 'Infrastructure Gap', contribution: 46 },
      { feature: 'Urban Growth Pressure', contribution: 18 },
      { feature: 'Regional Growth', contribution: 15 }
    ],
    lon: -8.613216,
    lat: 52.665527
  },
  {
    city_id: 'waterford-ireland',
    city_name: 'Waterford',
    country: 'Ireland',
    population_2040: 255113,
    density_2040: 2868,
    category: 'health' as const,
    severity_2040: 55,
    tier: 'Watch' as const,
    required: {
      schools: 25,
      hospitals: 6
    },
    existing: {
      schools: 9,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'School Infrastructure Gap', contribution: 59 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: -7.121539,
    lat: 52.243416
  },
  {
    city_id: 'panevėžys-lithuania',
    city_name: 'Panevėžys',
    country: 'Lithuania',
    population_2040: 97934,
    density_2040: 1999,
    category: 'composite' as const,
    severity_2040: 55,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 0
    },
    existing: {
      schools: 23,
      hospitals: 5
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 24.367985,
    lat: 55.733062
  },
  {
    city_id: 'maribor-slovenia',
    city_name: 'Maribor',
    country: 'Slovenia',
    population_2040: 373481,
    density_2040: 2469,
    category: 'health' as const,
    severity_2040: 54,
    tier: 'Watch' as const,
    required: {
      schools: 6,
      hospitals: 5
    },
    existing: {
      schools: 44,
      hospitals: 2
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 }
    ],
    lon: 15.638078,
    lat: 46.559090
  },
  {
    city_id: 'iași-romania',
    city_name: 'Iași',
    country: 'Romania',
    population_2040: 446644,
    density_2040: 2340,
    category: 'composite' as const,
    severity_2040: 53,
    tier: 'Watch' as const,
    required: {
      schools: 40,
      hospitals: 0
    },
    existing: {
      schools: 20,
      hospitals: 12
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 9 }
    ],
    lon: 27.569469,
    lat: 47.173273
  },
  {
    city_id: 'galați-romania',
    city_name: 'Galați',
    country: 'Romania',
    population_2040: 475308,
    density_2040: 2339,
    category: 'composite' as const,
    severity_2040: 53,
    tier: 'Watch' as const,
    required: {
      schools: 35,
      hospitals: 1
    },
    existing: {
      schools: 29,
      hospitals: 8
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 9 }
    ],
    lon: 28.007555,
    lat: 45.413997
  },
  {
    city_id: 'szeged-hungary',
    city_name: 'Szeged',
    country: 'Hungary',
    population_2040: 521654,
    density_2040: 2947,
    category: 'composite' as const,
    severity_2040: 50,
    tier: 'Watch' as const,
    required: {
      schools: 13,
      hospitals: 6
    },
    existing: {
      schools: 57,
      hospitals: 4
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 20.194050,
    lat: 46.202900
  },
  {
    city_id: 'klagenfurt-austria',
    city_name: 'Klagenfurt',
    country: 'Austria',
    population_2040: 216922,
    density_2040: 2512,
    category: 'composite' as const,
    severity_2040: 49,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 1
    },
    existing: {
      schools: 38,
      hospitals: 4
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 }
    ],
    lon: 14.296100,
    lat: 46.635895
  },
  {
    city_id: 'kranj-slovenia',
    city_name: 'Kranj',
    country: 'Slovenia',
    population_2040: 56409,
    density_2040: 1927,
    category: 'composite' as const,
    severity_2040: 49,
    tier: 'Watch' as const,
    required: {
      schools: 3,
      hospitals: 0
    },
    existing: {
      schools: 5,
      hospitals: 3
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 }
    ],
    lon: 14.346097,
    lat: 46.232446
  },
  {
    city_id: 'velenje-slovenia',
    city_name: 'Velenje',
    country: 'Slovenia',
    population_2040: 48354,
    density_2040: 1927,
    category: 'health' as const,
    severity_2040: 49,
    tier: 'Watch' as const,
    required: {
      schools: 3,
      hospitals: 1
    },
    existing: {
      schools: 4,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'Infrastructure Gap', contribution: 52 },
      { feature: 'Regional Growth', contribution: 15 }
    ],
    lon: 15.125862,
    lat: 46.353932
  },
  {
    city_id: 'tartu-estonia',
    city_name: 'Tartu',
    country: 'Estonia',
    population_2040: 299540,
    density_2040: 2344,
    category: 'composite' as const,
    severity_2040: 48,
    tier: 'Watch' as const,
    required: {
      schools: 9,
      hospitals: 3
    },
    existing: {
      schools: 31,
      hospitals: 2
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 26.709867,
    lat: 58.372638
  },
  {
    city_id: 'celje-slovenia',
    city_name: 'Celje',
    country: 'Slovenia',
    population_2040: 76539,
    density_2040: 1926,
    category: 'composite' as const,
    severity_2040: 48,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 0
    },
    existing: {
      schools: 13,
      hospitals: 1
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 }
    ],
    lon: 15.264183,
    lat: 46.232484
  },
  {
    city_id: 'bruges-belgium',
    city_name: 'Bruges',
    country: 'Belgium',
    population_2040: 94658,
    density_2040: 1987,
    category: 'health' as const,
    severity_2040: 47,
    tier: 'Watch' as const,
    required: {
      schools: 12,
      hospitals: 2
    },
    existing: {
      schools: 1,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 3.717049,
    lat: 50.507583
  },
  {
    city_id: 'ghent-belgium',
    city_name: 'Ghent',
    country: 'Belgium',
    population_2040: 47351,
    density_2040: 1988,
    category: 'health' as const,
    severity_2040: 47,
    tier: 'Watch' as const,
    required: {
      schools: 5,
      hospitals: 1
    },
    existing: {
      schools: 1,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 3.710284,
    lat: 51.045359
  },
  {
    city_id: 'antwerpen-belgium',
    city_name: 'Antwerpen',
    country: 'Belgium',
    population_2040: 47351,
    density_2040: 1988,
    category: 'health' as const,
    severity_2040: 47,
    tier: 'Watch' as const,
    required: {
      schools: 5,
      hospitals: 1
    },
    existing: {
      schools: 1,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 3.985889,
    lat: 50.941025
  },
  {
    city_id: 'banská-bystrica-slovakia',
    city_name: 'Banská Bystrica',
    country: 'Slovakia',
    population_2040: 196542,
    density_2040: 2295,
    category: 'education' as const,
    severity_2040: 47,
    tier: 'Watch' as const,
    required: {
      schools: 19,
      hospitals: 0
    },
    existing: {
      schools: 8,
      hospitals: 4
    },
    top_drivers: [
      { feature: 'School Infrastructure Gap', contribution: 58 },
      { feature: 'Infrastructure Gap', contribution: 33 },
      { feature: 'Economic Development Pressure', contribution: 6 }
    ],
    lon: 19.155748,
    lat: 48.738789
  },
  {
    city_id: 'narva-estonia',
    city_name: 'Narva',
    country: 'Estonia',
    population_2040: 84686,
    density_2040: 1827,
    category: 'health' as const,
    severity_2040: 43,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 2
    },
    existing: {
      schools: 11,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 28.194176,
    lat: 59.371773
  },
  {
    city_id: 'pärnu-estonia',
    city_name: 'Pärnu',
    country: 'Estonia',
    population_2040: 79558,
    density_2040: 1827,
    category: 'composite' as const,
    severity_2040: 43,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 0
    },
    existing: {
      schools: 13,
      hospitals: 2
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 24.536883,
    lat: 58.369293
  },
  {
    city_id: 'győr-hungary',
    city_name: 'Győr',
    country: 'Hungary',
    population_2040: 374316,
    density_2040: 2214,
    category: 'health' as const,
    severity_2040: 42,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 7
    },
    existing: {
      schools: 51,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 17.636865,
    lat: 47.615028
  },
  {
    city_id: 'pécs-hungary',
    city_name: 'Pécs',
    country: 'Hungary',
    population_2040: 488548,
    density_2040: 2211,
    category: 'composite' as const,
    severity_2040: 42,
    tier: 'Watch' as const,
    required: {
      schools: 10,
      hospitals: 0
    },
    existing: {
      schools: 56,
      hospitals: 10
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 18.198968,
    lat: 46.072699
  },
  {
    city_id: 'miskolc-hungary',
    city_name: 'Miskolc',
    country: 'Hungary',
    population_2040: 389073,
    density_2040: 2213,
    category: 'composite' as const,
    severity_2040: 42,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 4
    },
    existing: {
      schools: 57,
      hospitals: 3
    },
    top_drivers: [
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 20.783941,
    lat: 48.085343
  },
  {
    city_id: 'debrecen-hungary',
    city_name: 'Debrecen',
    country: 'Hungary',
    population_2040: 363245,
    density_2040: 2214,
    category: 'health' as const,
    severity_2040: 42,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 7
    },
    existing: {
      schools: 56,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 8 }
    ],
    lon: 21.606376,
    lat: 47.555378
  },
  {
    city_id: 'bucharest-romania',
    city_name: 'Bucharest',
    country: 'Romania',
    population_2040: 7238,
    density_2040: 1447,
    category: 'health' as const,
    severity_2040: 42,
    tier: 'Watch' as const,
    required: {
      schools: 0,
      hospitals: 0
    },
    existing: {
      schools: 1,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 50 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 9 }
    ],
    lon: 26.047903,
    lat: 44.445058
  },
  {
    city_id: 'žilina-slovakia',
    city_name: 'Žilina',
    country: 'Slovakia',
    population_2040: 73805,
    density_2040: 1788,
    category: 'health' as const,
    severity_2040: 42,
    tier: 'Watch' as const,
    required: {
      schools: 5,
      hospitals: 1
    },
    existing: {
      schools: 5,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 75 },
      { feature: 'Infrastructure Gap', contribution: 55 },
      { feature: 'Economic Development Pressure', contribution: 6 }
    ],
    lon: 18.708524,
    lat: 49.213970
  },
  {
    city_id: 'daugavpils-latvia',
    city_name: 'Daugavpils',
    country: 'Latvia',
    population_2040: 407453,
    density_2040: 2008,
    category: 'health' as const,
    severity_2040: 33,
    tier: 'Low' as const,
    required: {
      schools: 46,
      hospitals: 6
    },
    existing: {
      schools: 9,
      hospitals: 1
    },
    top_drivers: [
      { feature: 'Hospital Infrastructure Crisis', contribution: 65 },
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 55 }
    ],
    lon: 26.533046,
    lat: 55.867453
  },
  {
    city_id: 'liepāja-latvia',
    city_name: 'Liepāja',
    country: 'Latvia',
    population_2040: 407453,
    density_2040: 2008,
    category: 'composite' as const,
    severity_2040: 32,
    tier: 'Low' as const,
    required: {
      schools: 37,
      hospitals: 3
    },
    existing: {
      schools: 18,
      hospitals: 4
    },
    top_drivers: [
      { feature: 'Infrastructure Gap', contribution: 46 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Economic Development Pressure', contribution: 9 }
    ],
    lon: 21.025554,
    lat: 56.523815
  },
  {
    city_id: 'jelgava-latvia',
    city_name: 'Jelgava',
    country: 'Latvia',
    population_2040: 329764,
    density_2040: 2010,
    category: 'education' as const,
    severity_2040: 32,
    tier: 'Low' as const,
    required: {
      schools: 34,
      hospitals: 3
    },
    existing: {
      schools: 11,
      hospitals: 3
    },
    top_drivers: [
      { feature: 'School Infrastructure Gap', contribution: 60 },
      { feature: 'Infrastructure Gap', contribution: 52 },
      { feature: 'Economic Development Pressure', contribution: 9 }
    ],
    lon: 23.740837,
    lat: 56.672638
  },
  {
    city_id: 'vienna-austria',
    city_name: 'Vienna',
    country: 'Austria',
    population_2040: 1530,
    density_2040: 306,
    category: 'health' as const,
    severity_2040: 29,
    tier: 'Low' as const,
    required: {
      schools: 0,
      hospitals: 0
    },
    existing: {
      schools: 0,
      hospitals: 0
    },
    top_drivers: [
      { feature: 'Complete Hospital Infrastructure Gap', contribution: 50 },
      { feature: 'Regional Growth', contribution: 15 },
      { feature: 'Service Capacity Gap', contribution: 15 }
    ],
    lon: 16.452054,
    lat: 48.256904
  },
];

/**
 * STRESS DRIVER ANALYSIS SUMMARY
 * ===============================
 * Total cities: 70 European cities
 * Data sources: Real infrastructure gaps, population projections, economic indicators
 * 
 * Category breakdown:
 * - Health-focused stress: 39 cities (55.7%)
 * - Composite stress: 25 cities (35.7%) 
 * - Education-focused stress: 6 cities (8.6%)
 * 
 * Most common stress drivers:
 * 1. Infrastructure Gap (42 cities) - General infrastructure capacity shortfall
 * 2. Regional Growth (29 cities) - European regional development pressure
 * 3. Economic Development Pressure (26 cities) - GDP/unemployment impacts
 * 4. School Infrastructure Gap (25 cities) - Education facility shortfalls
 * 5. Complete Hospital Infrastructure Gap (20 cities) - Critical health facility crisis
 * 6. Hospital Infrastructure Crisis (19 cities) - Severe health facility pressure
 * 
 * Highest stress cities:
 * - Liège, Belgium: 100% severity (Complete Hospital Infrastructure Gap)
 * - Mosta, Malta: 100% severity (Complete Hospital Infrastructure Gap)
 * - Birkirkara, Malta: 100% severity (Complete Hospital Infrastructure Gap)
 * - Qormi, Malta: 100% severity (Complete Hospital Infrastructure Gap)
 * - Lisboa, Portugal: 100% severity (Hospital Infrastructure Crisis)
 */

export const stressDriverCounts = {
  'Infrastructure Gap': 42,
  'Regional Growth': 29,
  'Economic Development Pressure': 26,
  'School Infrastructure Gap': 25,
  'Complete Hospital Infrastructure Gap': 20,
  'Hospital Infrastructure Crisis': 19,
  'Service Capacity Gap': 18,
  'Population Density': 14
};

export const categoryBreakdown = {
  'health': 39,
  'composite': 25,
  'education': 6
};

export const totalCities = 70;

/**
 * Helper function to get city data by ID
 */
export const getCityById = (cityId: string): CityScore | undefined => {
  return cities.find(city => city.city_id === cityId);
};

/**
 * Helper function to get cities by country
 */
export const getCitiesByCountry = (country: string): CityScore[] => {
  return cities.filter(city => city.country === country);
};

/**
 * Helper function to get cities by tier
 */
export const getCitiesByTier = (tier: string): CityScore[] => {
  return cities.filter(city => city.tier === tier);
};

/**
 * Main function to get all city scores - matches App.tsx import expectations
 * Returns a Promise to maintain compatibility with async loading pattern
 */
export const getCityScores = async (): Promise<CityScore[]> => {
  // Simulate brief loading delay for UX consistency
  await new Promise(resolve => setTimeout(resolve, 100));
  return cities;
};
