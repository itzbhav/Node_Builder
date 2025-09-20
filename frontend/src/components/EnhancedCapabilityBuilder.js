import React, { useState } from 'react';
import {
  Container,
  Grid,
  Card,
  CardContent,
  Typography,
  Box,
  Button,
  TextField,
  Chip,
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  ListItemSecondaryAction,
  IconButton,
  Switch,
  Stepper,
  Step,
  StepLabel,
  StepContent,
  Alert,
  CircularProgress,
  useTheme,
  Paper
} from '@mui/material';
import {
  Build,
  Code,
  Security,
  CheckCircle,
  Add,
  Delete,
  Edit,
  PlayArrow,
  Settings,
  CloudDownload,
  Api,
  Storage,
  Message,
  Dashboard,
  Bolt,
  AutoAwesome
} from '@mui/icons-material';
import { useIntegration } from '../context/IntegrationContext';
import axios from 'axios';
import toast from 'react-hot-toast';

const EnhancedCapabilityBuilder = () => {
  const theme = useTheme();
  const { integration, updateIntegration } = useIntegration();
  const [activeStep, setActiveStep] = useState(0);
  const [analyzing, setAnalyzing] = useState(false);
  const [selectedCapabilities, setSelectedCapabilities] = useState([]);

  const steps = [
    {
      label: 'Platform Analysis',
      description: 'Analyze your platform and discover capabilities',
      icon: <Build />
    },
    {
      label: 'Capability Selection',
      description: 'Choose the capabilities you want to include',
      icon: <Code />
    },
    {
      label: 'Authentication',
      description: 'Configure authentication for your platform',
      icon: <Security />
    },
    {
      label: 'Review & Generate',
      description: 'Review configuration and generate your agent',
      icon: <CheckCircle />
    }
  ];

  const handleAnalyzePlatform = async () => {
    if (!integration.platform) {
      toast.error('Please enter a platform name');
      return;
    }

    setAnalyzing(true);
    try {
      const response = await axios.post('/api/platforms/analyze', {
        platform_name: integration.platform
      });

      if (response.data.success) {
        updateIntegration({
          ...integration,
          platform_info: response.data
        });
        setActiveStep(1);
        toast.success('Platform analyzed successfully!');
      }
    } catch (error) {
      toast.error('Failed to analyze platform');
      console.error('Analysis error:', error);
    } finally {
      setAnalyzing(false);
    }
  };

  const handleCapabilityToggle = (capability) => {
    setSelectedCapabilities(prev => {
      const exists = prev.find(c => c.name === capability.name);
      if (exists) {
        return prev.filter(c => c.name !== capability.name);
      } else {
        return [...prev, capability];
      }
    });
  };

  const handleNext = () => {
    if (activeStep === 1) {
      updateIntegration({
        ...integration,
        tools: selectedCapabilities
      });
    }
    setActiveStep(prev => prev + 1);
  };

  const handleBack = () => {
    setActiveStep(prev => prev - 1);
  };

  const capabilityCategories = [
    {
      name: 'Messaging',
      icon: <Message />,
      capabilities: [
        { name: 'send_message', description: 'Send messages to channels', method: 'POST' },
        { name: 'get_messages', description: 'Retrieve message history', method: 'GET' },
        { name: 'create_channel', description: 'Create new channels', method: 'POST' }
      ]
    },
    {
      name: 'Data Management',
      icon: <Storage />,
      capabilities: [
        { name: 'create_item', description: 'Create new items', method: 'POST' },
        { name: 'get_items', description: 'Retrieve items', method: 'GET' },
        { name: 'update_item', description: 'Update existing items', method: 'PUT' },
        { name: 'delete_item', description: 'Delete items', method: 'DELETE' }
      ]
    },
    {
      name: 'API Integration',
      icon: <Api />,
      capabilities: [
        { name: 'webhook_handler', description: 'Handle webhook events', method: 'POST' },
        { name: 'api_call', description: 'Make custom API calls', method: 'GET' },
        { name: 'batch_operations', description: 'Perform batch operations', method: 'POST' }
      ]
    }
  ];

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      {/* Header */}
      <Box sx={{ mb: 6, textAlign: 'center' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', mb: 3 }}>
          <Bolt sx={{ fontSize: 48, color: '#22c55e', mr: 2 }} />
          <Typography variant="h2" sx={{ fontWeight: 'bold', background: 'linear-gradient(45deg, #22c55e 30%, #4ade80 90%)', backgroundClip: 'text', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
            Platform Builder
          </Typography>
        </Box>
        <Typography variant="h5" color="text.secondary">
          Create intelligent agents for any platform
        </Typography>
      </Box>

      {/* Stepper */}
      <Card elevation={0} sx={{ 
        mb: 4, 
        background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)', 
        border: '1px solid rgba(255,255,255,0.1)',
        color: 'white' 
      }}>
        <CardContent>
          <Stepper activeStep={activeStep} alternativeLabel>
            {steps.map((step, index) => (
              <Step key={step.label}>
                <StepLabel
                  StepIconComponent={() => (
                    <Box sx={{ 
                      display: 'flex', 
                      alignItems: 'center', 
                      justifyContent: 'center',
                      width: 50,
                      height: 50,
                      borderRadius: '50%',
                      backgroundColor: index <= activeStep ? 'rgba(34, 197, 94, 0.2)' : 'rgba(255,255,255,0.1)',
                      border: index <= activeStep ? '2px solid #22c55e' : '2px solid rgba(255,255,255,0.2)',
                      color: index <= activeStep ? '#22c55e' : 'rgba(255,255,255,0.7)',
                      transition: 'all 0.3s ease'
                    }}>
                      {step.icon}
                    </Box>
                  )}
                >
                  <Typography variant="body2" sx={{ color: 'white', fontWeight: 500 }}>
                    {step.label}
                  </Typography>
                </StepLabel>
              </Step>
            ))}
          </Stepper>
        </CardContent>
      </Card>

      {/* Step Content */}
      <Grid container spacing={4}>
        <Grid item xs={12} md={8}>
          <Card elevation={0} sx={{ 
            height: '100%', 
            background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)',
            border: '1px solid rgba(255,255,255,0.1)',
            '&:hover': {
              border: '1px solid rgba(34, 197, 94, 0.3)'
            }
          }}>
            <CardContent>
              {activeStep === 0 && (
                <Box>
                  <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
                    <Build sx={{ color: '#22c55e', mr: 2 }} />
                    <Typography variant="h4" sx={{ fontWeight: 'bold', color: 'white' }}>
                      Platform Analysis
                    </Typography>
                  </Box>
                  
                  <TextField
                    fullWidth
                    label="Platform Name"
                    placeholder="e.g., Slack, Notion, Jira"
                    value={integration.platform || ''}
                    onChange={(e) => updateIntegration({ ...integration, platform: e.target.value })}
                    sx={{ mb: 3 }}
                  />

                  <TextField
                    fullWidth
                    label="Platform Description (Optional)"
                    placeholder="Describe your platform or use case"
                    multiline
                    rows={3}
                    value={integration.description || ''}
                    onChange={(e) => updateIntegration({ ...integration, description: e.target.value })}
                    sx={{ mb: 4 }}
                  />

                  <Button
                    variant="contained"
                    size="large"
                    startIcon={analyzing ? <CircularProgress size={20} /> : <PlayArrow />}
                    onClick={handleAnalyzePlatform}
                    disabled={analyzing || !integration.platform}
                    sx={{
                      background: 'linear-gradient(135deg, #22c55e 0%, #16a34a 100%)',
                      color: 'white',
                      textTransform: 'none',
                      fontWeight: 600,
                      px: 4,
                      py: 1.5,
                      fontSize: '1.1rem',
                      '&:hover': {
                        background: 'linear-gradient(135deg, #16a34a 0%, #15803d 100%)',
                        transform: 'translateY(-2px)',
                        boxShadow: '0 8px 25px rgba(34, 197, 94, 0.3)'
                      }
                    }}
                  >
                    {analyzing ? 'Analyzing...' : '🤖 Analyze Platform'}
                  </Button>

                  {integration.platform_info && (
                    <Alert severity="success" sx={{ mt: 3, backgroundColor: 'rgba(34, 197, 94, 0.1)', border: '1px solid rgba(34, 197, 94, 0.3)' }}>
                      Platform analyzed successfully! Found {integration.platform_info.capabilities?.length || 0} capabilities.
                    </Alert>
                  )}
                </Box>
              )}

              {activeStep === 1 && (
                <Box>
                  <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
                    <Code sx={{ color: '#22c55e', mr: 2 }} />
                    <Typography variant="h4" sx={{ fontWeight: 'bold', color: 'white' }}>
                      Capability Selection
                    </Typography>
                  </Box>
                  
                  {capabilityCategories.map((category, index) => (
                    <Card key={index} sx={{ 
                      mb: 3, 
                      border: '1px solid rgba(255,255,255,0.1)',
                      background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)',
                      '&:hover': {
                        border: '1px solid rgba(34, 197, 94, 0.3)'
                      }
                    }}>
                      <CardContent>
                        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
                          {category.icon}
                          <Typography variant="h6" sx={{ ml: 1, fontWeight: 600, color: 'white' }}>
                            {category.name}
                          </Typography>
                        </Box>
                        
                        <List>
                          {category.capabilities.map((capability, capIndex) => (
                            <ListItem key={capIndex} sx={{ px: 0 }}>
                              <ListItemIcon>
                                <Switch
                                  edge="start"
                                  checked={selectedCapabilities.some(c => c.name === capability.name)}
                                  onChange={() => handleCapabilityToggle(capability)}
                                  sx={{
                                    '& .MuiSwitch-switchBase.Mui-checked': {
                                      color: '#22c55e',
                                      '&:hover': {
                                        backgroundColor: 'rgba(34, 197, 94, 0.1)'
                                      }
                                    },
                                    '& .MuiSwitch-switchBase.Mui-checked + .MuiSwitch-track': {
                                      backgroundColor: '#22c55e'
                                    }
                                  }}
                                />
                              </ListItemIcon>
                              <ListItemText
                                primary={
                                  <Typography sx={{ color: 'white', fontWeight: 500 }}>
                                    {capability.name.replace('_', ' ').replace(/\b\w/g, l => l.toUpperCase())}
                                  </Typography>
                                }
                                secondary={
                                  <Typography sx={{ color: 'text.secondary' }}>
                                    {capability.description}
                                  </Typography>
                                }
                              />
                              <ListItemSecondaryAction>
                                <Chip 
                                  label={capability.method} 
                                  size="small" 
                                  sx={{ 
                                    backgroundColor: 'rgba(34, 197, 94, 0.2)',
                                    color: '#22c55e',
                                    border: '1px solid rgba(34, 197, 94, 0.3)',
                                    fontWeight: 600
                                  }}
                                />
                              </ListItemSecondaryAction>
                            </ListItem>
                          ))}
                        </List>
                      </CardContent>
                    </Card>
                  ))}
                </Box>
              )}

              {activeStep === 2 && (
                <Box>
                  <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
                    <Security sx={{ color: '#22c55e', mr: 2 }} />
                    <Typography variant="h4" sx={{ fontWeight: 'bold', color: 'white' }}>
                      Authentication Setup
                    </Typography>
                  </Box>
                  
                  <Grid container spacing={3}>
                    <Grid item xs={12} md={6}>
                      <Card sx={{ 
                        p: 3, 
                        textAlign: 'center', 
                        cursor: 'pointer',
                        background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)',
                        border: '1px solid rgba(255,255,255,0.1)',
                        '&:hover': {
                          border: '1px solid rgba(34, 197, 94, 0.3)',
                          transform: 'translateY(-2px)'
                        },
                        transition: 'all 0.3s ease'
                      }}>
                        <Security sx={{ fontSize: 60, color: '#22c55e', mb: 2 }} />
                        <Typography variant="h6" sx={{ fontWeight: 'bold', mb: 1, color: 'white' }}>
                          Bearer Token
                        </Typography>
                        <Typography variant="body2" color="text.secondary">
                          Use API key or bearer token authentication
                        </Typography>
                      </Card>
                    </Grid>
                    
                    <Grid item xs={12} md={6}>
                      <Card sx={{ 
                        p: 3, 
                        textAlign: 'center', 
                        cursor: 'pointer',
                        background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)',
                        border: '1px solid rgba(255,255,255,0.1)',
                        '&:hover': {
                          border: '1px solid rgba(34, 197, 94, 0.3)',
                          transform: 'translateY(-2px)'
                        },
                        transition: 'all 0.3s ease'
                      }}>
                        <Settings sx={{ fontSize: 60, color: '#22c55e', mb: 2 }} />
                        <Typography variant="h6" sx={{ fontWeight: 'bold', mb: 1, color: 'white' }}>
                          OAuth 2.0
                        </Typography>
                        <Typography variant="body2" color="text.secondary">
                          Use OAuth 2.0 for secure authentication
                        </Typography>
                      </Card>
                    </Grid>
                  </Grid>
                </Box>
              )}

              {activeStep === 3 && (
                <Box>
                  <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
                    <CheckCircle sx={{ color: '#22c55e', mr: 2 }} />
                    <Typography variant="h4" sx={{ fontWeight: 'bold', color: 'white' }}>
                      Review & Generate
                    </Typography>
                  </Box>
                  
                  <Alert severity="info" sx={{ 
                    mb: 3, 
                    backgroundColor: 'rgba(34, 197, 94, 0.1)',
                    border: '1px solid rgba(34, 197, 94, 0.3)',
                    color: '#22c55e'
                  }}>
                    Ready to generate your agent! Review the configuration below.
                  </Alert>
                  
                  <Grid container spacing={3}>
                    <Grid item xs={12} md={6}>
                      <Typography variant="h6" sx={{ fontWeight: 'bold', mb: 2, color: 'white' }}>
                        Platform: {integration.platform}
                      </Typography>
                      <Typography variant="body2" color="text.secondary">
                        {integration.description || 'No description provided'}
                      </Typography>
                    </Grid>
                    
                    <Grid item xs={12} md={6}>
                      <Typography variant="h6" sx={{ fontWeight: 'bold', mb: 2, color: 'white' }}>
                        Selected Capabilities: {selectedCapabilities.length}
                      </Typography>
                      <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
                        {selectedCapabilities.map((cap, index) => (
                          <Chip 
                            key={index}
                            label={cap.name} 
                            size="small" 
                            sx={{ 
                              backgroundColor: 'rgba(34, 197, 94, 0.2)',
                              color: '#22c55e',
                              border: '1px solid rgba(34, 197, 94, 0.3)',
                              fontWeight: 600
                            }}
                          />
                        ))}
                      </Box>
                    </Grid>
                  </Grid>
                </Box>
              )}
            </CardContent>
          </Card>
        </Grid>

        {/* Sidebar */}
        <Grid item xs={12} md={4}>
          <Card elevation={0} sx={{ 
            background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)', 
            border: '1px solid rgba(255,255,255,0.1)',
            color: 'white',
            '&:hover': {
              border: '1px solid rgba(34, 197, 94, 0.3)'
            }
          }}>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
                <AutoAwesome sx={{ color: '#22c55e', mr: 2 }} />
                <Typography variant="h6" sx={{ fontWeight: 'bold', color: 'white' }}>
                  Progress
                </Typography>
              </Box>
              
              <Box sx={{ mb: 4 }}>
                <Typography variant="body2" sx={{ mb: 2, color: 'text.secondary' }}>
                  Step {activeStep + 1} of {steps.length}
                </Typography>
                <Box sx={{ width: '100%', bgcolor: 'rgba(255,255,255,0.1)', borderRadius: 2, height: 8 }}>
                  <Box 
                    sx={{ 
                      width: `${((activeStep + 1) / steps.length) * 100}%`,
                      bgcolor: '#22c55e',
                      height: '100%',
                      borderRadius: 2,
                      transition: 'width 0.3s ease'
                    }} 
                  />
                </Box>
              </Box>

              <Box sx={{ display: 'flex', gap: 2 }}>
                <Button
                  variant="outlined"
                  onClick={handleBack}
                  disabled={activeStep === 0}
                  sx={{ 
                    color: '#22c55e', 
                    borderColor: '#22c55e',
                    '&:hover': { 
                      borderColor: '#4ade80', 
                      backgroundColor: 'rgba(34, 197, 94, 0.1)' 
                    },
                    '&:disabled': {
                      color: 'rgba(255,255,255,0.3)',
                      borderColor: 'rgba(255,255,255,0.3)'
                    }
                  }}
                >
                  Back
                </Button>
                
                <Button
                  variant="contained"
                  onClick={handleNext}
                  disabled={activeStep === steps.length - 1}
                  sx={{
                    background: 'linear-gradient(135deg, #22c55e 0%, #16a34a 100%)',
                    color: 'white',
                    '&:hover': { 
                      background: 'linear-gradient(135deg, #16a34a 0%, #15803d 100%)',
                      transform: 'translateY(-2px)'
                    },
                    '&:disabled': {
                      background: 'rgba(255,255,255,0.1)',
                      color: 'rgba(255,255,255,0.3)'
                    }
                  }}
                >
                  {activeStep === steps.length - 1 ? 'Generate' : 'Next'}
                </Button>
              </Box>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Container>
  );
};

export default EnhancedCapabilityBuilder; 