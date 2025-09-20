import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Box, 
  Typography, 
  Container, 
  LinearProgress,
  CircularProgress,
  Paper,
  Grid,
  Chip,
  Alert
} from '@mui/material';
import { 
  ArrowBack, 
  CheckCircle,
  Search,
  Code,
  Api,
  Storage,
  Security,
  Speed,
  Analytics,
  AutoAwesome,
  Link
} from '@mui/icons-material';

const NeoCyberProcessing = () => {
  const navigate = useNavigate();
  const [currentStep, setCurrentStep] = useState(0);
  const [progress, setProgress] = useState(0);
  const [analysisData, setAnalysisData] = useState(null);
  const [error, setError] = useState('');

  const steps = [
    {
      icon: <Search sx={{ fontSize: 40, color: '#8e44f3' }} />,
      title: "Input Processing",
      description: "Validating and routing your request",
      color: '#8e44f3'
    },
    {
      icon: <AutoAwesome sx={{ fontSize: 40, color: '#3498db' }} />,
      title: "AI Discovery", 
      description: "Intelligent API endpoint discovery",
      color: '#3498db'
    },
    {
      icon: <Api sx={{ fontSize: 40, color: '#2ecc71' }} />,
      title: "LLM Analysis",
      description: "Extracting all endpoints and capabilities",
      color: '#2ecc71'
    },
    {
      icon: <Storage sx={{ fontSize: 40, color: '#e74c3c' }} />,
      title: "Endpoint Validation",
      description: "Cross-referencing and validating endpoints",
      color: '#e74c3c'
    },
    {
      icon: <Security sx={{ fontSize: 40, color: '#f39c12' }} />,
      title: "Capability Synthesis",
      description: "Organizing into user-friendly capabilities",
      color: '#f39c12'
    },
    {
      icon: <Analytics sx={{ fontSize: 40, color: '#9b59b6' }} />,
      title: "Package Generation",
      description: "Creating ADK integration package",
      color: '#9b59b6'
    }
  ];

  useEffect(() => {
    // Get analysis data from localStorage
    const storedData = localStorage.getItem('platformAnalysis');
    if (storedData) {
      try {
        const data = JSON.parse(storedData);
        setAnalysisData(data);
        console.log('Analysis data:', data);
      } catch (err) {
        console.error('Error parsing analysis data:', err);
        setError('Failed to load analysis results');
      }
    }

    // Simulate processing steps based on real data
    const timer = setInterval(() => {
      setProgress((prevProgress) => {
        if (prevProgress >= 100) {
          clearInterval(timer);
          setTimeout(() => {
            navigate('/capabilities');
          }, 1000);
          return 100;
        }
        return prevProgress + 3;
      });
    }, 150);

    const stepTimer = setInterval(() => {
      setCurrentStep((prevStep) => {
        if (prevStep >= steps.length - 1) {
          clearInterval(stepTimer);
          return prevStep;
        }
        return prevStep + 1;
      });
    }, 1500);

    return () => {
      clearInterval(timer);
      clearInterval(stepTimer);
    };
  }, [navigate]);

  const getProcessingPath = () => {
    const path = localStorage.getItem('processingPath');
    return path === 'automatic' ? 'Automatic Discovery' : 'Manual URL Processing';
  };

  const getPlatformName = () => {
    return localStorage.getItem('platformName') || 'Platform';
  };

  return (
    <Container maxWidth="lg" sx={{ py: 8 }}>
      <Box sx={{ textAlign: 'center', mb: 6 }}>
        <Typography variant="h3" sx={{ 
          color: 'text.primary', 
          fontWeight: 700, 
          mb: 2,
          background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
          backgroundClip: 'text',
          WebkitBackgroundClip: 'text',
          WebkitTextFillColor: 'transparent'
        }}>
          Analyzing {getPlatformName()}
        </Typography>
        <Typography variant="h6" sx={{ color: 'text.secondary', mb: 2 }}>
          {getProcessingPath()} - Discovering comprehensive capabilities
        </Typography>
        
        {analysisData && (
          <Alert severity="info" sx={{ mt: 2, background: 'rgba(59, 130, 246, 0.1)' }}>
            Found {analysisData.total_capabilities || 0} capabilities in {analysisData.processing_time || 0}s
          </Alert>
        )}

        {error && (
          <Alert severity="error" sx={{ mt: 2, background: 'rgba(239, 68, 68, 0.1)' }}>
            {error}
          </Alert>
        )}
      </Box>

      {/* Progress Bar */}
      <Box sx={{ mb: 6 }}>
        <LinearProgress 
          variant="determinate" 
          value={progress} 
          sx={{
            height: 8,
            borderRadius: 4,
            backgroundColor: 'rgba(255, 255, 255, 0.1)',
            '& .MuiLinearProgress-bar': {
              background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
              borderRadius: 4,
            }
          }}
        />
        <Typography variant="body2" sx={{ color: 'text.secondary', mt: 1, textAlign: 'center' }}>
          {Math.round(progress)}% Complete
        </Typography>
      </Box>

      {/* Current Step Display */}
      <Box sx={{ mb: 6 }}>
        <Paper
          elevation={0}
          sx={{
            background: 'rgba(28, 28, 30, 0.8)',
            backdropFilter: 'blur(12px)',
            border: '1px solid rgba(255, 255, 255, 0.1)',
            borderRadius: 3,
            p: 4,
            textAlign: 'center'
          }}
        >
          <Box sx={{ mb: 3 }}>
            {steps[currentStep]?.icon}
          </Box>
          <Typography variant="h5" sx={{ color: 'text.primary', mb: 2, fontWeight: 600 }}>
            {steps[currentStep]?.title}
          </Typography>
          <Typography variant="body1" sx={{ color: 'text.secondary' }}>
            {steps[currentStep]?.description}
          </Typography>
          
          {/* Show real data if available */}
          {analysisData && currentStep >= 2 && (
            <Box sx={{ mt: 3, p: 2, background: 'rgba(142, 68, 243, 0.1)', borderRadius: 2 }}>
              <Typography variant="body2" sx={{ color: 'primary.main', fontWeight: 600 }}>
                Real-time Results:
              </Typography>
              <Typography variant="body2" sx={{ color: 'text.secondary', mt: 1 }}>
                • {analysisData.total_capabilities || 0} capabilities discovered
                • Processing time: {analysisData.processing_time || 0}s
                • Method: {analysisData.discovery_method || 'Unknown'}
              </Typography>
            </Box>
          )}
        </Paper>
      </Box>

      {/* All Steps Grid */}
      <Grid container spacing={3}>
        {steps.map((step, index) => (
          <Grid item xs={12} sm={6} md={4} key={index}>
            <Paper
              elevation={0}
              sx={{
                background: index <= currentStep 
                  ? `rgba(${step.color}, 0.1)` 
                  : 'rgba(28, 28, 30, 0.8)',
                backdropFilter: 'blur(12px)',
                border: `1px solid ${index <= currentStep ? step.color + '50' : 'rgba(255, 255, 255, 0.1)'}`,
                borderRadius: 3,
                p: 3,
                textAlign: 'center',
                transition: 'all 0.3s ease',
                opacity: index <= currentStep ? 1 : 0.6
              }}
            >
              <Box sx={{ mb: 2 }}>
                {React.cloneElement(step.icon, { 
                  sx: { 
                    fontSize: 30, 
                    color: index <= currentStep ? step.color : 'rgba(255, 255, 255, 0.3)' 
                  } 
                })}
              </Box>
              <Typography variant="h6" sx={{ 
                color: 'text.primary', 
                mb: 1, 
                fontWeight: 600,
                fontSize: '0.9rem'
              }}>
                {step.title}
              </Typography>
              <Typography variant="body2" sx={{ 
                color: 'text.secondary',
                fontSize: '0.8rem'
              }}>
                {step.description}
              </Typography>
              {index <= currentStep && (
                <Box sx={{ mt: 2 }}>
                  <Chip 
                    label="✓ Complete" 
                    size="small"
                    sx={{ 
                      backgroundColor: step.color + '20',
                      color: step.color,
                      fontSize: '0.7rem'
                    }}
                  />
                </Box>
              )}
            </Paper>
          </Grid>
        ))}
      </Grid>

      {/* Loading Animation */}
      <Box sx={{ textAlign: 'center', mt: 6 }}>
        <CircularProgress 
          size={60}
          sx={{ 
            color: 'primary.main',
            mb: 2
          }}
        />
        <Typography variant="body2" sx={{ color: 'text.secondary' }}>
          Please wait while we analyze your platform...
        </Typography>
      </Box>
    </Container>
  );
};

export default NeoCyberProcessing; 