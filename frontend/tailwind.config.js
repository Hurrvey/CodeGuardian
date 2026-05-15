/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
      },
      colors: {
        primary: { DEFAULT: '#6366f1', light: '#818cf8', dark: '#4f46e5' },
        accent: { DEFAULT: '#8b5cf6', light: '#a78bfa' },
        surface: { DEFAULT: '#f8fafc', dark: '#0f172a' },
        sidebar: 'rgba(15, 23, 42, 0.95)',
        'risk-high': '#ef4444',
        'risk-medium': '#f97316',
        'risk-low': '#3b82f6',
        success: '#10b981',
        warning: '#f59e0b',
        danger: '#ef4444',
        'diff-bg': '#1e293b',
      },
    },
  },
  plugins: [],
}
