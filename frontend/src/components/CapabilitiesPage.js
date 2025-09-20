import React, { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Container,
  Grid,
  Button,
  Chip,
  Avatar,
  Fade,
  Slide,
  Paper,
  Checkbox,
  LinearProgress
} from '@mui/material';
import {
  CheckCircle,
  AutoAwesome,
  Bolt,
  IntegrationInstructions,
  Code,
  Build,
  TrendingUp,
  Send,
  Message,
  Person,
  Folder,
  Settings,
  Security,
  Analytics,
  Cloud,
  Storage,
  Notifications,
  Event,
  Payment,
  ShoppingCart,
  Email,
  Chat,
  VideoCall,
  FileUpload,
  Download,
  Share,
  Lock,
  Visibility,
  Speed,
  Assessment
} from '@mui/icons-material';
import { useLocation, useNavigate } from 'react-router-dom';
import { useIntegration } from '../context/IntegrationContext';

const CapabilitiesPage = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const { actions } = useIntegration();
  const [selectedCapabilities, setSelectedCapabilities] = useState([]);
  const [capabilities, setCapabilities] = useState([]);
  const [loading, setLoading] = useState(true);
  
  const platformName = location.state?.platformName || 'Platform';
  const platformIcon = location.state?.platformIcon || '🔧';

  // Mock capabilities data - in real app, this would come from backend analysis
  const mockCapabilities = [
    {
      id: 'send_message',
      name: 'Send Message',
      description: 'Send messages to channels or users',
      icon: <Send />,
      category: 'Communication',
      complexity: 'Low'
    },
    {
      id: 'create_channel',
      name: 'Create Channel',
      description: 'Create new channels or workspaces',
      icon: <Message />,
      category: 'Management',
      complexity: 'Medium'
    },
    {
      id: 'list_users',
      name: 'List Users',
      description: 'Retrieve list of users and their details',
      icon: <Person />,
      category: 'Data',
      complexity: 'Low'
    },
    {
      id: 'upload_file',
      name: 'Upload File',
      description: 'Upload files to the platform',
      icon: <FileUpload />,
      category: 'Files',
      complexity: 'Medium'
    },
    {
      id: 'download_file',
      name: 'Download File',
      description: 'Download files from the platform',
      icon: <Download />,
      category: 'Files',
      complexity: 'Low'
    },
    {
      id: 'share_content',
      name: 'Share Content',
      description: 'Share content with other users',
      icon: <Share />,
      category: 'Communication',
      complexity: 'Low'
    },
    {
      id: 'manage_permissions',
      name: 'Manage Permissions',
      description: 'Manage user permissions and access',
      icon: <Lock />,
      category: 'Security',
      complexity: 'High'
    },
    {
      id: 'view_analytics',
      name: 'View Analytics',
      description: 'Access platform analytics and insights',
      icon: <Analytics />,
      category: 'Analytics',
      complexity: 'Medium'
    },
    {
      id: 'create_webhook',
      name: 'Create Webhook',
      description: 'Set up webhooks for real-time events',
      icon: <Bolt />,
      category: 'Integration',
      complexity: 'High'
    },
    {
      id: 'manage_settings',
      name: 'Manage Settings',
      description: 'Configure platform settings',
      icon: <Settings />,
      category: 'Management',
      complexity: 'Medium'
    },
    {
      id: 'schedule_meeting',
      name: 'Schedule Meeting',
      description: 'Schedule and manage meetings',
      icon: <Event />,
      category: 'Communication',
      complexity: 'Medium'
    },
    {
      id: 'process_payment',
      name: 'Process Payment',
      description: 'Handle payment processing',
      icon: <Payment />,
      category: 'Finance',
      complexity: 'High'
    }
  ];

  useEffect(() => {
    // Simulate loading capabilities from backend
    const loadCapabilities = async () => {
      setLoading(true);
      
      // Simulate API call delay
      await new Promise(resolve => setTimeout(resolve, 1500));
      
      setCapabilities(mockCapabilities);
      setLoading(false);
    };

    loadCapabilities();
  }, []);

  const handleCapabilityToggle = (capabilityId) => {
    setSelectedCapabilities(prev => {
      if (prev.includes(capabilityId)) {
        return prev.filter(id => id !== capabilityId);
      } else {
        return [...prev, capabilityId];
      }
    });
  };

  const handleContinue = () => {
    const selectedCaps = capabilities.filter(cap => selectedCapabilities.includes(cap.id));
    
    navigate('/review', {
      state: {
        platformName,
        platformIcon,
        selectedCapabilities: selectedCaps,
        totalCapabilities: capabilities.length
      }
    });
  };

  const getComplexityColor = (complexity) => {
    switch (complexity) {
      case 'Low': return '#22C55E';
      case 'Medium': return '#F59E0B';
      case 'High': return '#EF4444';
      default: return '#6B7280';
    }
  };

  const getCategoryIcon = (category) => {
    switch (category) {
      case 'Communication': return <Message />;
      case 'Management': return <Settings />;
      case 'Data': return <Analytics />;
      case 'Files': return <FileUpload />;
      case 'Security': return <Lock />;
      case 'Analytics': return <Assessment />;
      case 'Integration': return <Bolt />;
      case 'Finance': return <Payment />;
      default: return <Code />;
    }
  };

  if (loading) {
    return (
      <Box sx={{
        minHeight: '100vh',
        background: 'linear-gradient(135deg, #121212 0%, #1C1C1E 50%, #121212 100%)',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        p: 3
      }}>
        <Card sx={{
          background: 'rgba(28, 28, 30, 0.8)',
          backdropFilter: 'blur(20px)',
          border: '1px solid rgba(255, 255, 255, 0.1)',
          borderRadius: 4,
          boxShadow: '0 8px 32px rgba(0, 0, 0, 0.4)',
          p: 4,
          textAlign: 'center'
        }}>
          <Typography variant="h5" sx={{ mb: 2 }}>
            Loading Capabilities...
          </Typography>
          <LinearProgress sx={{ 
            height: 8, 
            borderRadius: 4,
            bgcolor: 'rgba(255, 255, 255, 0.1)',
            '& .MuiLinearProgress-bar': {
              borderRadius: 4,
              background: 'linear-gradient(90deg, #8A2BE2 0%, #22C55E 100%)'
            }
          }} />
        </Card>
      </Box>
    );
  }

  return (
    <Box sx={{
      minHeight: '100vh',
      background: 'linear-gradient(135deg, #121212 0%, #1C1C1E 50%, #121212 100%)',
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

      <Container maxWidth="lg">
        <Fade in={true} timeout={800}>
          <Box>
            {/* Header */}
            <Box sx={{ textAlign: 'center', mb: 4 }}>
              <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 2, mb: 2 }}>
                <Avatar sx={{ bgcolor: 'rgba(34, 197, 94, 0.2)', fontSize: '1.5rem' }}>
                  {platformIcon}
                </Avatar>
                <Typography variant="h4" sx={{ fontWeight: 700 }}>
                  {platformName} Capabilities
                </Typography>
              </Box>
              
              <Typography variant="h6" color="text.secondary" sx={{ mb: 3 }}>
                Select the capabilities you want to include in your integration
              </Typography>
              
              <Box sx={{ display: 'flex', justifyContent: 'center', gap: 2, mb: 3 }}>
                <Chip 
                  label={`${selectedCapabilities.length} Selected`}
                  color="primary"
                  icon={<CheckCircle />}
                />
                <Chip 
                  label={`${capabilities.length} Total`}
                  variant="outlined"
                />
              </Box>
            </Box>

            {/* Capabilities Grid */}
            <Grid container spacing={3} sx={{ mb: 4 }}>
              {capabilities.map((capability, index) => (
                <Grid item xs={12} sm={6} md={4} key={capability.id}>
                  <Slide direction="up" in={true} timeout={index * 100}>
                    <Card
                      onClick={() => handleCapabilityToggle(capability.id)}
                      sx={{
                        background: 'rgba(28, 28, 30, 0.8)',
                        backdropFilter: 'blur(20px)',
                        border: selectedCapabilities.includes(capability.id) 
                          ? '2px solid rgba(34, 197, 94, 0.5)' 
                          : '1px solid rgba(255, 255, 255, 0.1)',
                        borderRadius: 3,
                        cursor: 'pointer',
                        transition: 'all 0.3s ease',
                        position: 'relative',
                        overflow: 'hidden',
                        '&:hover': {
                          transform: 'translateY(-4px) scale(1.02)',
                          boxShadow: selectedCapabilities.includes(capability.id)
                            ? '0 8px 32px rgba(34, 197, 94, 0.3)'
                            : '0 8px 32px rgba(138, 43, 226, 0.3)',
                          border: selectedCapabilities.includes(capability.id)
                            ? '2px solid rgba(34, 197, 94, 0.7)'
                            : '1px solid rgba(138, 43, 226, 0.5)'
                        }
                      }}
                    >
                      {/* Glowing border effect */}
                      {selectedCapabilities.includes(capability.id) && (
                        <Box sx={{
                          position: 'absolute',
                          top: 0,
                          left: 0,
                          right: 0,
                          bottom: 0,
                          background: 'linear-gradient(45deg, transparent 30%, rgba(34, 197, 94, 0.1) 50%, transparent 70%)',
                          borderRadius: 3,
                          animation: 'glow 2s ease-in-out infinite',
                          pointerEvents: 'none'
                        }} />
                      )}

                      <CardContent sx={{ p: 3, position: 'relative', zIndex: 1 }}>
                        <Box sx={{ display: 'flex', alignItems: 'flex-start', gap: 2 }}>
                          <Avatar sx={{
                            bgcolor: selectedCapabilities.includes(capability.id) 
                              ? 'rgba(34, 197, 94, 0.2)' 
                              : 'rgba(138, 43, 226, 0.2)',
                            color: selectedCapabilities.includes(capability.id) 
                              ? '#22C55E' 
                              : '#8A2BE2'
                          }}>
                            {capability.icon}
                          </Avatar>
                          
                          <Box sx={{ flexGrow: 1 }}>
                            <Typography variant="h6" sx={{ mb: 1, fontWeight: 600 }}>
                              {capability.name}
                            </Typography>
                            
                            <Typography variant="body2" color="text.secondary" sx={{ mb: 2 }}>
                              {capability.description}
                            </Typography>
                            
                            <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                              <Chip 
                                label={capability.category}
                                size="small"
                                icon={getCategoryIcon(capability.category)}
                                sx={{
                                  background: 'rgba(255, 255, 255, 0.05)',
                                  color: 'text.secondary'
                                }}
                              />
                              <Chip 
                                label={capability.complexity}
                                size="small"
                                sx={{
                                  background: `rgba(${getComplexityColor(capability.complexity)}, 0.2)`,
                                  color: getComplexityColor(capability.complexity),
                                  border: `1px solid ${getComplexityColor(capability.complexity)}`
                                }}
                              />
                            </Box>
                          </Box>
                          
                          <Checkbox
                            checked={selectedCapabilities.includes(capability.id)}
                            icon={<Box sx={{ width: 20, height: 20, border: '2px solid rgba(255, 255, 255, 0.3)', borderRadius: 1 }} />}
                            checkedIcon={<CheckCircle sx={{ color: '#22C55E', fontSize: 24 }} />}
                            sx={{ ml: 'auto' }}
                          />
                        </Box>
                      </CardContent>
                    </Card>
                  </Slide>
                </Grid>
              ))}
            </Grid>

            {/* Continue Button */}
            <Box sx={{ textAlign: 'center' }}>
              <Button
                variant="contained"
                size="large"
                disabled={selectedCapabilities.length === 0}
                onClick={handleContinue}
                startIcon={<IntegrationInstructions />}
                sx={{
                  py: 2,
                  px: 4,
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
                Continue with {selectedCapabilities.length} Capabilities
              </Button>
            </Box>
          </Box>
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

export default CapabilitiesPage; 