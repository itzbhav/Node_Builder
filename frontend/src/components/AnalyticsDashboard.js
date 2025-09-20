import React, { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Grid,
  LinearProgress,
  Chip,
  IconButton,
  Tooltip,
  Paper,
  Divider,
  List,
  ListItem,
  ListItemText,
  ListItemIcon,
  Avatar,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions
} from '@mui/material';
import {
  TrendingUp,
  TrendingDown,
  Speed,
  CheckCircle,
  Error,
  Warning,
  Info,
  Refresh,
  Download,
  Visibility,
  Timeline,
  Assessment,
  Analytics,
  ShowChart,
  BarChart,
  PieChart,
  Timeline as TimelineIcon,
  TrendingUp as TrendingUpIcon,
  TrendingDown as TrendingDownIcon,
  Speed as SpeedIcon,
  CheckCircle as CheckCircleIcon,
  Error as ErrorIcon,
  Warning as WarningIcon,
  Info as InfoIcon,
  IntegrationInstructions,
  Bolt
} from '@mui/icons-material';
import { useIntegration } from '../context/IntegrationContext';

// Mock chart data - in production, use a real charting library like recharts or chart.js
const createMockChartData = (type, data) => {
  switch (type) {
    case 'line':
      return data.map((item, index) => ({
        name: `Day ${index + 1}`,
        value: item
      }));
    case 'bar':
      return data.map((item, index) => ({
        name: `Item ${index + 1}`,
        value: item
      }));
    case 'pie':
      return data.map((item, index) => ({
        name: `Category ${index + 1}`,
        value: item
      }));
    default:
      return [];
  }
};

const MetricCard = ({ title, value, change, icon, color, onClick }) => {
  const isPositive = change >= 0;
  
  return (
    <Card 
      sx={{ 
        height: '100%',
        cursor: onClick ? 'pointer' : 'default',
        transition: 'all 0.3s ease',
        '&:hover': onClick ? {
          transform: 'translateY(-4px)',
          boxShadow: '0 8px 25px rgba(0,0,0,0.3)'
        } : {}
      }}
      onClick={onClick}
    >
      <CardContent>
        <Box sx={{ display: 'flex', alignItems: 'center', mb: 2 }}>
          <Avatar sx={{ bgcolor: color, mr: 2 }}>
            {icon}
          </Avatar>
          <Box sx={{ flexGrow: 1 }}>
            <Typography variant="h6" color="text.secondary">
              {title}
            </Typography>
            <Typography variant="h4" sx={{ fontWeight: 'bold' }}>
              {value}
            </Typography>
          </Box>
        </Box>
        
        <Box sx={{ display: 'flex', alignItems: 'center' }}>
          {isPositive ? (
            <TrendingUpIcon sx={{ color: 'success.main', mr: 1 }} />
          ) : (
            <TrendingDownIcon sx={{ color: 'error.main', mr: 1 }} />
          )}
          <Typography 
            variant="body2" 
            color={isPositive ? 'success.main' : 'error.main'}
            sx={{ fontWeight: 'bold' }}
          >
            {isPositive ? '+' : ''}{change}%
          </Typography>
        </Box>
      </CardContent>
    </Card>
  );
};

const ChartCard = ({ title, data, type = 'line', height = 200 }) => {
  const [chartData] = useState(createMockChartData(type, data));
  
  return (
    <Card sx={{ height: '100%' }}>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          {title}
        </Typography>
        
        <Box sx={{ 
          height, 
          display: 'flex', 
          alignItems: 'center', 
          justifyContent: 'center',
          bgcolor: 'background.paper',
          borderRadius: 1,
          border: '1px solid rgba(255,255,255,0.1)'
        }}>
          {/* Mock chart visualization */}
          <Box sx={{ width: '100%', p: 2 }}>
            {type === 'line' && (
              <Box sx={{ position: 'relative', height: '100%' }}>
                <svg width="100%" height="100%">
                  <polyline
                    fill="none"
                    stroke="#ff6b35"
                    strokeWidth="2"
                    points={chartData.map((point, index) => 
                      `${(index / (chartData.length - 1)) * 100},${100 - (point.value / Math.max(...chartData.map(d => d.value))) * 100}`
                    ).join(' ')}
                  />
                </svg>
              </Box>
            )}
            
            {type === 'bar' && (
              <Box sx={{ display: 'flex', alignItems: 'end', height: '100%', gap: 1 }}>
                {chartData.map((point, index) => (
                  <Box
                    key={index}
                    sx={{
                      flex: 1,
                      bgcolor: '#ff6b35',
                      height: `${(point.value / Math.max(...chartData.map(d => d.value))) * 100}%`,
                      borderRadius: '4px 4px 0 0',
                      minHeight: '20px'
                    }}
                  />
                ))}
              </Box>
            )}
            
            {type === 'pie' && (
              <Box sx={{ display: 'flex', justifyContent: 'center', alignItems: 'center', height: '100%' }}>
                <Typography variant="body2" color="text.secondary">
                  Pie Chart Visualization
                </Typography>
              </Box>
            )}
          </Box>
        </Box>
      </CardContent>
    </Card>
  );
};

