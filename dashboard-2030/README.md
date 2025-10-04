# Urban Resource Stress 2030 Dashboard

A React + TypeScript dashboard for analyzing urban resource stress and infrastructure needs by 2030.

## Features

- **City Rankings**: Sortable table showing cities by resource stress severity
- **Interactive Filters**: Filter by country, category, population band, and search
- **City Detail Drawer**: Detailed view of each city's resource requirements vs existing capacity
- **CSV Export**: Download filtered data for further analysis
- **Responsive Design**: Works on desktop and mobile devices

## Data Contract

The application uses a stable data contract defined in `src/types/index.ts`:

```typescript
interface CityScore {
  city_id: string
  city_name: string
  country: string
  population_2030: number
  density_2030: number
  category: 'health' | 'education' | 'utilities' | 'composite'
  severity_2030: number // 0-100
  tier: 'Low' | 'Watch' | 'Concern' | 'High' | 'Critical'
  required: { schools: number, beds: number, water_m3_day: number }
  existing: { schools: number, beds: number, water_m3_day: number }
  top_drivers: Array<{ feature: string, contribution: number }>
  lon: number
  lat: number
}
```

## Switching from Mock to API

1. Update `src/data/mockData.ts` to use `fetch()` instead of mock data
2. Set `VITE_API_URL` environment variable
3. Ensure API returns the same data structure

```typescript
// Example API integration
export const getCityScores = async (): Promise<CityScore[]> => {
  const response = await fetch(`${import.meta.env.VITE_API_URL}/cities?year=2030&category=composite`)
  return response.json()
}
```

## Development

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

## Deployment

Deploy to Vercel or Netlify with environment variables:

- `VITE_API_URL`: Your API base URL
- `VITE_NODE_ENV`: Environment (development/production)

## Adding New Fields

1. Update the `CityScore` interface in `src/types/index.ts`
2. Update mock data in `src/data/mockData.ts`
3. Update CSV export in `src/utils/csvExport.ts`
4. Update components as needed

## Tier Classification

- **Low**: < 20 severity
- **Watch**: 20-39 severity  
- **Concern**: 40-59 severity
- **High**: 60-79 severity
- **Critical**: ≥ 80 severity
