import React from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container, Typography, Box, Grid, Card, CardContent,
  Button, useTheme
} from '@mui/material';
import {
  Psychology, CloudUpload, Settings, Rocket
} from '@mui/icons-material';

const PlatformSelection = () => {
  const navigate = useNavigate();
  const theme = useTheme();

  return (
    <Container maxWidth="lg" sx={{ py: 8 }}>
      <Box sx={{ textAlign: 'center', mb: 6 }}>
        <Typography variant="h2" gutterBottom sx={{ fontWeight: 700 }}>
          🌉 Integration Builder
        </Typography>
        <Typography variant="h5" color="text.secondary" gutterBottom>
          Build intelligent API-based integration agents without writing code
        </Typography>
        <Typography variant="body1" color="text.secondary">
          Create deployable agents that understand natural language and connect to any API
        </Typography>
      </Box>

      <Grid container spacing={4}>
        {/* Universal Platform Builder */}
        <Grid item xs={12} md={6}>
          <Card 
            sx={{ 
              height: '100%',
              cursor: 'pointer',
              transition: 'all 0.3s ease',
              '&:hover': {
                transform: 'translateY(-4px)',
                boxShadow: '0 12px 40px rgba(0, 0, 0, 0.15)'
              }
            }}
            onClick={() => navigate('/universal')}
          >
            <CardContent sx={{ p: 4, textAlign: 'center' }}>
              <Psychology sx={{ fontSize: 60, color: 'primary.main', mb: 2 }} />
              <Typography variant="h4" gutterBottom sx={{ fontWeight: 600 }}>
                🤖 Universal Platform Builder
              </Typography>
              <Typography variant="body1" color="text.secondary" sx={{ mb: 3 }}>
                Build integrations for any API platform using AI analysis and OpenAPI specifications
              </Typography>
              
              <Box sx={{ mb: 3 }}>
                <Typography variant="h6" gutterBottom sx={{ color: 'primary.main' }}>
                  ✨ Features
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                  • AI-powered platform analysis
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                  • OpenAPI/Swagger file upload
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                  • Dynamic capability generation
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                  • Custom capability editing
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  • Universal platform support
                </Typography>
              </Box>

              <Button
                variant="contained"
                size="large"
                startIcon={<Rocket />}
                sx={{ 
                  px: 4, 
                  py: 1.5,
                  fontSize: '1.1rem',
                  fontWeight: 600
                }}
              >
                Start Building
              </Button>
            </CardContent>
          </Card>
        </Grid>

        {/* Legacy Builder */}
        <Grid item xs={12} md={6}>
          <Card 
            sx={{ 
              height: '100%',
              cursor: 'pointer',
              transition: 'all 0.3s ease',
              opacity: 0.7,
              '&:hover': {
                transform: 'translateY(-4px)',
                boxShadow: '0 12px 40px rgba(0, 0, 0, 0.15)',
                opacity: 1
              }
            }}
            onClick={() => navigate('/define')}
          >
            <CardContent sx={{ p: 4, textAlign: 'center' }}>
              <Settings sx={{ fontSize: 60, color: 'text.secondary', mb: 2 }} />
              <Typography variant="h4" gutterBottom sx={{ fontWeight: 600 }}>
                ⚙️ Legacy Builder
              </Typography>
              <Typography variant="body1" color="text.secondary" sx={{ mb: 3 }}>
                Traditional platform-specific integration builder (deprecated)
              </Typography>
              
              <Box sx={{ mb: 3 }}>
                <Typography variant="h6" gutterBottom sx={{ color: 'text.secondary' }}>
                  📋 Supported Platforms
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                  • Notion, Slack, Gmail, GitHub
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                  • Hardcoded platform support
                </Typography>
                <Typography variant="body2" color="text.secondary" sx={{ mb: 1 }}>
                  • Limited customization
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  • Manual configuration
                </Typography>
              </Box>

              <Button
                variant="outlined"
                size="large"
                startIcon={<Settings />}
                sx={{ 
                  px: 4, 
                  py: 1.5,
                  fontSize: '1.1rem',
                  fontWeight: 600
                }}
              >
                Use Legacy Builder
              </Button>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      <Box sx={{ mt: 6, textAlign: 'center' }}>
        <Typography variant="h6" gutterBottom sx={{ color: 'primary.main' }}>
          🚀 What You Can Build
        </Typography>
        <Typography variant="body1" color="text.secondary">
          Create intelligent agents that understand natural language and can integrate with any API platform
        </Typography>
      </Box>
    </Container>
  );
};

export default PlatformSelection; 