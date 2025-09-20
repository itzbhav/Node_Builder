import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container,
  Grid,
  Card,
  CardContent,
  Typography,
  Box,
  Button,
  Chip,
  LinearProgress,
  Avatar,
  List,
  ListItem,
  ListItemText,
  ListItemAvatar,
  Divider,
  useTheme,
  Alert,
  Snackbar
} from '@mui/material';
import {
  Build,
  CloudDownload,
  Code,
  TrendingUp,
  PlayArrow,
  Settings,
  Chat,
  Description,
  BugReport,
  Bolt,
  AutoAwesome,
  IntegrationInstructions
} from '@mui/icons-material';
import { apiService } from '../services/api';

const EnhancedDashboard = () => {
  const theme = useTheme();
  const navigate = useNavigate();
  

  const [loading, setLoading] = useState(false); // Used in download action
  const [stats, setStats] = useState({
    agentsGenerated: 0,
    downloads: 0,
    apiCalls: 0,
    successRate: 0
  });
  const [snackbar, setSnackbar] = useState({
    open: false,
    message: '',
    severity: 'success'
  });

  const statsData = [
    {
      title: 'Agents Generated',
      value: stats.agentsGenerated.toString(),
      icon: <Build sx={{ fontSize: 40, color: theme.palette.primary.main }} />,
      color: theme.palette.primary.main,
      progress: 75
    },
    {
      title: 'Downloads',
      value: stats.downloads.toString(),
      icon: <CloudDownload sx={{ fontSize: 40, color: theme.palette.primary.main }} />,
      color: theme.palette.primary.main,
      progress: 90
    },
    {
      title: 'API Calls',
      value: stats.apiCalls.toString(),
      icon: <Code sx={{ fontSize: 40, color: theme.palette.primary.main }} />,
      color: theme.palette.primary.main,
      progress: 60
    },
    {
      title: 'Success Rate',
      value: `${stats.successRate}%`,
      icon: <TrendingUp sx={{ fontSize: 40, color: theme.palette.primary.main }} />,
      color: theme.palette.primary.main,
      progress: stats.successRate
    }
  ];

  const recentAgents = [
    {
      name: 'Slack Integration',
      platform: 'Slack',
      status: 'Active',
      date: '2 hours ago',
      icon: <Chat />
    },
    {
      name: 'Notion Workspace',
      platform: 'Notion',
      status: 'Active',
      date: '1 day ago',
      icon: <Description />
    },
    {
      name: 'Jira Project Manager',
      platform: 'Jira',
      status: 'Active',
      date: '3 days ago',
      icon: <BugReport />
    }
  ];

  const quickActions = [
    {
      title: 'Create New Agent',
      description: 'Build a new integration',
      icon: <Build />,
      color: theme.palette.primary.main,
      action: () => navigate('/builder')
    },
    {
      title: 'Test API',
      description: 'Test your integrations',
      icon: <Code />,
      color: theme.palette.primary.main,
      action: () => navigate('/tester')
    },
    {
      title: 'Test Navigation',
      description: 'Debug navigation',
      icon: <AutoAwesome />,
      color: theme.palette.primary.main,
      action: () => navigate('/test-nav')
    },
    {
      title: 'Debug Page',
      description: 'Simple debug page',
      icon: <Code />,
      color: theme.palette.primary.main,
      action: () => navigate('/debug')
    },
    {
      title: 'Minimal Test',
      description: 'Test basic functionality',
      icon: <AutoAwesome />,
      color: theme.palette.primary.main,
      action: () => navigate('/minimal')
    },
    {
      title: 'Download Agents',
      description: 'Export your agents',
      icon: <CloudDownload />,
      color: theme.palette.primary.main,
      action: async () => {
        try {
          setLoading(true);
          const integrations = await apiService.listIntegrations();
          if (integrations.integrations && integrations.integrations.length > 0) {
            setSnackbar({
              open: true,
              message: 'Download functionality will be implemented soon!',
              severity: 'info'
            });
          } else {
            setSnackbar({
              open: true,
              message: 'No integrations found to download',
              severity: 'warning'
            });
          }
        } catch (error) {
          setSnackbar({
            open: true,
            message: 'Failed to fetch integrations',
            severity: 'error'
          });
        } finally {
          setLoading(false);
        }
      }
    },
    {
      title: 'Settings',
      description: 'Configure platform',
      icon: <Settings />,
      color: theme.palette.primary.main,
      action: () => {
        setSnackbar({
          open: true,
          message: 'Settings page coming soon!',
          severity: 'info'
        });
      }
    }
  ];

  // Load dashboard data
  useEffect(() => {
    const loadDashboardData = async () => {
      try {
        setLoading(true);
        
        // Try to load real data, fallback to mock data if backend is not available
        try {
          const integrations = await apiService.listIntegrations();
          const healthCheck = await apiService.healthCheck();
          
          setStats({
            agentsGenerated: integrations.integrations?.length || 0,
            downloads: integrations.integrations?.length * 3 || 0,
            apiCalls: healthCheck.api_calls || 0,
            successRate: healthCheck.success_rate || 98
          });
        } catch (apiError) {
          console.log('Backend not available, using mock data');
          setStats({
            agentsGenerated: 5,
            downloads: 15,
            apiCalls: 1200,
            successRate: 98
          });
        }
      } catch (error) {
        console.error('Failed to load dashboard data:', error);
        setSnackbar({
          open: true,
          message: 'Failed to load dashboard data',
          severity: 'error'
        });
      } finally {
        setLoading(false);
      }
    };

    loadDashboardData();
  }, []);

  const handleSnackbarClose = () => {
    setSnackbar({ ...snackbar, open: false });
  };

  return (
    <Container maxWidth="xl" sx={{ py: 4 }}>
      {/* Header */}
      <Box sx={{ mb: 6, textAlign: 'center' }}>
        <Box sx={{ display: 'flex', alignItems: 'center', justifyContent: 'center', mb: 3 }}>
          <Bolt sx={{ fontSize: 48, color: theme.palette.primary.main, mr: 2 }} />
          <Typography variant="h2" sx={{ fontWeight: 'bold', background: `linear-gradient(45deg, ${theme.palette.primary.main} 30%, ${theme.palette.primary.light} 90%)`, backgroundClip: 'text', WebkitBackgroundClip: 'text', WebkitTextFillColor: 'transparent' }}>
            Universal Platform Builder
          </Typography>
        </Box>
        <Typography variant="h5" color="text.secondary" sx={{ mb: 4 }}>
          Create intelligent agents for any platform with the precision of code or the speed of drag-n-drop
        </Typography>
        
        <Box sx={{ display: 'flex', gap: 2, justifyContent: 'center', flexWrap: 'wrap' }}>
          <Button
            variant="contained"
            size="large"
            startIcon={<PlayArrow />}
            onClick={() => navigate('/platform-input')}
            sx={{
              background: `linear-gradient(135deg, ${theme.palette.primary.main} 0%, ${theme.palette.primary.dark} 100%)`,
              color: 'white',
              textTransform: 'none',
              fontWeight: 600,
              px: 4,
              py: 1.5,
              fontSize: '1.1rem',
              '&:hover': {
                background: `linear-gradient(135deg, ${theme.palette.primary.dark} 0%, ${theme.palette.primary.dark} 100%)`,
                transform: 'translateY(-2px)',
                boxShadow: `0 8px 25px ${theme.palette.primary.main}40`
              }
            }}
          >
            Start Building
          </Button>
          <Button
            variant="outlined"
            size="large"
            startIcon={<IntegrationInstructions />}
            sx={{
              borderColor: theme.palette.primary.main,
              color: theme.palette.primary.main,
              textTransform: 'none',
              fontWeight: 600,
              px: 4,
              py: 1.5,
              fontSize: '1.1rem',
              '&:hover': {
                backgroundColor: 'rgba(34, 197, 94, 0.1)',
                borderColor: '#4ade80',
                transform: 'translateY(-1px)'
              }
            }}
          >
            View Documentation
          </Button>
        </Box>
      </Box>

      {/* Stats Cards */}
      <Grid container spacing={3} sx={{ mb: 6 }}>
        {statsData.map((stat, index) => (
          <Grid item xs={12} sm={6} md={3} key={index}>
            <Card 
              elevation={0}
              sx={{ 
                background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)',
                border: '1px solid rgba(255,255,255,0.1)',
                position: 'relative',
                overflow: 'hidden',
                '&:hover': {
                  transform: 'translateY(-4px)',
                  boxShadow: '0 12px 40px rgba(0,0,0,0.4)',
                  border: '1px solid rgba(34, 197, 94, 0.3)'
                },
                transition: 'all 0.3s ease'
              }}
            >
              <CardContent sx={{ position: 'relative', zIndex: 2 }}>
                <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
                  {stat.icon}
                  <Chip 
                    label="Active" 
                    size="small" 
                    sx={{ 
                      backgroundColor: 'rgba(34, 197, 94, 0.2)',
                      color: '#22c55e',
                      border: '1px solid rgba(34, 197, 94, 0.3)',
                      fontWeight: 600
                    }} 
                  />
                </Box>
                <Typography variant="h3" sx={{ fontWeight: 'bold', mb: 1, color: 'white' }}>
                  {stat.value}
                </Typography>
                <Typography variant="body2" sx={{ opacity: 0.8, color: 'text.secondary' }}>
                  {stat.title}
                </Typography>
                <LinearProgress 
                  variant="determinate" 
                  value={stat.progress} 
                  sx={{ 
                    mt: 2,
                    backgroundColor: 'rgba(255,255,255,0.1)',
                    height: 6,
                    borderRadius: 3,
                    '& .MuiLinearProgress-bar': {
                      backgroundColor: '#22c55e',
                      borderRadius: 3
                    }
                  }} 
                />
              </CardContent>
            </Card>
          </Grid>
        ))}
      </Grid>

      {/* Main Content */}
      <Grid container spacing={4}>
        {/* Quick Actions */}
        <Grid item xs={12} md={4}>
          <Card elevation={0} sx={{ 
            height: '100%', 
            background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)',
            border: '1px solid rgba(255,255,255,0.1)',
            '&:hover': {
              border: '1px solid rgba(34, 197, 94, 0.3)'
            }
          }}>
            <CardContent>
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
                <AutoAwesome sx={{ color: '#22c55e', mr: 2 }} />
                <Typography variant="h5" sx={{ fontWeight: 'bold', color: 'white' }}>
                  Quick Actions
                </Typography>
              </Box>
              <Grid container spacing={2}>
                {quickActions.map((action, index) => (
                  <Grid item xs={6} key={index}>
                    <Button
                      fullWidth
                      variant="outlined"
                      startIcon={action.icon}
                      onClick={action.action}
                      sx={{
                        borderColor: 'rgba(34, 197, 94, 0.3)',
                        color: '#22c55e',
                        textTransform: 'none',
                        fontWeight: 600,
                        py: 2,
                        '&:hover': {
                          backgroundColor: 'rgba(34, 197, 94, 0.1)',
                          borderColor: '#22c55e',
                          transform: 'translateY(-2px)'
                        }
                      }}
                    >
                      <Box sx={{ textAlign: 'left' }}>
                        <Typography variant="body2" sx={{ fontWeight: 'bold' }}>
                          {action.title}
                        </Typography>
                        <Typography variant="caption" sx={{ opacity: 0.8 }}>
                          {action.description}
                        </Typography>
                      </Box>
                    </Button>
                  </Grid>
                ))}
              </Grid>
            </CardContent>
          </Card>
        </Grid>

        {/* Recent Agents */}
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
              <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
                <Typography variant="h5" sx={{ fontWeight: 'bold', color: 'white' }}>
                  Recent Agents
                </Typography>
                <Button
                  variant="outlined"
                  sx={{ 
                    color: '#22c55e', 
                    borderColor: '#22c55e',
                    '&:hover': { 
                      borderColor: '#4ade80', 
                      backgroundColor: 'rgba(34, 197, 94, 0.1)' 
                    }
                  }}
                >
                  View All
                </Button>
              </Box>
              
              <List sx={{ color: 'white' }}>
                {recentAgents.map((agent, index) => (
                  <React.Fragment key={index}>
                    <ListItem sx={{ px: 0 }}>
                      <ListItemAvatar>
                        <Avatar sx={{ 
                          bgcolor: `${theme.palette.primary.main}20`,
                          border: `1px solid ${theme.palette.primary.main}40`
                        }}>
                          {agent.icon}
                        </Avatar>
                      </ListItemAvatar>
                      <ListItemText
                        primary={
                          <Typography variant="body1" sx={{ fontWeight: 500, color: 'white' }}>
                            {agent.name}
                          </Typography>
                        }
                        secondary={
                          <Typography variant="body2" sx={{ color: 'rgba(255,255,255,0.7)' }}>
                            {agent.platform} • {agent.date}
                          </Typography>
                        }
                      />
                      <Chip 
                        label={agent.status} 
                        size="small"
                        sx={{ 
                          backgroundColor: `${theme.palette.primary.main}20`,
                          color: theme.palette.primary.main,
                          border: `1px solid ${theme.palette.primary.main}40`,
                          fontWeight: 600
                        }}
                      />
                    </ListItem>
                    {index < recentAgents.length - 1 && (
                      <Divider sx={{ backgroundColor: 'rgba(255,255,255,0.1)' }} />
                    )}
                  </React.Fragment>
                ))}
              </List>
            </CardContent>
          </Card>
        </Grid>
      </Grid>

      {/* Call to Action */}
      <Box sx={{ mt: 6, textAlign: 'center' }}>
        <Card elevation={0} sx={{ 
          background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)', 
          border: `1px solid ${theme.palette.primary.main}40`,
          position: 'relative',
          overflow: 'hidden'
        }}>
          <Box sx={{
            position: 'absolute',
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            background: `radial-gradient(circle at 30% 50%, ${theme.palette.primary.main}20 0%, transparent 50%)`,
            pointerEvents: 'none'
          }} />
          <CardContent sx={{ py: 6, position: 'relative', zIndex: 2 }}>
            <Typography variant="h3" sx={{ fontWeight: 'bold', mb: 3, color: 'white' }}>
              Ready to Build Your First Agent?
            </Typography>
            <Typography variant="h6" sx={{ mb: 4, opacity: 0.9, color: 'text.secondary' }}>
              Create intelligent integrations for any platform in minutes
            </Typography>
            <Button
              variant="contained"
              size="large"
              startIcon={<PlayArrow />}
              sx={{
                background: `linear-gradient(135deg, ${theme.palette.primary.main} 0%, ${theme.palette.primary.dark} 100%)`,
                color: 'white',
                textTransform: 'none',
                fontWeight: 600,
                px: 6,
                py: 2,
                fontSize: '1.2rem',
                '&:hover': {
                  background: `linear-gradient(135deg, ${theme.palette.primary.dark} 0%, ${theme.palette.primary.dark} 100%)`,
                  transform: 'translateY(-3px)',
                  boxShadow: `0 12px 35px ${theme.palette.primary.main}60`
                }
              }}
            >
              Start Building
            </Button>
          </CardContent>
        </Card>
      </Box>

      {/* Snackbar for notifications */}
      <Snackbar
        open={snackbar.open}
        autoHideDuration={6000}
        onClose={handleSnackbarClose}
        anchorOrigin={{ vertical: 'bottom', horizontal: 'right' }}
      >
        <Alert 
          onClose={handleSnackbarClose} 
          severity={snackbar.severity}
          sx={{ width: '100%' }}
        >
          {snackbar.message}
        </Alert>
      </Snackbar>
    </Container>
  );
};

export default EnhancedDashboard; 