/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        'tier-low': '#10b981',
        'tier-watch': '#f59e0b',
        'tier-concern': '#f97316',
        'tier-high': '#ef4444',
        'tier-critical': '#dc2626',
      }
    },
  },
  plugins: [],
}
