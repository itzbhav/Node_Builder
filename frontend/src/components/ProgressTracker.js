import React, { useState, useEffect } from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  LinearProgress,
  Chip,
  IconButton,
  Collapse,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Avatar,
  Button,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  Tooltip,
  Paper,
  Divider,
  Grid
} from '@mui/material';
import {
  CheckCircle,
  Error,
  Warning,
  Info,
  PlayArrow,
  Pause,
  Stop,
  Refresh,
  ExpandMore,
  ExpandLess,
  Download,
  Visibility,
  Timeline,
  Speed,
  Assessment,
  Bolt,
  IntegrationInstructions,
  Code,
  Build,
  Settings,
  CloudDownload,
  AutoAwesome
} from '@mui/icons-material';
import { useIntegration } from '../context/IntegrationContext';

const ProgressStep = ({ step, isActive, isCompleted, isError, onClick }) => {
  const getStepIcon = () => {
    if (isError) return <Error color="error" />;
    if (isCompleted) return <CheckCircle color="success" />;
    if (isActive) return <PlayArrow color="primary" />;
    return <Info color="disabled" />;
  };

  const getStepColor = () => {
    if (isError) return 'error';
    if (isCompleted) return 'success';
    if (isActive) return 'primary';
    return 'default';
  };

  return (
    <ListItem 
      sx={{ 
        cursor: onClick ? 'pointer' : 'default',
        borderRadius: 1,
        mb: 1,
        bgcolor: isActive ? 'rgba(255, 107, 53, 0.1)' : 'transparent',
        border: isActive ? '1px solid rgba(255, 107, 53, 0.3)' : 'none'
      }}
      onClick={onClick}
    >
      <ListItemIcon>
        <Avatar 
          sx={{ 
            width: 32, 
            height: 32,
            bgcolor: isActive ? 'primary.main' : isCompleted ? 'success.main' : 'grey.500'
          }}
        >
          {getStepIcon()}
        </Avatar>
      </ListItemIcon>
      <ListItemText
        primary={step.title}
        secondary={step.description}
        primaryTypographyProps={{ 
          fontWeight: isActive ? 'bold' : 'normal',
          color: isActive ? 'primary.main' : 'text.primary'
        }}
        secondaryTypographyProps={{ 
          color: isActive ? 'primary.main' : 'text.secondary',
          fontSize: '0.875rem'
        }}
      />
      {step.duration && (
        <Chip 
          label={`${step.duration}s`} 
          size="small" 
          color={getStepColor()}
          variant={isActive ? 'filled' : 'outlined'}
        />
      )}
    </ListItem>
  );
};

