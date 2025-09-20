import React from 'react';
import {
  Box,
  CircularProgress,
  Typography,
  LinearProgress,
  Card,
  CardContent,
  Fade,
  Chip,
  Avatar
} from '@mui/material';
import {
  Bolt,
  IntegrationInstructions,
  Code,
  Build,
  Settings,
  CloudDownload,
  AutoAwesome
} from '@mui/icons-material';

const LoadingSpinner = ({ 
  message = "Loading...",
  progress = null,
  type = "spinner",
  size = "medium",
  showIcon = true,
  variant = "primary"
}) => {
  const getIcon = () => {
    switch (variant) {
      case 'integration': return <IntegrationInstructions />;
      case 'code': return <Code />;
      case 'build': return <Build />;
      case 'settings': return <Settings />;
      case 'download': return <CloudDownload />;
      case 'ai': return <AutoAwesome />;
      default: return <Bolt />;
    }
  };

  const getSize = () => {
    switch (size) {
      case 'small': return 24;
      case 'large': return 60;
      default: return 40;
    }
  };

  const getColor = () => {
    switch (variant) {
      case 'integration': return '#ff6b35';
      case 'code': return '#4a90e2';
      case 'build': return '#4caf50';
      case 'settings': return '#ff9800';
      case 'download': return '#9c27b0';
      case 'ai': return '#e91e63';
      default: return '#ff6b35';
    }
  };

  if (type === "card") {
    return (
      <Fade in={true} timeout={300}>
        <Card sx={{ 
          maxWidth: 400, 
          mx: 'auto',
          background: 'linear-gradient(135deg, #2d2d2d 0%, #3d3d3d 100%)',
          border: '1px solid rgba(255,255,255,0.1)',
          boxShadow: '0 8px 32px rgba(0,0,0,0.3)'
        }}>
          <CardContent sx={{ p: 4, textAlign: 'center' }}>
            <Box sx={{ display: 'flex', justifyContent: 'center', mb: 3 }}>
              <Avatar sx={{ 
                width: 80, 
                height: 80, 
                bgcolor: getColor(),
                mb: 2
              }}>
                {getIcon()}
              </Avatar>
            </Box>
            
            <Typography variant="h6" gutterBottom sx={{ fontWeight: 'bold' }}>
              {message}
            </Typography>
            
            {progress !== null && (
              <Box sx={{ mt: 2 }}>
                <LinearProgress 
                  variant="determinate" 
                  value={progress} 
                  sx={{ 
                    height: 8, 
                    borderRadius: 4,
                    bgcolor: 'rgba(255,255,255,0.1)',
                    '& .MuiLinearProgress-bar': {
                      borderRadius: 4,
                      background: `linear-gradient(90deg, ${getColor()} 0%, ${getColor()}80 100%)`
                    }
                  }}
                />
                <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                  {Math.round(progress)}% complete
                </Typography>
              </Box>
            )}
            
            <Box sx={{ mt: 3 }}>
              <CircularProgress 
                size={getSize()} 
                sx={{ color: getColor() }}
              />
            </Box>
          </CardContent>
        </Card>
      </Fade>
    );
  }

  if (type === "inline") {
    return (
      <Box sx={{ display: 'flex', alignItems: 'center', gap: 2 }}>
        <CircularProgress size={getSize()} sx={{ color: getColor() }} />
        <Typography variant="body2" color="text.secondary">
          {message}
        </Typography>
        {progress !== null && (
          <Chip 
            label={`${Math.round(progress)}%`} 
            size="small" 
            sx={{ bgcolor: getColor(), color: 'white' }}
          />
        )}
      </Box>
    );
  }

  if (type === "fullscreen") {
    return (
      <Box sx={{
        position: 'fixed',
        top: 0,
        left: 0,
        right: 0,
        bottom: 0,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
        bgcolor: 'rgba(0,0,0,0.8)',
        backdropFilter: 'blur(10px)',
        zIndex: 9999
      }}>
        <Fade in={true} timeout={500}>
          <Box sx={{ textAlign: 'center' }}>
            {showIcon && (
              <Avatar sx={{ 
                width: 100, 
                height: 100, 
                bgcolor: getColor(),
                mx: 'auto',
                mb: 3
              }}>
                {getIcon()}
              </Avatar>
            )}
            
            <Typography variant="h5" gutterBottom sx={{ fontWeight: 'bold', color: 'white' }}>
              {message}
            </Typography>
            
            {progress !== null && (
              <Box sx={{ mt: 3, maxWidth: 300, mx: 'auto' }}>
                <LinearProgress 
                  variant="determinate" 
                  value={progress} 
                  sx={{ 
                    height: 10, 
                    borderRadius: 5,
                    bgcolor: 'rgba(255,255,255,0.2)',
                    '& .MuiLinearProgress-bar': {
                      borderRadius: 5,
                      background: `linear-gradient(90deg, ${getColor()} 0%, ${getColor()}80 100%)`
                    }
                  }}
                />
                <Typography variant="body1" sx={{ mt: 2, color: 'white' }}>
                  {Math.round(progress)}% complete
                </Typography>
              </Box>
            )}
            
            <Box sx={{ mt: 4 }}>
              <CircularProgress 
                size={60} 
                sx={{ color: getColor() }}
              />
            </Box>
          </Box>
        </Fade>
      </Box>
    );
  }

  // Default spinner
  return (
    <Box sx={{ 
      display: 'flex', 
      flexDirection: 'column', 
      alignItems: 'center', 
      justifyContent: 'center',
      p: 3
    }}>
      {showIcon && (
        <Avatar sx={{ 
          width: 60, 
          height: 60, 
          bgcolor: getColor(),
          mb: 2
        }}>
          {getIcon()}
        </Avatar>
      )}
      
      <CircularProgress 
        size={getSize()} 
        sx={{ color: getColor(), mb: 2 }}
      />
      
      <Typography variant="body1" color="text.secondary" align="center">
        {message}
      </Typography>
      
      {progress !== null && (
        <Box sx={{ width: '100%', mt: 2 }}>
          <LinearProgress 
            variant="determinate" 
            value={progress} 
            sx={{ 
              height: 6, 
              borderRadius: 3,
              bgcolor: 'rgba(255,255,255,0.1)',
              '& .MuiLinearProgress-bar': {
                borderRadius: 3,
                background: `linear-gradient(90deg, ${getColor()} 0%, ${getColor()}80 100%)`
              }
            }}
          />
          <Typography variant="caption" color="text.secondary" align="center" sx={{ mt: 1, display: 'block' }}>
            {Math.round(progress)}% complete
          </Typography>
        </Box>
      )}
    </Box>
  );
};

// Specialized loading components
export const IntegrationLoading = ({ message, progress }) => (
  <LoadingSpinner 
    message={message || "Building integration..."}
    progress={progress}
    variant="integration"
    type="card"
  />
);

export const CodeLoading = ({ message, progress }) => (
  <LoadingSpinner 
    message={message || "Generating code..."}
    progress={progress}
    variant="code"
    type="card"
  />
);

export const BuildLoading = ({ message, progress }) => (
  <LoadingSpinner 
    message={message || "Building agent..."}
    progress={progress}
    variant="build"
    type="card"
  />
);

export const AILoading = ({ message, progress }) => (
  <LoadingSpinner 
    message={message || "AI is thinking..."}
    progress={progress}
    variant="ai"
    type="card"
  />
);

export const FullscreenLoading = ({ message, progress }) => (
  <LoadingSpinner 
    message={message || "Processing..."}
    progress={progress}
    type="fullscreen"
  />
);

export default LoadingSpinner; 