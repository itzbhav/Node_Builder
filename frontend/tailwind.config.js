/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'Manrope', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
      },
      colors: {
        // Neo-Cyber Color Palette
        background: {
          DEFAULT: '#0a0a0a',
          secondary: '#111111',
          tertiary: '#1a1a1a',
        },
        surface: {
          DEFAULT: '#1c1c1e',
          secondary: '#2a2a2c',
          glass: 'rgba(28, 28, 30, 0.8)',
        },
        accent: {
          primary: '#8e44f3',
          secondary: '#a855f7',
          tertiary: '#c084fc',
          glow: 'rgba(142, 68, 243, 0.4)',
        },
        neon: {
          purple: '#8e44f3',
          blue: '#3b82f6',
          green: '#10b981',
          pink: '#ec4899',
        },
        text: {
          primary: '#ffffff',
          secondary: '#a1a1aa',
          muted: '#71717a',
        },
        border: {
          DEFAULT: 'rgba(255, 255, 255, 0.1)',
          glow: 'rgba(142, 68, 243, 0.3)',
        }
      },
      boxShadow: {
        'neon': '0 0 20px rgba(142, 68, 243, 0.4)',
        'neon-purple': '0 0 30px rgba(142, 68, 243, 0.6)',
        'neon-blue': '0 0 30px rgba(59, 130, 246, 0.6)',
        'neon-green': '0 0 30px rgba(16, 185, 129, 0.6)',
        'glass': '0 8px 32px rgba(0, 0, 0, 0.4)',
        'depth': '0 20px 40px rgba(0, 0, 0, 0.6)',
      },
      backdropBlur: {
        'xs': '2px',
        'sm': '4px',
        'md': '8px',
        'lg': '12px',
        'xl': '16px',
      },
      animation: {
        'glow': 'glow 2s ease-in-out infinite',
        'pulse-glow': 'pulse-glow 2s ease-in-out infinite',
        'shimmer': 'shimmer 2s ease-in-out infinite',
        'float': 'float 6s ease-in-out infinite',
        'slide-up': 'slide-up 0.5s ease-out',
        'fade-in': 'fade-in 0.5s ease-out',
      },
      keyframes: {
        glow: {
          '0%, 100%': { opacity: '0.3' },
          '50%': { opacity: '0.8' },
        },
        'pulse-glow': {
          '0%': {
            boxShadow: '0 0 5px rgba(142, 68, 243, 0.3)',
            transform: 'scale(1)'
          },
          '50%': {
            boxShadow: '0 0 20px rgba(142, 68, 243, 0.6)',
            transform: 'scale(1.05)'
          },
          '100%': {
            boxShadow: '0 0 5px rgba(142, 68, 243, 0.3)',
            transform: 'scale(1)'
          },
        },
        shimmer: {
          '0%': { transform: 'translateX(-100%)' },
          '100%': { transform: 'translateX(100%)' },
        },
        float: {
          '0%, 100%': { transform: 'translateY(0px)' },
          '50%': { transform: 'translateY(-10px)' },
        },
        'slide-up': {
          '0%': { transform: 'translateY(20px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        'fade-in': {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
      },
      backgroundImage: {
        'gradient-radial': 'radial-gradient(var(--tw-gradient-stops))',
        'gradient-conic': 'conic-gradient(from 180deg at 50% 50%, var(--tw-gradient-stops))',
        'cyber-grid': 'linear-gradient(rgba(142, 68, 243, 0.1) 1px, transparent 1px), linear-gradient(90deg, rgba(142, 68, 243, 0.1) 1px, transparent 1px)',
      },
      backgroundSize: {
        'grid': '20px 20px',
      },
    },
  },
  plugins: [],
} 