import React from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import {
  AppBar,
  Toolbar,
  Typography,
  Button,
  Box,
  Stepper,
  Step,
  StepLabel,
  useTheme,
  alpha,
  Container
} from '@mui/material';
import {
  Build,
  Home,
  Dashboard
} from '@mui/icons-material';

import { useIntegration } from '../context/IntegrationContext';

const steps = [
  'Choose Platform',
  'Define Capabilities', 
  'Setup Authentication',
  'Review & Generate',
  'Deploy'
];

function Navbar() {
  const theme = useTheme();
  const navigate = useNavigate();
  const location = useLocation();
  const { currentStep, platform, resetIntegration } = useIntegration();

  const handleReset = () => {
    resetIntegration();
    navigate('/');
  };

  const isBuilderFlow = location.pathname !== '/dashboard' && location.pathname !== '/';
  const showStepper = isBuilderFlow && platform;

  return (
    <AppBar 
      position="fixed" 
      elevation={0}
      sx={{
        backgroundColor: 'background.paper',
        borderBottom: `1px solid ${alpha(theme.palette.divider, 0.1)}`,
        backdropFilter: 'blur(10px)',
      }}
    >
      <Container maxWidth="lg">
        <Toolbar sx={{ px: 0 }}>
          {/* Logo */}
          <Box 
            sx={{ 
              display: 'flex', 
              alignItems: 'center', 
              cursor: 'pointer',
              mr: 4
            }}
            onClick={() => navigate('/')}
          >
            <Build 
              sx={{ 
                mr: 1, 
                color: 'primary.main',
                fontSize: 28
              }} 
            />
            <Typography 
              variant="h6" 
              sx={{ 
                fontWeight: 700,
                background: 'linear-gradient(135deg, #2563eb 0%, #8b5cf6 100%)',
                backgroundClip: 'text',
                WebkitBackgroundClip: 'text',
                WebkitTextFillColor: 'transparent',
              }}
            >
              Integration Builder
            </Typography>
          </Box>

          {/* Stepper - only show during builder flow */}
          {showStepper && (
            <Box sx={{ flexGrow: 1, mx: 4 }}>
              <Stepper 
                activeStep={currentStep} 
                alternativeLabel
                sx={{
                  '& .MuiStepLabel-root': {
                    '& .MuiStepLabel-label': {
                      fontSize: '0.75rem',
                      fontWeight: 500,
                      color: 'text.secondary',
                      '&.Mui-active': {
                        color: 'primary.main',
                        fontWeight: 600,
                      },
                      '&.Mui-completed': {
                        color: 'primary.main',
                      },
                    },
                  },
                  '& .MuiStepIcon-root': {
                    fontSize: '1.5rem',
                    '&.Mui-active': {
                      color: 'primary.main',
                    },
                    '&.Mui-completed': {
                      color: 'primary.main',
                    },
                  },
                  '& .MuiStepConnector-line': {
                    borderColor: alpha(theme.palette.primary.main, 0.2),
                  },
                }}
              >
                {steps.slice(0, 4).map((label) => (
                  <Step key={label}>
                    <StepLabel>{label}</StepLabel>
                  </Step>
                ))}
              </Stepper>
            </Box>
          )}

          {/* Spacer */}
          <Box sx={{ flexGrow: 1 }} />

          {/* Navigation buttons */}
          <Box sx={{ display: 'flex', gap: 1 }}>
            {location.pathname !== '/' && (
              <Button
                color="inherit"
                startIcon={<Home />}
                onClick={() => navigate('/')}
                sx={{ 
                  color: 'text.primary',
                  '&:hover': {
                    backgroundColor: alpha(theme.palette.primary.main, 0.08),
                  }
                }}
              >
                Home
              </Button>
            )}
            
            <Button
              color="inherit"
              startIcon={<Dashboard />}
              onClick={() => navigate('/dashboard')}
              sx={{ 
                color: 'text.primary',
                '&:hover': {
                  backgroundColor: alpha(theme.palette.primary.main, 0.08),
                }
              }}
            >
              Dashboard
            </Button>

            {/* Reset button during builder flow */}
            {isBuilderFlow && platform && (
              <Button
                variant="outlined"
                onClick={handleReset}
                size="small"
                sx={{ 
                  borderColor: alpha(theme.palette.primary.main, 0.3),
                  color: 'primary.main',
                  '&:hover': {
                    borderColor: 'primary.main',
                    backgroundColor: alpha(theme.palette.primary.main, 0.08),
                  }
                }}
              >
                Start Over
              </Button>
            )}
          </Box>
        </Toolbar>
      </Container>
    </AppBar>
  );
}

export default Navbar; 