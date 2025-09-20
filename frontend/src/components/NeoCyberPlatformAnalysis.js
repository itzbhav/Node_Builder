import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Box, 
  Typography, 
  Button, 
  Container, 
  TextField,
  Paper,
  Stack,
  Alert,
  CircularProgress,
  Tabs,
  Tab,
  Divider
} from '@mui/material';
import { 
  ArrowBack, 
  Search, 
  PlayArrow,
  AutoAwesome,
  Link
} from '@mui/icons-material';
import axios from 'axios';

const NeoCyberPlatformAnalysis = () => {
  const navigate = useNavigate();
  const [activeTab, setActiveTab] = useState(0);
  const [platformName, setPlatformName] = useState('');
  const [documentationUrl, setDocumentationUrl] = useState('');
  const [openapiSpecUrl, setOpenapiSpecUrl] = useState('');
  const [authType, setAuthType] = useState('');
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [error, setError] = useState('');

  const handleTabChange = (event, newValue) => {
    setActiveTab(newValue);
    setError('');
  };

  const handleAnalyze = async () => {
    // Validate input based on active tab
    if (activeTab === 0 && !platformName.trim()) {
      setError('Please enter a platform name');
      return;
    }
    if (activeTab === 1 && !documentationUrl.trim()) {
      setError('Please enter a documentation URL');
      return;
    }
    if (activeTab === 2 && !openapiSpecUrl.trim()) {
      setError('Please enter an OpenAPI spec URL');
      return;
    }

    setIsAnalyzing(true);
    setError('');

    try {
      let requestData = {};
      let endpoint = '';
      
      if (activeTab === 0) {
        // Automatic discovery path
        requestData = {
          platform_name: platformName.trim()
        };
        endpoint = '/api/process/dual-path';
      } else if (activeTab === 1) {
        // Manual URL processing path
        requestData = {
          documentation_url: documentationUrl.trim()
        };
        endpoint = '/api/process/dual-path';
      } else {
        // OpenAPI spec processing path
        requestData = {
          platform_name: platformName.trim() || 'Custom Platform',
          openapi_spec_url: openapiSpecUrl.trim(),
          auth_type: authType || null
        };
        endpoint = '/api/process/openapi';
      }

      console.log('Sending request:', requestData);

      // Call the appropriate endpoint
      const response = await axios.post(`http://localhost:8000${endpoint}`, requestData);

      if (response.data.success) {
        console.log('Analysis successful:', response.data);
        
        // Store results for next steps
        localStorage.setItem('platformAnalysis', JSON.stringify(response.data));
        localStorage.setItem('platformName', platformName.trim() || response.data.platform || 'Custom Platform');
        localStorage.setItem('processingPath', activeTab === 0 ? 'automatic' : 'manual');
        
        // Navigate to processing page
        navigate('/processing');
      } else {
        setError(response.data.error || 'Analysis failed');
      }
    } catch (err) {
      console.error('Analysis error:', err);
      setError(err.response?.data?.detail || 'Analysis failed. Please try again.');
    } finally {
      setIsAnalyzing(false);
    }
  };

  return (
    <Box 
      sx={{
        minHeight: '100vh',
        background: 'linear-gradient(135deg, #0a0a0a 0%, #1a1a1a 100%)',
        position: 'relative',
        overflow: 'hidden',
      }}
    >
      {/* Cyber Grid Background */}
      <Box
        sx={{
          position: 'absolute',
          top: 0,
          left: 0,
          right: 0,
          bottom: 0,
          backgroundImage: `
            linear-gradient(rgba(142, 68, 243, 0.1) 1px, transparent 1px),
            linear-gradient(90deg, rgba(142, 68, 243, 0.1) 1px, transparent 1px)
          `,
          backgroundSize: '20px 20px',
          opacity: 0.3,
        }}
      />

      <Container maxWidth="md" sx={{ position: 'relative', zIndex: 1 }}>
        {/* Header */}
        <Box sx={{ display: 'flex', alignItems: 'center', py: 4 }}>
          <Button 
            startIcon={<ArrowBack />}
            onClick={() => navigate('/')}
            sx={{ 
              color: 'text.secondary',
              '&:hover': { color: 'primary.main' }
            }}
          >
            Back
          </Button>
        </Box>

        {/* Main Content */}
        <Box sx={{ 
          display: 'flex', 
          flexDirection: 'column', 
          alignItems: 'center', 
          justifyContent: 'center', 
          minHeight: '70vh',
          textAlign: 'center'
        }}>
          <Typography 
            variant="h2" 
            sx={{ 
              fontWeight: 700,
              mb: 3,
              background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
              backgroundClip: 'text',
              WebkitBackgroundClip: 'text',
              WebkitTextFillColor: 'transparent',
            }}
          >
            Platform Analysis
          </Typography>
          
          <Typography 
            variant="h6" 
            sx={{ 
              color: 'text.secondary',
              mb: 6,
              maxWidth: 500,
              fontWeight: 400,
            }}
          >
            Choose your analysis method: automatic discovery or manual URL processing
          </Typography>

          {/* Analysis Method Tabs */}
          <Paper 
            elevation={0}
            sx={{ 
              p: 4, 
              mb: 4, 
              background: 'rgba(28, 28, 30, 0.8)',
              backdropFilter: 'blur(12px)',
              border: '1px solid rgba(255, 255, 255, 0.1)',
              borderRadius: 3,
              width: '100%',
              maxWidth: 600,
            }}
          >
            <Tabs 
              value={activeTab} 
              onChange={handleTabChange}
              sx={{
                mb: 3,
                '& .MuiTab-root': {
                  color: 'text.secondary',
                  '&.Mui-selected': {
                    color: 'primary.main',
                  },
                },
                '& .MuiTabs-indicator': {
                  backgroundColor: 'primary.main',
                },
              }}
            >
              <Tab 
                icon={<AutoAwesome />} 
                label="Automatic Discovery" 
                iconPosition="start"
              />
              <Tab 
                icon={<Link />} 
                label="Manual URL" 
                iconPosition="start"
              />
              <Tab 
                icon={<Search />} 
                label="OpenAPI Spec" 
                iconPosition="start"
              />
            </Tabs>

            <Divider sx={{ mb: 3, borderColor: 'rgba(255, 255, 255, 0.1)' }} />

            <Stack spacing={3}>
              {activeTab === 0 ? (
                // Automatic Discovery Tab
                <Box>
                  <Typography variant="body2" sx={{ color: 'text.secondary', mb: 2 }}>
                    Enter a platform name and let AI discover its API capabilities automatically
                  </Typography>
                  <TextField
                    fullWidth
                    label="Platform Name"
                    placeholder="e.g., Slack, Notion, Gmail, GitHub"
                    value={platformName}
                    onChange={(e) => setPlatformName(e.target.value)}
                    variant="outlined"
                    sx={{
                      '& .MuiOutlinedInput-root': {
                        '& fieldset': {
                          borderColor: 'rgba(255, 255, 255, 0.2)',
                        },
                        '&:hover fieldset': {
                          borderColor: 'primary.main',
                        },
                        '&.Mui-focused fieldset': {
                          borderColor: 'primary.main',
                        },
                      },
                      '& .MuiInputLabel-root': {
                        color: 'text.secondary',
                      },
                      '& .MuiInputBase-input': {
                        color: 'text.primary',
                      },
                    }}
                  />
                </Box>
              ) : activeTab === 1 ? (
                // Manual URL Tab
                <Box>
                  <Typography variant="body2" sx={{ color: 'text.secondary', mb: 2 }}>
                    Provide a documentation URL for precise API analysis
                  </Typography>
                  <TextField
                    fullWidth
                    label="Documentation URL"
                    placeholder="e.g., https://api.slack.com/web, https://docs.github.com/en/rest"
                    value={documentationUrl}
                    onChange={(e) => setDocumentationUrl(e.target.value)}
                    variant="outlined"
                    sx={{
                      '& .MuiOutlinedInput-root': {
                        '& fieldset': {
                          borderColor: 'rgba(255, 255, 255, 0.2)',
                        },
                        '&:hover fieldset': {
                          borderColor: 'primary.main',
                        },
                        '&.Mui-focused fieldset': {
                          borderColor: 'primary.main',
                        },
                      },
                      '& .MuiInputLabel-root': {
                        color: 'text.secondary',
                      },
                      '& .MuiInputBase-input': {
                        color: 'text.primary',
                      },
                    }}
                  />
                </Box>
              ) : (
                // OpenAPI Spec Tab
                <Box>
                  <Typography variant="body2" sx={{ color: 'text.secondary', mb: 2 }}>
                    Provide a direct OpenAPI/Swagger specification URL for precise endpoint extraction
                  </Typography>
                  <Stack spacing={2}>
                    <TextField
                      fullWidth
                      label="OpenAPI Spec URL"
                      placeholder="e.g., https://api.slack.com/specs/openapi/v2/slack_web.json"
                      value={openapiSpecUrl}
                      onChange={(e) => setOpenapiSpecUrl(e.target.value)}
                      variant="outlined"
                      sx={{
                        '& .MuiOutlinedInput-root': {
                          '& fieldset': {
                            borderColor: 'rgba(255, 255, 255, 0.2)',
                          },
                          '&:hover fieldset': {
                            borderColor: 'primary.main',
                          },
                          '&.Mui-focused fieldset': {
                            borderColor: 'primary.main',
                          },
                        },
                        '& .MuiInputLabel-root': {
                          color: 'text.secondary',
                        },
                        '& .MuiInputBase-input': {
                          color: 'text.primary',
                        },
                      }}
                    />
                    <TextField
                      fullWidth
                      label="Platform Name (Optional)"
                      placeholder="e.g., Slack, Custom API"
                      value={platformName}
                      onChange={(e) => setPlatformName(e.target.value)}
                      variant="outlined"
                      sx={{
                        '& .MuiOutlinedInput-root': {
                          '& fieldset': {
                            borderColor: 'rgba(255, 255, 255, 0.2)',
                          },
                          '&:hover fieldset': {
                            borderColor: 'primary.main',
                          },
                          '&.Mui-focused fieldset': {
                            borderColor: 'primary.main',
                          },
                        },
                        '& .MuiInputLabel-root': {
                          color: 'text.secondary',
                        },
                        '& .MuiInputBase-input': {
                          color: 'text.primary',
                        },
                      }}
                    />
                  </Stack>
                </Box>
              )}

              {error && (
                <Alert severity="error" sx={{ background: 'rgba(239, 68, 68, 0.1)' }}>
                  {error}
                </Alert>
              )}

              <Button
                variant="contained"
                size="large"
                startIcon={isAnalyzing ? <CircularProgress size={20} /> : <PlayArrow />}
                onClick={handleAnalyze}
                disabled={isAnalyzing}
                sx={{
                  background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
                  py: 2,
                  fontSize: '1.1rem',
                  fontWeight: 600,
                  borderRadius: 2,
                  boxShadow: '0 0 30px rgba(142, 68, 243, 0.4)',
                  '&:hover': {
                    background: 'linear-gradient(45deg, #a855f7, #c084fc)',
                    boxShadow: '0 0 40px rgba(142, 68, 243, 0.6)',
                    transform: 'translateY(-2px)',
                  },
                  '&:disabled': {
                    background: 'rgba(142, 68, 243, 0.3)',
                    boxShadow: 'none',
                  },
                  transition: 'all 0.3s ease',
                }}
              >
                {isAnalyzing ? 'Analyzing...' : `Analyze ${activeTab === 0 ? 'Platform' : 'Documentation'}`}
              </Button>
            </Stack>
          </Paper>
        </Box>
      </Container>
    </Box>
  );
};

export default NeoCyberPlatformAnalysis; 