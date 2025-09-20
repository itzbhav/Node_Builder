import React from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Box, 
  Typography, 
  Button, 
  Container, 
  Paper,
  Chip,
  Stack
} from '@mui/material';
import { 
  RocketLaunch, 
  Code, 
  Build, 
  AutoAwesome 
} from '@mui/icons-material';

const NeoCyberLanding = () => {
  const navigate = useNavigate();

  const handleStartBuilding = () => {
    navigate('/platform-analysis');
  };

  return (
    <Box 
      sx={{
        minHeight: '100vh',
        background: 'linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%)',
        position: 'relative',
        overflow: 'hidden',
      }}
    >
      {/* Cyber Grid Background */}
      <Box
        sx={{
          position: 'absolute',
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          backgroundImage: `
            linear-gradient(rgba(142, 68, 243, 0.1) 1px, transparent 1px),
            linear-gradient(90deg, rgba(142, 68, 243, 0.1) 1px, transparent 1px)
          `,
          backgroundSize: '20px 20px',
          opacity: 0.3,
        }}
      />

      {/* Floating Orbs */}
      <Box
        sx={{
          position: 'absolute',
          top: '20%',
          left: '10%',
          width: 100,
          height: 100,
          borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(142, 68, 243, 0.3) 0%, transparent 70%)',
          animation: 'float 6s ease-in-out infinite',
        }}
      />
      <Box
        sx={{
          position: 'absolute',
          top: '60%',
          right: '15%',
          width: 80,
          height: 80,
          borderRadius: '50%',
          background: 'radial-gradient(circle, rgba(59, 130, 246, 0.3) 0%, transparent 70%)',
          animation: 'float 8s ease-in-out infinite',
        }}
      />

      <Container maxWidth="lg" sx={{ position: 'relative', zIndex: 1 }}>
        {/* Header */}
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', py: 4 }}>
          <Typography 
            variant="h4" 
            sx={{ 
              fontWeight: 700, 
              background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
              backgroundClip: 'text',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
            }}
          >
            Integration Builder
          </Typography>
          <Button 
            variant="text" 
            sx={{ 
              color: 'text.secondary',
              '&:hover': { color: 'primary.main' }
            }}
          >
            Docs
          </Button>
        </Box>

        {/* Main Content */}
        <Box sx={{ 
          display: 'flex', 
          flexDirection: 'column', 
          alignItems: 'center', 
          justifyContent: 'center', 
          minHeight: '70vh',
          textAlign: 'center'
        }}>
          <Typography 
            variant="h1" 
            sx={{ 
              fontWeight: 700,
              mb: 3,
              background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
              backgroundClip: 'text',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
              fontSize: { xs: '2.5rem', md: '4rem' },
            }}
          >
            Build AI-powered integrations in minutes
          </Typography>
          
          <Typography 
            variant="h5" 
            sx={{ 
              color: 'text.secondary',
              mb: 6,
              maxWidth: 600,
              fontWeight: 400,
            }}
          >
            Create agents for platforms with only one line
          </Typography>

          {/* Feature Pills */}
          <Stack direction="row" spacing={2} sx={{ mb: 6, flexWrap: 'wrap', justifyContent: 'center' }}>
            <Chip 
              icon={<AutoAwesome />} 
              label="AI-Powered" 
              sx={{ 
                background: 'rgba(142, 68, 243, 0.2)',
                color: 'primary.main',
                border: '1px solid rgba(142, 68, 243, 0.3)',
                '&:hover': {
                  background: 'rgba(142, 68, 243, 0.3)',
                }
              }}
            />
            <Chip 
              icon={<Code />} 
              label="No-Code" 
              sx={{ 
                background: 'rgba(59, 130, 246, 0.2)',
                color: 'secondary.main',
                border: '1px solid rgba(59, 130, 246, 0.3)',
                '&:hover': {
                  background: 'rgba(59, 130, 246, 0.3)',
                }
              }}
            />
            <Chip 
              icon={<Build />} 
              label="Enterprise Ready" 
              sx={{ 
                background: 'rgba(16, 185, 129, 0.2)',
                color: '#10b981',
                border: '1px solid rgba(16, 185, 129, 0.3)',
                '&:hover': {
                  background: 'rgba(16, 185, 129, 0.3)',
                }
              }}
            />
          </Stack>

          {/* CTA Button */}
          <Button
            variant="contained"
            size="large"
            startIcon={<RocketLaunch />}
            onClick={handleStartBuilding}
            sx={{
              background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
              px: 4,
              py: 2,
              fontSize: '1.1rem',
              fontWeight: 600,
              borderRadius: 3,
              boxShadow: '0 0 30px rgba(142, 68, 243, 0.4)',
              '&:hover': {
                background: 'linear-gradient(45deg, #a855f7, #c084fc)',
                boxShadow: '0 0 40px rgba(142, 68, 243, 0.6)',
                transform: 'translateY(-2px)',
              },
              transition: 'all 0.3s ease',
            }}
          >
            Start Building
          </Button>
        </Box>
      </Container>
    </Box>
  );
};

export default NeoCyberLanding; 