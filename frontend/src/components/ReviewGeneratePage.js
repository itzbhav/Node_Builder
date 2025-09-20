import React, { useState } from 'react';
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
  Divider,
  List,
  ListItem,
  ListItemIcon,
  ListItemText,
  LinearProgress,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions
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
  FileUpload,
  Download,
  Share,
  Lock,
  Analytics,
  Settings,
  Event,
  Payment,
  PlayArrow,
  Download as DownloadIcon,
  Visibility,
  Speed,
  Assessment,
  CloudDownload
} from '@mui/icons-material';
import { useLocation, useNavigate } from 'react-router-dom';
import { useIntegration } from '../context/IntegrationContext';

const ReviewGeneratePage = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const { actions } = useIntegration();
  const [isGenerating, setIsGenerating] = useState(false);
  const [generationProgress, setGenerationProgress] = useState(0);
  const [showSuccessDialog, setShowSuccessDialog] = useState(false);
  
  const platformName = location.state?.platformName || 'Platform';
  const platformIcon = location.state?.platformIcon || '🔧';
  const selectedCapabilities = location.state?.selectedCapabilities || [];
  const totalCapabilities = location.state?.totalCapabilities || 0;

  const handleGenerateAgent = async () => {
    setIsGenerating(true);
    setGenerationProgress(0);
    
    try {
      // Simulate generation progress
      const progressSteps = [
        { step: 'Preparing Integration', progress: 20 },
        { step: 'Generating Code', progress: 40 },
        { step: 'Creating Agent Files', progress: 60 },
        { step: 'Optimizing Performance', progress: 80 },
        { step: 'Finalizing Package', progress: 100 }
      ];
      
      for (const step of progressSteps) {
        await new Promise(resolve => setTimeout(resolve, 1000));
        setGenerationProgress(step.progress);
      }
      
      // Show success dialog
      setShowSuccessDialog(true);
      
    } catch (error) {
      console.error('Error generating agent:', error);
    } finally {
      setIsGenerating(false);
    }
  };

  const handleDownloadAgent = () => {
    // Simulate download
    console.log('Downloading agent package...');
    setShowSuccessDialog(false);
    navigate('/');
  };

  const handleTestAgent = () => {
    setShowSuccessDialog(false);
    navigate('/tester');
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

  const getComplexityColor = (complexity) => {
    switch (complexity) {
      case 'Low': return '#22C55E';
      case 'Medium': return '#F59E0B';
      case 'High': return '#EF4444';
      default: return '#6B7280';
    }
  };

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
              <Typography variant="h3" sx={{
                fontWeight: 700,
                background: 'linear-gradient(135deg, #8A2BE2 0%, #22C55E 100%)',
                backgroundClip: 'text',
                WebkitBackgroundClip: 'text',
                WebkitTextFillColor: 'transparent',
                mb: 2
              }}>
                Review & Generate
              </Typography>
              
              <Typography variant="h6" color="text.secondary">
                Review your integration configuration and generate your agent
              </Typography>
            </Box>

            <Grid container spacing={4}>
              {/* Left Column - Summary */}
              <Grid item xs={12} md={6}>
                <Slide direction="left" in={true} timeout={400}>
                  <Card sx={{
                    background: 'rgba(28, 28, 30, 0.8)',
                    backdropFilter: 'blur(20px)',
                    border: '1px solid rgba(255, 255, 255, 0.1)',
                    borderRadius: 4,
                    boxShadow: '0 8px 32px rgba(0, 0, 0, 0.4)',
                    height: '100%'
                  }}>
                    <CardContent sx={{ p: 4 }}>
                      <Typography variant="h5" sx={{ mb: 3, fontWeight: 600 }}>
                        Integration Summary
                      </Typography>

                      {/* Platform Info */}
                      <Paper sx={{
                        background: 'rgba(34, 197, 94, 0.1)',
                        border: '1px solid rgba(34, 197, 94, 0.2)',
                        borderRadius: 3,
                        p: 3,
                        mb: 3
                      }}>
                        <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 2 }}>
                          <Avatar sx={{ bgcolor: 'rgba(34, 197, 94, 0.2)', fontSize: '1.5rem' }}>
                            {platformIcon}
                          </Avatar>
                          <Box>
                            <Typography variant="h6" sx={{ fontWeight: 600 }}>
                              {platformName} Platform
                            </Typography>
                            <Typography variant="body2" color="text.secondary">
                              Platform Integration
                            </Typography>
                          </Box>
                          <Chip 
                            label="Ready" 
                            color="success" 
                            size="small"
                            icon={<CheckCircle />}
                            sx={{ ml: 'auto' }}
                          />
                        </Box>
                      </Paper>

                      {/* Capabilities Summary */}
                      <Box sx={{ mb: 3 }}>
                        <Typography variant="h6" sx={{ mb: 2 }}>
                          Selected Capabilities
                        </Typography>
                        
                        <Box sx={{ display: 'flex', gap: 1, mb: 2, flexWrap: 'wrap' }}>
                          <Chip 
                            label={`${selectedCapabilities.length} Selected`}
                            color="primary"
                            icon={<CheckCircle />}
                          />
                          <Chip 
                            label={`${totalCapabilities} Total Available`}
                            variant="outlined"
                          />
                        </Box>

                        <List sx={{ bgcolor: 'rgba(255, 255, 255, 0.02)', borderRadius: 2 }}>
                          {selectedCapabilities.map((capability, index) => (
                            <ListItem key={capability.id} sx={{ py: 1 }}>
                              <ListItemIcon>
                                <Avatar sx={{
                                  width: 32,
                                  height: 32,
                                  bgcolor: 'rgba(138, 43, 226, 0.2)',
                                  fontSize: '0.8rem'
                                }}>
                                  {capability.icon}
                                </Avatar>
                              </ListItemIcon>
                              <ListItemText
                                primary={capability.name}
                                secondary={capability.description}
                                primaryTypographyProps={{ variant: 'body2', fontWeight: 600 }}
                                secondaryTypographyProps={{ variant: 'caption' }}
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
                            </ListItem>
                          ))}
                        </List>
                      </Box>

                      {/* Integration Features */}
                      <Box>
                        <Typography variant="h6" sx={{ mb: 2 }}>
                          What You'll Get
                        </Typography>
                        
                        <List dense>
                          {[
                            { icon: <Code />, text: 'Generated Agent Code', desc: 'Ready-to-deploy Python agent' },
                            { icon: <Bolt />, text: 'API Integration', desc: 'Full API connectivity' },
                            { icon: <Settings />, text: 'Configuration Files', desc: 'Environment setup included' },
                            { icon: <CloudDownload />, text: 'Deployment Package', desc: 'ZIP file with all files' },
                            { icon: <Speed />, text: 'Performance Optimized', desc: 'AI-optimized for speed' }
                          ].map((feature, index) => (
                            <ListItem key={index} sx={{ py: 1 }}>
                              <ListItemIcon>
                                <Avatar sx={{
                                  width: 32,
                                  height: 32,
                                  bgcolor: 'rgba(138, 43, 226, 0.2)',
                                  fontSize: '0.8rem'
                                }}>
                                  {feature.icon}
                                </Avatar>
                              </ListItemIcon>
                              <ListItemText
                                primary={feature.text}
                                secondary={feature.desc}
                                primaryTypographyProps={{ variant: 'body2', fontWeight: 600 }}
                                secondaryTypographyProps={{ variant: 'caption' }}
                              />
                            </ListItem>
                          ))}
                        </List>
                      </Box>
                    </CardContent>
                  </Card>
                </Slide>
              </Grid>

              {/* Right Column - Generate */}
              <Grid item xs={12} md={6}>
                <Slide direction="right" in={true} timeout={600}>
                  <Card sx={{
                    background: 'rgba(28, 28, 30, 0.8)',
                    backdropFilter: 'blur(20px)',
                    border: '1px solid rgba(255, 255, 255, 0.1)',
                    borderRadius: 4,
                    boxShadow: '0 8px 32px rgba(0, 0, 0, 0.4)',
                    height: '100%'
                  }}>
                    <CardContent sx={{ p: 4, textAlign: 'center' }}>
                      <Typography variant="h5" sx={{ mb: 3, fontWeight: 600 }}>
                        Generate Your Agent
                      </Typography>

                      {!isGenerating ? (
                        <>
                          <Avatar sx={{
                            width: 120,
                            height: 120,
                            bgcolor: 'rgba(138, 43, 226, 0.2)',
                            border: '2px solid rgba(138, 43, 226, 0.3)',
                            mb: 3,
                            mx: 'auto'
                          }}>
                            <AutoAwesome sx={{ fontSize: 60, color: '#8A2BE2' }} />
                          </Avatar>
                          
                          <Typography variant="h6" sx={{ mb: 2 }}>
                            Ready to Generate
                          </Typography>
                          
                          <Typography variant="body1" color="text.secondary" sx={{ mb: 4 }}>
                            Click the button below to generate your {platformName} integration agent with {selectedCapabilities.length} selected capabilities.
                          </Typography>

                          <Button
                            variant="contained"
                            size="large"
                            onClick={handleGenerateAgent}
                            startIcon={<PlayArrow />}
                            sx={{
                              py: 3,
                              px: 6,
                              background: 'linear-gradient(135deg, #8A2BE2 0%, #22C55E 100%)',
                              borderRadius: 3,
                              fontSize: '1.2rem',
                              fontWeight: 600,
                              textTransform: 'none',
                              boxShadow: '0 8px 32px rgba(138, 43, 226, 0.4)',
                              '&:hover': {
                                background: 'linear-gradient(135deg, #7B1FA2 0%, #1E8A3E 100%)',
                                transform: 'translateY(-2px)',
                                boxShadow: '0 12px 40px rgba(138, 43, 226, 0.5)'
                              }
                            }}
                          >
                            Generate Agent
                          </Button>
                        </>
                      ) : (
                        <>
                          <Avatar sx={{
                            width: 120,
                            height: 120,
                            bgcolor: 'rgba(138, 43, 226, 0.2)',
                            border: '2px solid rgba(138, 43, 226, 0.3)',
                            mb: 3,
                            mx: 'auto',
                            animation: 'pulse 2s ease-in-out infinite'
                          }}>
                            <Bolt sx={{ fontSize: 60, color: '#8A2BE2' }} />
                          </Avatar>
                          
                          <Typography variant="h6" sx={{ mb: 2 }}>
                            Generating Agent...
                          </Typography>
                          
                          <Box sx={{ mb: 3 }}>
                            <LinearProgress 
                              variant="determinate" 
                              value={generationProgress} 
                              sx={{ 
                                height: 10, 
                                borderRadius: 5,
                                bgcolor: 'rgba(255, 255, 255, 0.1)',
                                '& .MuiLinearProgress-bar': {
                                  borderRadius: 5,
                                  background: 'linear-gradient(90deg, #8A2BE2 0%, #22C55E 100%)'
                                }
                              }}
                            />
                            <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                              {Math.round(generationProgress)}% complete
                            </Typography>
                          </Box>
                        </>
                      )}
                    </CardContent>
                  </Card>
                </Slide>
              </Grid>
            </Grid>
          </Box>
        </Fade>
      </Container>

      {/* Success Dialog */}
      <Dialog 
        open={showSuccessDialog} 
        onClose={() => setShowSuccessDialog(false)}
        maxWidth="sm"
        fullWidth
      >
        <DialogTitle sx={{ textAlign: 'center' }}>
          <Avatar sx={{
            width: 80,
            height: 80,
            bgcolor: 'rgba(34, 197, 94, 0.2)',
            border: '2px solid rgba(34, 197, 94, 0.3)',
            mx: 'auto',
            mb: 2
          }}>
            <CheckCircle sx={{ fontSize: 40, color: '#22C55E' }} />
          </Avatar>
          <Typography variant="h5" sx={{ fontWeight: 600 }}>
            Agent Generated Successfully!
          </Typography>
        </DialogTitle>
        <DialogContent>
          <Typography variant="body1" sx={{ mb: 3, textAlign: 'center' }}>
            Your {platformName} integration agent has been generated and is ready for download.
          </Typography>
          
          <Paper sx={{
            background: 'rgba(34, 197, 94, 0.1)',
            border: '1px solid rgba(34, 197, 94, 0.2)',
            borderRadius: 2,
            p: 2,
            mb: 3
          }}>
            <Typography variant="body2" color="text.secondary">
              Package includes: Agent code, configuration files, documentation, and deployment instructions.
            </Typography>
          </Paper>
        </DialogContent>
        <DialogActions sx={{ justifyContent: 'center', gap: 2, pb: 3 }}>
          <Button
            variant="outlined"
            onClick={handleTestAgent}
            startIcon={<Visibility />}
          >
            Test Agent
          </Button>
          <Button
            variant="contained"
            onClick={handleDownloadAgent}
            startIcon={<DownloadIcon />}
            sx={{
              background: 'linear-gradient(135deg, #8A2BE2 0%, #22C55E 100%)',
              '&:hover': {
                background: 'linear-gradient(135deg, #7B1FA2 0%, #1E8A3E 100%)'
              }
            }}
          >
            Download Package
          </Button>
        </DialogActions>
      </Dialog>

      <style jsx>{`
        @keyframes pulse {
          0% { opacity: 0.3; }
          100% { opacity: 0.6; }
        }
      `}</style>
    </Box>
  );
};

export default ReviewGeneratePage; 