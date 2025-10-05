# Urban Resource Stress 2030 Dashboard

A React + TypeScript dashboard for visualizing urban infrastructure stress predictions for 2030, featuring interactive maps, data tables, and comprehensive filtering.

## Features

### 🗺️ **Interactive Map Visualization**
- **HD Map Rendering**: MapLibre GL JS with retina display support
- **Dual Layer Modes**: Heatmap for regional patterns, circles for city details
- **Smart Zoom Behavior**: Heatmap at low zooms, circles at high zooms
- **Interactive Elements**: Hover tooltips, click to view city details
- **Accessibility**: Color-blind friendly options, high contrast mode

### 📊 **Data Analysis**
- **Interactive Rankings**: Sortable table showing cities ranked by stress severity
- **Resource Analysis**: Visual progress bars showing required vs existing infrastructure
- **Advanced Filtering**: Filter by country, category, population band, and search
- **City Details**: Detailed drawer showing stress drivers and resource gaps
- **CSV Export**: Export filtered data for further analysis

### 🎨 **User Experience**
- **Responsive Design**: Works on desktop and mobile devices
- **View Toggle**: Switch between table and map views
- **Real-time Sync**: Filters apply to both table and map simultaneously
- **Performance Optimized**: Smooth interactions with large datasets

## Tech Stack

- **React 18** with TypeScript
- **Vite** for fast development and building
- **MapLibre GL JS** for HD map rendering
- **Tailwind CSS** for styling
- **Lucide React** for icons
- **ESLint + Prettier** for code quality

## Getting Started

### Prerequisites

- Node.js 18+ 
- npm or yarn

### Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   npm install
   ```

3. Set up environment variables (optional):
   ```bash
   cp .env.example .env
   # Edit .env with your map provider credentials
   ```

4. Start the development server:
   ```bash
   npm run dev
   ```

5. Open [http://localhost:3000](http://localhost:3000) in your browser

## Map Configuration

### Environment Variables

Create a `.env` file in the project root:

```env
# Map Configuration
VITE_BASEMAP_STYLE_URL=https://api.maptiler.com/maps/streets-v2/style.json
VITE_BASEMAP_TOKEN=your_maptiler_token_here

# API Configuration (for future use)
VITE_API_URL=http://localhost:3001/api
```

### Map Providers

The app supports multiple map providers:

- **MapTiler** (default): High-quality vector tiles
- **Stadia Maps**: Open-source alternative
- **CARTO**: Enterprise mapping platform

### Basemap Styles

- **Streets**: Detailed street-level information
- **Satellite**: Aerial imagery
- **Terrain**: Topographic features
- **Dark**: Dark theme for reduced eye strain

## Project Structure

```
src/
├── components/              # React components
│   ├── FilterBar.tsx       # Filter controls
│   ├── RankingTable.tsx    # Data table
│   ├── CityDetailDrawer.tsx # City details
│   ├── Map.tsx             # Interactive map
│   ├── MapLegend.tsx       # Map legend
│   ├── AccessibilityControls.tsx # A11y controls
│   └── TierPill.tsx        # Severity badges
├── data/                   # Data providers
│   ├── csvDataLoader.ts    # Real city data with calculated stress drivers
│   ├── mockData.ts         # Legacy placeholder data (not used)
│   └── geoJsonData.ts      # GeoJSON conversion
├── hooks/                  # Custom React hooks
│   └── useFilters.ts       # Filter logic
├── types/                  # TypeScript definitions
│   ├── index.ts           # Data contracts
│   └── map.ts             # Map-specific types
├── utils/                  # Utility functions
│   ├── formatting.ts      # Number formatting
│   └── csvExport.ts       # CSV export
└── App.tsx                # Main application
```

## Data Contract

The application uses a consistent `CityScore` interface:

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
  required: { schools: number; hospitals: number }
  existing: { schools: number; hospitals: number }
  top_drivers: Array<{ feature: string; contribution: number }>
  lon: number
  lat: number
}
```

## Map Features

### Layer Modes

- **Heatmap**: Blends severity scores to show regional stress patterns
- **Circles**: Individual city markers with size based on severity

### Zoom Behavior

- **Zoom ≤ 6**: Heatmap layer active, shows regional patterns
- **Zoom ≥ 6**: Circle layer active, shows individual cities

### Interactions

- **Hover**: Shows city name, severity, and tier
- **Click**: Opens city detail drawer
- **Pan/Zoom**: Smooth navigation with MapLibre GL JS

## Data Integration

### Current Implementation

The app now uses real data from `src/data/csvDataLoader.ts` with calculated stress drivers based on:

1. **Real Infrastructure Analysis**: Hospital and school capacity gaps from ML predictions
2. **Population Projections**: 2040 demographic forecasts with growth rate analysis  
3. **Economic Indicators**: GDP per capita and unemployment data from World Bank
4. **Calculated Stress Drivers**: Real infrastructure shortfalls, not placeholder values

### Data Sources
- 70 European cities with comprehensive infrastructure analysis
- Real coordinates and population density projections
- Calculated severity scores based on actual infrastructure gaps

### Example API Integration

```typescript
export const getCityScores = async (): Promise<CityScore[]> => {
  const response = await fetch(`${import.meta.env.VITE_API_URL}/cities`)
  return response.json()
}
```

### Future Tile Service Integration

For production scale, consider implementing vector tiles:

#### Option A: PostGIS + pg_tileserv
```bash
# Install pg_tileserv
docker run -p 7800:7800 -e DATABASE_URL=postgresql://user:pass@host/db pramsey/pg_tileserv
```

#### Option B: Tippecanoe + MBTiles
```bash
# Convert GeoJSON to MBTiles
tippecanoe -o cities.mbtiles cities.geojson
# Serve with tileserver-gl
tileserver-gl cities.mbtiles
```

## Accessibility Features

### Color-Blind Friendly
- Toggle between standard and color-blind friendly color schemes
- Blue-magenta color ramp for better differentiation

### High Contrast Mode
- Enhanced contrast for better visibility
- Black borders and high contrast text

### Keyboard Navigation
- Tab navigation through all interactive elements
- Focus indicators for screen readers
- ARIA labels for map interactions

## Performance Optimizations

### Client-Side Optimizations
- Debounced hover queries
- Throttled redraws
- Precomputed tier and heatmap weights
- Memoized filter calculations

### Map Performance
- Vector tiles for HD rendering
- Efficient layer switching
- Optimized GeoJSON data structure

## Building for Production

```bash
npm run build
```

The built files will be in the `dist` directory.

## Deployment

### Static Hosting
The app can be deployed to any static hosting service:

- **Vercel**: Connect your GitHub repository
- **Netlify**: Drag and drop the `dist` folder
- **AWS S3**: Upload the `dist` folder to an S3 bucket

### Environment Variables
Set the following environment variables in your hosting platform:

- `VITE_BASEMAP_STYLE_URL`: Your map provider style URL
- `VITE_BASEMAP_TOKEN`: Your map provider API token
- `VITE_API_URL`: Your backend API URL (when ready)

## Development

### Code Quality
- ESLint for code linting
- Prettier for code formatting
- TypeScript for type safety

### Testing
```bash
npm run lint      # Run ESLint
npm run format    # Run Prettier
npm run type-check # Run TypeScript compiler
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests and linting
5. Submit a pull request

## License

MIT License - see LICENSE file for details