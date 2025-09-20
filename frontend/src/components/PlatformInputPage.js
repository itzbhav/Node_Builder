import React, { useState } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  TextField,
  Button,
  Container,
  Paper,
  Fade,
  Chip,
  Avatar,
  IconButton,
  Tooltip
} from '@mui/material';
import {
  PlayArrow,
  Bolt,
  IntegrationInstructions,
  AutoAwesome,
  Search,
  TrendingUp,
  Code,
  Build
} from '@mui/icons-material';
import { useNavigate } from 'react-router-dom';
import { useIntegration } from '../context/IntegrationContext';

const PlatformInputPage = () => {
  const navigate = useNavigate();
  const { actions } = useIntegration();
  const [platformName, setPlatformName] = useState('');
  const [isSubmitting, setIsSubmitting] = useState(false);

  const popularPlatforms = [
    { name: 'Slack', icon: '💬', color: '#4A154B' },
    { name: 'Notion', icon: '📝', color: '#000000' },
    { name: 'Gmail', icon: '📧', color: '#EA4335' },
    { name: 'Zoho Mail', icon: '📮', color: '#FF6B35' },
    { name: 'Discord', icon: '🎮', color: '#5865F2' },
    { name: 'Trello', icon: '📋', color: '#0079BF' },
    { name: 'GitHub', icon: '🐙', color: '#181717' },
    { name: 'Stripe', icon: '💳', color: '#6772E5' }
  ];

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!platformName.trim()) return;

    setIsSubmitting(true);
    
    try {
      // Store platform name in context
      await actions.analyzePlatform({
        platform_name: platformName.trim(),
        platform_description: `Integration for ${platformName.trim()} platform`
      });
      
      // Navigate to processing page
      navigate('/processing', { 
        state: { 
          platformName: platformName.trim(),
          platformIcon: popularPlatforms.find(p => 
            p.name.toLowerCase() === platformName.trim().toLowerCase()
          )?.icon || '🔧'
        }
      });
    } catch (error) {
      console.error('Error starting analysis:', error);
    } finally {
      setIsSubmitting(false);
    }
  };

  const handleQuickSelect = (platform) => {
    setPlatformName(platform.name);
  };

  return (
    <Box sx={{
      minHeight: '100vh',
      background: 'linear-gradient(135deg, #121212 0%, #1C1C1E 50%, #121212 100%)',
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      p: 3,
      position: 'relative',
      overflow: 'hidden'
    }}>
      {/* Animated background particles */}
      <Box sx={{
        position: 'absolute',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        background: 'radial-gradient(circle at 30% 20%, rgba(138, 43, 226, 0.1) 0%, transparent 50%), radial-gradient(circle at 70% 80%, rgba(34, 197, 94, 0.1) 0%, transparent 50%)',
        animation: 'pulse 4s ease-in-out infinite alternate',
        pointerEvents: 'none'
      }} />

      <Container maxWidth="md">
        <Fade in={true} timeout={800}>
          <Card sx={{
            background: 'rgba(28, 28, 30, 0.8)',
            backdropFilter: 'blur(20px)',
            border: '1px solid rgba(255, 255, 255, 0.1)',
            borderRadius: 4,
            boxShadow: '0 8px 32px rgba(0, 0, 0, 0.4)',
            position: 'relative',
            overflow: 'hidden'
          }}>
            {/* Glowing border effect */}
            <Box sx={{
              position: 'absolute',
              top: 0,
              left: 0,
              right: 0,
              bottom: 0,
              background: 'linear-gradient(45deg, transparent 30%, rgba(138, 43, 226, 0.1) 50%, transparent 70%)',
              borderRadius: 4,
              animation: 'glow 3s ease-in-out infinite',
              pointerEvents: 'none'
            }} />

            <CardContent sx={{ p: 6, position: 'relative', zIndex: 1 }}>
              {/* Header */}
              <Box sx={{ textAlign: 'center', mb: 4 }}>
                <Avatar sx={{
                  width: 80,
                  height: 80,
                  bgcolor: 'rgba(138, 43, 226, 0.2)',
                  border: '2px solid rgba(138, 43, 226, 0.3)',
                  mb: 3,
                  mx: 'auto'
                }}>
                  <IntegrationInstructions sx={{ fontSize: 40, color: '#8A2BE2' }} />
                </Avatar>
                
                <Typography variant="h3" sx={{
                  fontWeight: 700,
                  background: 'linear-gradient(135deg, #8A2BE2 0%, #22C55E 100%)',
                  backgroundClip: 'text',
                  WebkitBackgroundClip: 'text',
                  WebkitTextFillColor: 'transparent',
                  mb: 2
                }}>
                  Build Your Integration
                </Typography>
                
                <Typography variant="h6" color="text.secondary" sx={{ mb: 1 }}>
                  Which platform do you want to integrate with?
                </Typography>
                
                <Typography variant="body1" color="text.secondary">
                  Enter the platform name and we'll analyze its capabilities
                </Typography>
              </Box>

              {/* Platform Input Form */}
              <Box component="form" onSubmit={handleSubmit} sx={{ mb: 4 }}>
                <TextField
                  fullWidth
                  variant="outlined"
                  placeholder="e.g., Slack, Notion, Gmail, Zoho Mail..."
                  value={platformName}
                  onChange={(e) => setPlatformName(e.target.value)}
                  sx={{
                    '& .MuiOutlinedInput-root': {
                      background: 'rgba(255, 255, 255, 0.05)',
                      borderRadius: 3,
                      border: '1px solid rgba(255, 255, 255, 0.1)',
                      fontSize: '1.1rem',
                      '& fieldset': {
                        border: 'none'
                      },
                      '&:hover fieldset': {
                        border: '1px solid rgba(138, 43, 226, 0.3)'
                      },
                      '&.Mui-focused fieldset': {
                        border: '1px solid rgba(138, 43, 226, 0.5)',
                        boxShadow: '0 0 0 4px rgba(138, 43, 226, 0.1)'
                      },
                      '& input': {
                        color: 'white',
                        '&::placeholder': {
                          color: 'rgba(255, 255, 255, 0.5)',
                          opacity: 1
                        }
                      }
                    }
                  }}
                  InputProps={{
                    startAdornment: (
                      <Search sx={{ mr: 2, color: 'rgba(255, 255, 255, 0.5)' }} />
                    )
                  }}
                />

                <Button
                  type="submit"
                  fullWidth
                  variant="contained"
                  disabled={!platformName.trim() || isSubmitting}
                  startIcon={isSubmitting ? <Bolt /> : <PlayArrow />}
                  sx={{
                    mt: 3,
                    py: 2,
                    background: 'linear-gradient(135deg, #8A2BE2 0%, #22C55E 100%)',
                    borderRadius: 3,
                    fontSize: '1.1rem',
                    fontWeight: 600,
                    textTransform: 'none',
                    boxShadow: '0 4px 20px rgba(138, 43, 226, 0.3)',
                    '&:hover': {
                      background: 'linear-gradient(135deg, #7B1FA2 0%, #1E8A3E 100%)',
                      transform: 'translateY(-2px)',
                      boxShadow: '0 8px 25px rgba(138, 43, 226, 0.4)'
                    },
                    '&:disabled': {
                      background: 'rgba(255, 255, 255, 0.1)',
                      color: 'rgba(255, 255, 255, 0.3)'
                    }
                  }}
                >
                  {isSubmitting ? 'Analyzing Platform...' : 'Start Analysis'}
                </Button>
              </Box>

              {/* Popular Platforms */}
              <Box sx={{ mb: 3 }}>
                <Typography variant="h6" sx={{ mb: 2, color: 'text.secondary' }}>
                  Popular Platforms
                </Typography>
                
                <Box sx={{
                  display: 'flex',
                  flexWrap: 'wrap',
                  gap: 1,
                  justifyContent: 'center'
                }}>
                  {popularPlatforms.map((platform) => (
                    <Chip
                      key={platform.name}
                      label={platform.name}
                      avatar={<Avatar sx={{ bgcolor: platform.color }}>{platform.icon}</Avatar>}
                      onClick={() => handleQuickSelect(platform)}
                      sx={{
                        background: 'rgba(255, 255, 255, 0.05)',
                        border: '1px solid rgba(255, 255, 255, 0.1)',
                        color: 'white',
                        cursor: 'pointer',
                        transition: 'all 0.3s ease',
                        '&:hover': {
                          background: 'rgba(138, 43, 226, 0.2)',
                          border: '1px solid rgba(138, 43, 226, 0.3)',
                          transform: 'translateY(-2px)',
                          boxShadow: '0 4px 12px rgba(138, 43, 226, 0.2)'
                        }
                      }}
                    />
                  ))}
                </Box>
              </Box>

              {/* Features Preview */}
              <Paper sx={{
                background: 'rgba(255, 255, 255, 0.02)',
                border: '1px solid rgba(255, 255, 255, 0.05)',
                borderRadius: 3,
                p: 3
              }}>
                <Typography variant="h6" sx={{ mb: 2, color: 'text.secondary' }}>
                  What you'll get:
                </Typography>
                
                <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                  {[
                    { icon: <AutoAwesome />, text: 'AI-Powered Analysis' },
                    { icon: <Code />, text: 'Generated Code' },
                    { icon: <Build />, text: 'Ready-to-Deploy Agent' },
                    { icon: <TrendingUp />, text: 'Performance Optimized' }
                  ].map((feature, index) => (
                    <Box key={index} sx={{
                      display: 'flex',
                      alignItems: 'center',
                      gap: 1,
                      color: 'text.secondary'
                    }}>
                      {feature.icon}
                      <Typography variant="body2">{feature.text}</Typography>
                    </Box>
                  ))}
                </Box>
              </Paper>
            </CardContent>
          </Card>
        </Fade>
      </Container>

      <style jsx>{`
        @keyframes pulse {
          0% { opacity: 0.3; }
          100% { opacity: 0.6; }
        }
        
        @keyframes glow {
          0%, 100% { opacity: 0.3; }
          50% { opacity: 0.6; }
        }
      `}</style>
    </Box>
  );
};

export default PlatformInputPage; 