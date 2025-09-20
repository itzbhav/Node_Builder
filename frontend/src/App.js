import React from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import { ThemeProvider, createTheme } from '@mui/material/styles';
import CssBaseline from '@mui/material/CssBaseline';

// Neo-Cyber Components
import NeoCyberLanding from './components/NeoCyberLanding';
import NeoCyberPlatformAnalysis from './components/NeoCyberPlatformAnalysis';
import NeoCyberProcessing from './components/NeoCyberProcessing';
import NeoCyberCapabilities from './components/NeoCyberCapabilities';
import NeoCyberReview from './components/NeoCyberReview';

// Create Neo-Cyber Theme
const neoCyberTheme = createTheme({
  palette: {
    mode: 'dark',
    primary: {
      main: '#8e44f3',
      light: '#a855f7',
      dark: '#7c3aed',
    },
    secondary: {
      main: '#3b82f6',
      light: '#60a5fa',
      dark: '#2563eb',
    },
    background: {
      default: '#0a0a0a',
      paper: '#1c1c1e',
    },
    text: {
      primary: '#ffffff',
      secondary: '#a1a1aa',
    },
  },
  typography: {
    fontFamily: 'Inter, Manrope, system-ui, sans-serif',
    h1: {
      fontWeight: 700,
      fontSize: '2.5rem',
    },
    h2: {
      fontWeight: 600,
      fontSize: '2rem',
    },
    h3: {
      fontWeight: 600,
      fontSize: '1.5rem',
    },
  },
  components: {
    MuiButton: {
      styleOverrides: {
        root: {
          borderRadius: 8,
          textTransform: 'none',
          fontWeight: 600,
          boxShadow: '0 0 20px rgba(142, 68, 243, 0.4)',
          '&:hover': {
            boxShadow: '0 0 30px rgba(142, 68, 243, 0.6)',
          },
        },
      },
    },
    MuiCard: {
      styleOverrides: {
        root: {
          backgroundColor: 'rgba(28, 28, 30, 0.8)',
          backdropFilter: 'blur(12px)',
          border: '1px solid rgba(255, 255, 255, 0.1)',
          borderRadius: 12,
        },
      },
    },
  },
});

function App() {
  return (
    <ThemeProvider theme={neoCyberTheme}>
      <CssBaseline />
      <Router>
        <div className="App bg-background min-h-screen">
          <Routes>
            {/* Neo-Cyber Flow */}
            <Route path="/" element={<NeoCyberLanding />} />
            <Route path="/platform-analysis" element={<NeoCyberPlatformAnalysis />} />
            <Route path="/processing" element={<NeoCyberProcessing />} />
            <Route path="/capabilities" element={<NeoCyberCapabilities />} />
            <Route path="/review" element={<NeoCyberReview />} />
          </Routes>
        </div>
      </Router>
    </ThemeProvider>
  );
}

export default App; 