const ProgressTracker = ({ 
  title = "Operation Progress",
  steps = [],
  currentStep = 0,
  progress = 0,
  status = 'running',
  onCancel,
  onRetry,
  onViewDetails,
  showDetails = false
}) => {
  const { state } = useIntegration();
  const [expanded, setExpanded] = useState(showDetails);
  const [detailDialog, setDetailDialog] = useState(false);
  const [elapsedTime, setElapsedTime] = useState(0);

  // Timer for elapsed time
  useEffect(() => {
    let interval;
    if (status === 'running') {
      interval = setInterval(() => {
        setElapsedTime(prev => prev + 1);
      }, 1000);
    }
    return () => clearInterval(interval);
  }, [status]);

  const formatTime = (seconds) => {
    const mins = Math.floor(seconds / 60);
    const secs = seconds % 60;
    return `${mins}:${secs.toString().padStart(2, '0')}`;
  };

  const getStatusColor = () => {
    switch (status) {
      case 'completed': return 'success';
      case 'error': return 'error';
      case 'paused': return 'warning';
      case 'running': return 'primary';
      default: return 'default';
    }
  };

  const getStatusIcon = () => {
    switch (status) {
      case 'completed': return <CheckCircle />;
      case 'error': return <Error />;
      case 'paused': return <Pause />;
      case 'running': return <PlayArrow />;
      default: return <Info />;
    }
  };

  const getStatusText = () => {
    switch (status) {
      case 'completed': return 'Completed';
      case 'error': return 'Failed';
      case 'paused': return 'Paused';
      case 'running': return 'In Progress';
      default: return 'Unknown';
    }
  };

  const handleStepClick = (stepIndex) => {
    if (steps[stepIndex]?.details) {
      setDetailDialog(true);
    }
  };

  const completedSteps = steps.filter((_, index) => index < currentStep).length;
  const totalSteps = steps.length;
  const stepProgress = totalSteps > 0 ? (completedSteps / totalSteps) * 100 : 0;

  return (
    <Card sx={{ 
      background: 'linear-gradient(135deg, #2d2d2d 0%, #3d3d3d 100%)',
      border: '1px solid rgba(255,255,255,0.1)',
      boxShadow: '0 8px 32px rgba(0,0,0,0.3)'
    }}>
      <CardContent>
        {/* Header */}
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
            <Avatar sx={{ bgcolor: `${getStatusColor()}.main` }}>
              {getStatusIcon()}
            </Avatar>
            <Box>
              <Typography variant="h6" sx={{ fontWeight: 'bold' }}>
                {title}
              </Typography>
              <Typography variant="body2" color="text.secondary">
                {getStatusText()} • {formatTime(elapsedTime)} elapsed
              </Typography>
            </Box>
          </Box>
          
          <Box sx={{ display: 'flex', gap: 1 }}>
            {status === 'running' && (
              <Tooltip title="Pause">
                <IconButton size="small">
                  <Pause />
                </IconButton>
              </Tooltip>
            )}
            
            {status === 'paused' && (
              <Tooltip title="Resume">
                <IconButton size="small">
                  <PlayArrow />
                </IconButton>
              </Tooltip>
            )}
            
            {status === 'error' && (
              <Tooltip title="Retry">
                <IconButton size="small" onClick={onRetry}>
                  <Refresh />
                </IconButton>
              </Tooltip>
            )}
            
            <Tooltip title={expanded ? "Hide Details" : "Show Details"}>
              <IconButton 
                size="small" 
                onClick={() => setExpanded(!expanded)}
              >
                {expanded ? <ExpandLess /> : <ExpandMore />}
              </IconButton>
            </Tooltip>
          </Box>
        </Box>

        {/* Progress Bar */}
        <Box sx={{ mb: 2 }}>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
            <Typography variant="body2" color="text.secondary">
              Overall Progress
            </Typography>
            <Typography variant="body2" color="text.secondary">
              {Math.round(progress)}%
            </Typography>
          </Box>
          <LinearProgress 
            variant="determinate" 
            value={progress} 
            sx={{ 
              height: 8, 
              borderRadius: 4,
              bgcolor: 'rgba(255,255,255,0.1)',
              '& .MuiLinearProgress-bar': {
                borderRadius: 4,
                background: 'linear-gradient(90deg, #ff6b35 0%, #e64a19 100%)'
              }
            }}
          />
        </Box>

        {/* Step Progress */}
        <Box sx={{ mb: 2 }}>
          <Box sx={{ display: 'flex', justifyContent: 'space-between', mb: 1 }}>
            <Typography variant="body2" color="text.secondary">
              Steps Completed
            </Typography>
            <Typography variant="body2" color="text.secondary">
              {completedSteps} / {totalSteps}
            </Typography>
          </Box>
          <LinearProgress 
            variant="determinate" 
            value={stepProgress} 
            sx={{ 
              height: 6, 
              borderRadius: 3,
              bgcolor: 'rgba(255,255,255,0.1)',
              '& .MuiLinearProgress-bar': {
                borderRadius: 3,
                background: 'linear-gradient(90deg, #4a90e2 0%, #1976d2 100%)'
              }
            }}
          />
        </Box>

        {/* Current Step Info */}
        {steps[currentStep] && (
          <Paper sx={{ p: 2, mb: 2, bgcolor: 'rgba(255, 107, 53, 0.1)' }}>
            <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
              <Avatar sx={{ bgcolor: 'primary.main' }}>
                {getStatusIcon()}
              </Avatar>
              <Box sx={{ flexGrow: 1 }}>
                <Typography variant="subtitle1" sx={{ fontWeight: 'bold' }}>
                  Current: {steps[currentStep].title}
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  {steps[currentStep].description}
                </Typography>
              </Box>
              {steps[currentStep].estimatedTime && (
                <Chip 
                  label={`~${steps[currentStep].estimatedTime}s`} 
                  size="small" 
                  color="primary"
                />
              )}
            </Box>
          </Paper>
        )}

        {/* Detailed Steps */}
        <Collapse in={expanded}>
          <Box sx={{ mt: 2 }}>
            <Typography variant="subtitle2" gutterBottom>
              Step Details
            </Typography>
            <List sx={{ bgcolor: 'rgba(255,255,255,0.05)', borderRadius: 1 }}>
              {steps.map((step, index) => (
                <ProgressStep
                  key={index}
                  step={step}
                  isActive={index === currentStep}
                  isCompleted={index < currentStep}
                  isError={status === 'error' && index === currentStep}
                  onClick={() => handleStepClick(index)}
                />
              ))}
            </List>
          </Box>
        </Collapse>

        {/* Action Buttons */}
        <Box sx={{ display: 'flex', gap: 1, mt: 2 }}>
          {status === 'running' && (
            <Button
              variant="outlined"
              color="error"
              size="small"
              startIcon={<Stop />}
              onClick={onCancel}
            >
              Cancel
            </Button>
          )}
          
          {status === 'completed' && (
            <Button
              variant="contained"
              size="small"
              startIcon={<Download />}
              onClick={() => {/* Handle download */}}
            >
              Download Results
            </Button>
          )}
          
          {onViewDetails && (
            <Button
              variant="outlined"
              size="small"
              startIcon={<Visibility />}
              onClick={onViewDetails}
            >
              View Details
            </Button>
          )}
        </Box>
      </CardContent>

      {/* Detail Dialog */}
      <Dialog 
        open={detailDialog} 
        onClose={() => setDetailDialog(false)}
        maxWidth="md"
        fullWidth
      >
        <DialogTitle>
          Step Details
        </DialogTitle>
        <DialogContent>
          <Typography variant="body1">
            Detailed information about the selected step.
          </Typography>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setDetailDialog(false)}>
            Close
          </Button>
        </DialogActions>
      </Dialog>
    </Card>
  );
};

// Enhanced Progress Tracker with real-time updates
export const EnhancedProgressTracker = ({ operationId, ...props }) => {
  const { state } = useIntegration();
  const [localProgress, setLocalProgress] = useState(0);
  const [localStatus, setLocalStatus] = useState('running');

  // Listen for real-time updates
  useEffect(() => {
    const unsubscribe = state.realtimeUpdates.forEach(update => {
      if (update.operationId === operationId) {
        setLocalProgress(update.progress || 0);
        setLocalStatus(update.status || 'running');
      }
    });

    return unsubscribe;
  }, [operationId, state.realtimeUpdates]);

  return (
    <ProgressTracker
      {...props}
      progress={localProgress}
      status={localStatus}
    />
  );
};

export default ProgressTracker; 