const RecentActivity = ({ activities }) => {
  const getActivityIcon = (type) => {
    switch (type) {
      case 'success': return <CheckCircleIcon color="success" />;
      case 'error': return <ErrorIcon color="error" />;
      case 'warning': return <WarningIcon color="warning" />;
      case 'info': return <InfoIcon color="info" />;
      default: return <InfoIcon color="info" />;
    }
  };

  return (
    <Card sx={{ height: '100%' }}>
      <CardContent>
        <Typography variant="h6" gutterBottom>
          Recent Activity
        </Typography>
        
        <List>
          {activities.map((activity, index) => (
            <ListItem key={index} sx={{ px: 0 }}>
              <ListItemIcon>
                {getActivityIcon(activity.type)}
              </ListItemIcon>
              <ListItemText
                primary={activity.message}
                secondary={activity.timestamp}
                primaryTypographyProps={{ variant: 'body2' }}
                secondaryTypographyProps={{ variant: 'caption' }}
              />
            </ListItem>
          ))}
        </List>
      </CardContent>
    </Card>
  );
};

const AnalyticsDashboard = () => {
  const { state, actions } = useIntegration();
  const [selectedMetric, setSelectedMetric] = useState(null);
  const [detailDialog, setDetailDialog] = useState(false);

  // Mock analytics data
  const analyticsData = {
    totalIntegrations: state.analytics.totalIntegrations || 24,
    totalAgents: state.analytics.totalAgents || 18,
    successRate: state.analytics.successRate || 94.5,
    averageGenerationTime: state.analytics.averageGenerationTime || 2.3,
    
    // Mock trends
    integrationsChange: 12.5,
    agentsChange: 8.2,
    successRateChange: 2.1,
    generationTimeChange: -15.3,
    
    // Mock chart data
    integrationsOverTime: [12, 15, 18, 22, 24, 28, 32, 35, 38, 42, 45, 48],
    agentsGenerated: [8, 10, 12, 15, 18, 20, 22, 25, 28, 30, 32, 35],
    successRates: [85, 87, 89, 91, 92, 93, 94, 94.5, 95, 95.2, 95.5, 96],
    
    // Mock activities
    recentActivities: [
      {
        type: 'success',
        message: 'Integration "Shopify Connector" generated successfully',
        timestamp: '2 minutes ago'
      },
      {
        type: 'info',
        message: 'New platform "Stripe" analyzed',
        timestamp: '5 minutes ago'
      },
      {
        type: 'success',
        message: 'Agent "CRM Sync" exported',
        timestamp: '8 minutes ago'
      },
      {
        type: 'warning',
        message: 'Rate limit approaching for OpenAI API',
        timestamp: '12 minutes ago'
      },
      {
        type: 'info',
        message: 'User "john.doe" created new integration',
        timestamp: '15 minutes ago'
      }
    ]
  };

  const metrics = [
    {
      title: 'Total Integrations',
      value: analyticsData.totalIntegrations,
      change: analyticsData.integrationsChange,
      icon: <IntegrationInstructions />,
      color: '#ff6b35'
    },
    {
      title: 'Generated Agents',
      value: analyticsData.totalAgents,
      change: analyticsData.agentsChange,
      icon: <Bolt />,
      color: '#4a90e2'
    },
    {
      title: 'Success Rate',
      value: `${analyticsData.successRate}%`,
      change: analyticsData.successRateChange,
      icon: <CheckCircle />,
      color: '#4caf50'
    },
    {
      title: 'Avg Generation Time',
      value: `${analyticsData.averageGenerationTime}s`,
      change: analyticsData.generationTimeChange,
      icon: <Speed />,
      color: '#ff9800'
    }
  ];

  const handleMetricClick = (metric) => {
    setSelectedMetric(metric);
    setDetailDialog(true);
  };

  const handleExportAnalytics = () => {
    // Export analytics data
    const dataStr = JSON.stringify(analyticsData, null, 2);
    const dataBlob = new Blob([dataStr], { type: 'application/json' });
    const url = URL.createObjectURL(dataBlob);
    const link = document.createElement('a');
    link.href = url;
    link.download = 'analytics-report.json';
    link.click();
    URL.revokeObjectURL(url);
  };

  return (
    <Box sx={{ p: 3 }}>
      {/* Header */}
      <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 3 }}>
        <Typography variant="h4" sx={{ fontWeight: 'bold' }}>
          Analytics Dashboard
        </Typography>
        
        <Box sx={{ display: 'flex', gap: 1 }}>
          <Tooltip title="Refresh Data">
            <IconButton onClick={() => actions.loadIntegrations()}>
              <Refresh />
            </IconButton>
          </Tooltip>
          
          <Tooltip title="Export Analytics">
            <IconButton onClick={handleExportAnalytics}>
              <Download />
            </IconButton>
          </Tooltip>
        </Box>
      </Box>

      {/* Metrics Grid */}
      <Grid container spacing={3} sx={{ mb: 3 }}>
        {metrics.map((metric, index) => (
          <Grid item xs={12} sm={6} md={3} key={index}>
            <MetricCard
              {...metric}
              onClick={() => handleMetricClick(metric)}
            />
          </Grid>
        ))}
      </Grid>

      {/* Charts and Activity */}
      <Grid container spacing={3}>
        {/* Charts */}
        <Grid item xs={12} md={8}>
          <Grid container spacing={3}>
            <Grid item xs={12} md={6}>
              <ChartCard
                title="Integrations Over Time"
                data={analyticsData.integrationsOverTime}
                type="line"
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <ChartCard
                title="Agents Generated"
                data={analyticsData.agentsGenerated}
                type="bar"
              />
            </Grid>
            <Grid item xs={12}>
              <ChartCard
                title="Success Rate Trend"
                data={analyticsData.successRates}
                type="line"
                height={150}
              />
            </Grid>
          </Grid>
        </Grid>

        {/* Recent Activity */}
        <Grid item xs={12} md={4}>
          <RecentActivity activities={analyticsData.recentActivities} />
        </Grid>
      </Grid>

      {/* Performance Indicators */}
      <Box sx={{ mt: 3 }}>
        <Typography variant="h6" gutterBottom>
          Performance Indicators
        </Typography>
        
        <Grid container spacing={2}>
          <Grid item xs={12} md={4}>
            <Paper sx={{ p: 2 }}>
              <Typography variant="body2" color="text.secondary" gutterBottom>
                API Response Time
              </Typography>
              <LinearProgress 
                variant="determinate" 
                value={85} 
                sx={{ height: 8, borderRadius: 4 }}
              />
              <Typography variant="caption" sx={{ mt: 1, display: 'block' }}>
                85% - Excellent
              </Typography>
            </Paper>
          </Grid>
          
          <Grid item xs={12} md={4}>
            <Paper sx={{ p: 2 }}>
              <Typography variant="body2" color="text.secondary" gutterBottom>
                System Uptime
              </Typography>
              <LinearProgress 
                variant="determinate" 
                value={99.9} 
                sx={{ height: 8, borderRadius: 4 }}
              />
              <Typography variant="caption" sx={{ mt: 1, display: 'block' }}>
                99.9% - Perfect
              </Typography>
            </Paper>
          </Grid>
          
          <Grid item xs={12} md={4}>
            <Paper sx={{ p: 2 }}>
              <Typography variant="body2" color="text.secondary" gutterBottom>
                User Satisfaction
              </Typography>
              <LinearProgress 
                variant="determinate" 
                value={96} 
                sx={{ height: 8, borderRadius: 4 }}
              />
              <Typography variant="caption" sx={{ mt: 1, display: 'block' }}>
                96% - Very High
              </Typography>
            </Paper>
          </Grid>
        </Grid>
      </Box>

      {/* Detail Dialog */}
      <Dialog 
        open={detailDialog} 
        onClose={() => setDetailDialog(false)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>
          {selectedMetric?.title} - Detailed Analysis
        </DialogTitle>
        <DialogContent>
          <Typography variant="body1" paragraph>
            Detailed analysis and insights for {selectedMetric?.title.toLowerCase()}.
          </Typography>
          
          <Box sx={{ mt: 2 }}>
            <Typography variant="h6" gutterBottom>
              Key Insights
            </Typography>
            <List>
              <ListItem>
                <ListItemIcon>
                  <TrendingUpIcon color="success" />
                </ListItemIcon>
                <ListItemText 
                  primary="Growth Trend" 
                  secondary="Consistent upward trajectory over the last 30 days"
                />
              </ListItem>
              <ListItem>
                <ListItemIcon>
                  <Assessment color="info" />
                </ListItemIcon>
                <ListItemText 
                  primary="Performance" 
                  secondary="Above industry average performance metrics"
                />
              </ListItem>
              <ListItem>
                <ListItemIcon>
                  <TimelineIcon color="warning" />
                </ListItemIcon>
                <ListItemText 
                  primary="Forecast" 
                  secondary="Expected 15% growth in the next quarter"
                />
              </ListItem>
            </List>
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setDetailDialog(false)}>
            Close
          </Button>
          <Button variant="contained" onClick={handleExportAnalytics}>
            Export Report
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default AnalyticsDashboard; 