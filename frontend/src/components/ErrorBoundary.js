import React from 'react';
import {
  Box,
  Card,
  CardContent,
  Typography,
  Button,
  Alert,
  AlertTitle,
  Divider,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  Paper,
  Chip,
  IconButton,
  Tooltip
} from '@mui/material';
import {
  Error,
  Refresh,
  BugReport,
  Info,
  Warning,
  CheckCircle,
  ExpandMore,
  ExpandLess,
  ContentCopy,
  Report
} from '@mui/icons-material';

class ErrorBoundary extends React.Component {
  constructor(props) {
    super(props);
    this.state = { 
      hasError: false, 
      error: null, 
      errorInfo: null,
      showDetails: false,
      errorId: null
    };
  }

  static getDerivedStateFromError(error) {
    return { hasError: true };
  }

  componentDidCatch(error, errorInfo) {
    // Generate unique error ID
    const errorId = `error_${Date.now()}_${Math.random().toString(36).substr(2, 9)}`;
    
    this.setState({
      error,
      errorInfo,
      errorId
    });

    // Log error to console for debugging
    console.error('Error Boundary Caught Error:', error, errorInfo);
    
    // In production, you would send this to an error reporting service
    // this.logErrorToService(error, errorInfo, errorId);
  }

  logErrorToService = (error, errorInfo, errorId) => {
    // Example error reporting to external service
    const errorReport = {
      id: errorId,
      message: error.message,
      stack: error.stack,
      componentStack: errorInfo.componentStack,
      timestamp: new Date().toISOString(),
      userAgent: navigator.userAgent,
      url: window.location.href
    };

    // Send to your error reporting service
    // fetch('/api/errors', {
    //   method: 'POST',
    //   headers: { 'Content-Type': 'application/json' },
    //   body: JSON.stringify(errorReport)
    // });
  };

  handleRetry = () => {
    this.setState({ 
      hasError: false, 
      error: null, 
      errorInfo: null,
      showDetails: false 
    });
  };

  handleCopyError = () => {
    const errorText = `
Error ID: ${this.state.errorId}
Message: ${this.state.error?.message}
Stack: ${this.state.error?.stack}
Component Stack: ${this.state.errorInfo?.componentStack}
URL: ${window.location.href}
Timestamp: ${new Date().toISOString()}
    `.trim();

    navigator.clipboard.writeText(errorText).then(() => {
      // Show success message
      console.log('Error details copied to clipboard');
    });
  };

  handleReportError = () => {
    // Open email client with error details
    const subject = encodeURIComponent(`Error Report - ${this.state.errorId}`);
    const body = encodeURIComponent(`
Error Details:
- ID: ${this.state.errorId}
- Message: ${this.state.error?.message}
- URL: ${window.location.href}
- Timestamp: ${new Date().toISOString()}

Please provide additional context about what you were doing when this error occurred.
    `);
    
    window.open(`mailto:support@example.com?subject=${subject}&body=${body}`);
  };

