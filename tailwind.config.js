/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  darkMode: 'class',
  theme: {
    extend: {
      colors: {
        primary: '#6366f1', // Indigo
        secondary: '#ec4899', // Pink
        dark: '#1e293b',
        light: '#f8fafc'
      }
    },
  },
  plugins: [],
}