  render() {
    if (this.state.hasError) {
      return (
        <Box sx={{ 
          minHeight: '100vh',
          display: 'flex',
          alignItems: 'center',
          justifyContent: 'center',
          p: 3,
          background: 'linear-gradient(135deg, #1a1a1a 0%, #2d2d2d 100%)'
        }}>
          <Card sx={{ 
            maxWidth: 600, 
            width: '100%',
            background: 'linear-gradient(135deg, #2d2d2d 0%, #3d3d3d 100%)',
            border: '1px solid rgba(255,255,255,0.1)',
            boxShadow: '0 8px 32px rgba(0,0,0,0.3)'
          }}>
            <CardContent sx={{ p: 4 }}>
              {/* Header */}
              <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
                <Box sx={{ 
                  display: 'flex', 
                  alignItems: 'center', 
                  justifyContent: 'center',
                  width: 60, 
                  height: 60, 
                  borderRadius: '50%',
                  bgcolor: 'error.main',
                  mr: 2
                }}>
                  <Error sx={{ fontSize: 32, color: 'white' }} />
                </Box>
                <Box>
                  <Typography variant="h4" sx={{ fontWeight: 'bold', mb: 1 }}>
                    Something went wrong
                  </Typography>
                  <Typography variant="body1" color="text.secondary">
                    We've encountered an unexpected error. Our team has been notified.
                  </Typography>
                </Box>
              </Box>

              {/* Error Alert */}
              <Alert severity="error" sx={{ mb: 3 }}>
                <AlertTitle>Error Details</AlertTitle>
                <Typography variant="body2">
                  {this.state.error?.message || 'An unexpected error occurred'}
                </Typography>
                {this.state.errorId && (
                  <Chip 
                    label={`Error ID: ${this.state.errorId}`} 
                    size="small" 
                    sx={{ mt: 1 }}
                  />
                )}
              </Alert>

              {/* Quick Actions */}
              <Box sx={{ mb: 3 }}>
                <Typography variant="h6" gutterBottom>
                  What would you like to do?
                </Typography>
                <Box sx={{ display: 'flex', gap: 2, flexWrap: 'wrap' }}>
                  <Button
                    variant="contained"
                    startIcon={<Refresh />}
                    onClick={this.handleRetry}
                    sx={{ 
                      background: 'linear-gradient(135deg, #ff6b35 0%, #e64a19 100%)',
                      '&:hover': {
                        background: 'linear-gradient(135deg, #e64a19 0%, #d84315 100%)'
                      }
                    }}
                  >
                    Try Again
                  </Button>
                  <Button
                    variant="outlined"
                    startIcon={<ContentCopy />}
                    onClick={this.handleCopyError}
                  >
                    Copy Error Details
                  </Button>
                  <Button
                    variant="outlined"
                    startIcon={<Report />}
                    onClick={this.handleReportError}
                  >
                    Report Issue
                  </Button>
                </Box>
              </Box>

              {/* Troubleshooting Tips */}
              <Paper sx={{ p: 2, mb: 3, bgcolor: 'rgba(255,255,255,0.05)' }}>
                <Typography variant="h6" gutterBottom>
                  Troubleshooting Tips
                </Typography>
                <List dense>
                  <ListItem>
                    <ListItemIcon>
                      <CheckCircle color="success" />
                    </ListItemIcon>
                    <ListItemText 
                      primary="Refresh the page" 
                      secondary="This often resolves temporary issues"
                    />
                  </ListItem>
                  <ListItem>
                    <ListItemIcon>
                      <Info color="info" />
                    </ListItemIcon>
                    <ListItemText 
                      primary="Clear browser cache" 
                      secondary="Remove any corrupted cached data"
                    />
                  </ListItem>
                  <ListItem>
                    <ListItemIcon>
                      <Warning color="warning" />
                    </ListItemIcon>
                    <ListItemText 
                      primary="Check your internet connection" 
                      secondary="Ensure you have a stable connection"
                    />
                  </ListItem>
                </List>
              </Paper>

              {/* Technical Details (Collapsible) */}
              <Box>
                <Button
                  variant="text"
                  startIcon={this.state.showDetails ? <ExpandLess /> : <ExpandMore />}
                  onClick={() => this.setState({ showDetails: !this.state.showDetails })}
                  sx={{ mb: 2 }}
                >
                  {this.state.showDetails ? 'Hide' : 'Show'} Technical Details
                </Button>
                
                {this.state.showDetails && (
                  <Paper sx={{ p: 2, bgcolor: 'rgba(0,0,0,0.3)', fontFamily: 'monospace' }}>
                    <Typography variant="body2" component="pre" sx={{ 
                      whiteSpace: 'pre-wrap', 
                      fontSize: '0.75rem',
                      color: 'text.secondary'
                    }}>
                      {this.state.error?.stack}
                    </Typography>
                  </Paper>
                )}
              </Box>

              {/* Contact Support */}
              <Divider sx={{ my: 3 }} />
              <Box sx={{ textAlign: 'center' }}>
                <Typography variant="body2" color="text.secondary" gutterBottom>
                  Still having issues?
                </Typography>
                <Button
                  variant="text"
                  startIcon={<BugReport />}
                  onClick={this.handleReportError}
                  sx={{ color: 'primary.main' }}
                >
                  Contact Support
                </Button>
              </Box>
            </CardContent>
          </Card>
        </Box>
      );
    }

    return this.props.children;
  }
}

export default ErrorBoundary; 