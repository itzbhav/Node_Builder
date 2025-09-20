import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { 
  Box, 
  Typography, 
  Button, 
  Container, 
  Grid,
  Card,
  CardContent,
  Paper,
  Alert,
  CircularProgress,
  Chip
} from '@mui/material';
import { 
  ArrowBack, 
  Download, 
  CheckCircle, 
  Build 
} from '@mui/icons-material';
import axios from 'axios';

const NeoCyberReview = () => {
  const navigate = useNavigate();
  const [isGenerating, setIsGenerating] = useState(false);
  const [error, setError] = useState('');
  const [success, setSuccess] = useState(false);
  const [platformData, setPlatformData] = useState(null);
  const [selectedCapabilities, setSelectedCapabilities] = useState([]);

  useEffect(() => {
    loadStoredData();
  }, []);

  const loadStoredData = () => {
    try {
      const analysisData = localStorage.getItem('platformAnalysis');
      const integrationId = localStorage.getItem('integrationId');
      const capabilities = localStorage.getItem('selectedCapabilities');

      if (analysisData) {
        const analysis = JSON.parse(analysisData);
        setPlatformData({
          name: analysis.platform || analysis.platform_name || 'Unknown Platform',
          description: analysis.description || 'Generated platform integration',
          capabilities: capabilities ? JSON.parse(capabilities) : []
        });
      } else {
        // Fallback data
        setPlatformData({
          name: 'Slack',
          description: 'Integration for Slack messaging platform',
          capabilities: ['Send Message', 'Read Messages', 'Create Channel']
        });
      }
    } catch (err) {
      console.error('Error loading stored data:', err);
      setPlatformData({
        name: 'Slack',
        description: 'Integration for Slack messaging platform',
        capabilities: ['Send Message', 'Read Messages', 'Create Channel']
      });
    }
  };

  const handleGenerateAgent = async () => {
    setIsGenerating(true);
    setError('');

    try {
      // Get stored capabilities and platform data
      const selectedCapabilityIds = JSON.parse(localStorage.getItem('selectedCapabilities') || '[]');
      const analysisData = JSON.parse(localStorage.getItem('platformAnalysis') || '{}');
      const platformName = platformData?.name || 'platform';
      
      // Get full capability objects from the analysis data
      const allCapabilities = analysisData.capabilities || [];
      
      // The capabilities from analysisData don't have 'id' field
      // We need to match by name or create proper capability objects
      const selectedCapabilities = selectedCapabilityIds.map(id => {
        // First, try to find by exact ID match
        let cap = allCapabilities.find(c => c.id === id);
        if (cap) {
          return {
            id: cap.id,
            name: cap.name,
            method: cap.method,
            endpoint: cap.endpoint || cap.path,  // Handle both fields
            path: cap.endpoint || cap.path,      // Include both for compatibility
            description: cap.description
          };
        }

        // Try to find by matching the ID pattern (e.g., "capability_POST__api_conversations_list_general_0")
        const parts = id.split('_');
        if (parts.length >= 4) {
          const method = parts[1];
          const endpoint = '/' + parts.slice(2, -2).join('/').replace(/_/g, '.');
          
          // Find the matching capability
          cap = allCapabilities.find(c => 
            c.endpoint === endpoint || 
            c.path === endpoint ||
            c.endpoint === endpoint.replace('//', '/') ||
            c.path === endpoint.replace('//', '/')
          );
          
          if (cap) {
            return {
              id: id,
              name: cap.name,
              method: cap.method || method,
              endpoint: cap.endpoint || cap.path,
              path: cap.endpoint || cap.path,
              description: cap.description
            };
          }
        }
        
        // Try to find by name matching (for simpler cases)
        cap = allCapabilities.find(c => 
          c.name && c.name.toLowerCase().includes(id.toLowerCase()) ||
          id.toLowerCase().includes(c.name && c.name.toLowerCase())
        );
        
        if (cap) {
          return {
            id: id,
            name: cap.name,
            method: cap.method,
            endpoint: cap.endpoint || cap.path,
            path: cap.endpoint || cap.path,
            description: cap.description
          };
        }
        
        // Final fallback: Generate endpoint from the capability ID/name
        const cleanId = id.replace(/[^a-zA-Z0-9_]/g, '_').toLowerCase();
        const fallbackEndpoint = `/api/${cleanId}`;
        
        return {
          id: id,
          name: id.replace(/_/g, ' ').replace(/\b\w/g, l => l.toUpperCase()),
          method: 'POST',
          endpoint: fallbackEndpoint,
          path: fallbackEndpoint,
          description: `Generated capability for ${id}`
        };
      }).filter(cap => cap !== null);
      
      console.log('🔧 Generating agent with:', { 
        platformName, 
        selectedCapabilityIds: selectedCapabilityIds.length,
        fullCapabilities: selectedCapabilities.length 
      });
      
      // Call the node integration generation endpoint with full capability objects
      const response = await axios.post('http://localhost:8000/api/generate/node-integration', {
        platform_name: platformName,
        selected_capabilities: selectedCapabilities.length > 0 ? selectedCapabilities : selectedCapabilityIds
      });
      
      if (response.data.success) {
        setSuccess(true);
        
        // Get the generated files from the response
        const files = response.data.files;
        
        console.log('✅ Agent generation successful, creating ZIP...');
        
        // Create ZIP file using JSZip
        const JSZip = (await import('jszip')).default;
        const zip = new JSZip();
        
        // Add each file to the ZIP
        Object.entries(files).forEach(([filename, content]) => {
          zip.file(filename, content);
        });
        
        // Generate the ZIP blob
        const zipBlob = await zip.generateAsync({ type: 'blob' });
        
        // Create download link
        const url = window.URL.createObjectURL(zipBlob);
        const link = document.createElement('a');
        link.href = url;
        link.download = `${platformName.toLowerCase().replace(/\s+/g, '_')}_agent.zip`;
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        window.URL.revokeObjectURL(url);
        
        console.log('✅ Agent download completed');
      } else {
        throw new Error(response.data.error || 'Agent generation failed');
      }
    } catch (err) {
      console.error('Generation error:', err);
      console.error('Error response data:', err.response?.data);
      console.error('Error status:', err.response?.status);
      const errorMessage = err.response?.data?.error || err.message || 'Failed to generate agent';
      setError(`Failed to generate agent: ${errorMessage}`);
    } finally {
      setIsGenerating(false);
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

      <Container maxWidth="lg" sx={{ position: 'relative', zIndex: 1 }}>
        {/* Header */}
        <Box sx={{ display: 'flex', alignItems: 'center', py: 4 }}>
          <Button 
            startIcon={<ArrowBack />}
            onClick={() => navigate('/capabilities')}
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
            Review & Generate
          </Typography>
          
          <Typography 
            variant="h6" 
            sx={{ 
              color: 'text.secondary',
              mb: 6,
              maxWidth: 600,
              fontWeight: 400,
            }}
          >
            Review your integration configuration and generate your agent
          </Typography>

          {/* Review Cards */}
          <Grid container spacing={4} sx={{ mb: 6, width: '100%' }}>
            {/* Platform Summary */}
            <Grid item xs={12} md={6}>
              <Card
                elevation={0}
                sx={{
                  background: 'rgba(28, 28, 30, 0.8)',
                  backdropFilter: 'blur(12px)',
                  border: '1px solid rgba(255, 255, 255, 0.1)',
                  borderRadius: 3,
                  height: '100%',
                }}
              >
                <CardContent sx={{ p: 4 }}>
                  <Typography variant="h5" sx={{ color: 'text.primary', mb: 3, fontWeight: 600 }}>
                    Platform Summary
                  </Typography>
                  <Box sx={{ mb: 3 }}>
                    <Typography variant="h6" sx={{ color: 'primary.main', mb: 1 }}>
                      {platformData?.name || 'Loading...'}
                    </Typography>
                    <Typography variant="body2" sx={{ color: 'text.secondary' }}>
                      {platformData?.description || 'Description not available.'}
                    </Typography>
                  </Box>
                  <Box>
                    <Typography variant="body2" sx={{ color: 'text.secondary', mb: 2 }}>
                      Authentication: API Key
                    </Typography>
                    <Typography variant="body2" sx={{ color: 'text.secondary' }}>
                      Base URL: https://api.slack.com
                    </Typography>
                  </Box>
                </CardContent>
              </Card>
            </Grid>

            {/* Selected Capabilities */}
            <Grid item xs={12} md={6}>
              <Card
                elevation={0}
                sx={{
                  background: 'rgba(28, 28, 30, 0.8)',
                  backdropFilter: 'blur(12px)',
                  border: '1px solid rgba(255, 255, 255, 0.1)',
                  borderRadius: 3,
                  height: '100%',
                }}
              >
                <CardContent sx={{ p: 4 }}>
                  <Typography variant="h5" sx={{ color: 'text.primary', mb: 3, fontWeight: 600 }}>
                    Selected Capabilities
                  </Typography>
                  <Box sx={{ display: 'flex', flexWrap: 'wrap', gap: 1 }}>
                    {platformData?.capabilities?.map((capability, index) => (
                      <Chip
                        key={index}
                        label={capability}
                        icon={<CheckCircle />}
                        sx={{
                          background: 'rgba(142, 68, 243, 0.2)',
                          color: 'primary.main',
                          border: '1px solid rgba(142, 68, 243, 0.3)',
                        }}
                      />
                    )) || (
                      <Typography variant="body2" sx={{ color: 'text.secondary' }}>
                        No capabilities selected
                      </Typography>
                    )}
                  </Box>
                </CardContent>
              </Card>
            </Grid>
          </Grid>

          {/* Error Alert */}
          {error && (
            <Alert severity="error" sx={{ mb: 3, background: 'rgba(239, 68, 68, 0.1)' }}>
              {error}
            </Alert>
          )}

          {/* Success Alert */}
          {success && (
            <Alert severity="success" sx={{ mb: 3, background: 'rgba(16, 185, 129, 0.1)' }}>
              Agent generated successfully! Download started.
            </Alert>
          )}

          {/* Generate Button */}
          <Button
            variant="contained"
            size="large"
            startIcon={isGenerating ? <CircularProgress size={20} /> : <Build />}
            onClick={handleGenerateAgent}
            disabled={isGenerating}
            sx={{
              background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
              px: 4,
              py: 2,
              fontSize: '1.1rem',
              fontWeight: 600,
              borderRadius: 3,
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
            {isGenerating ? 'Generating...' : 'Generate Agent'}
          </Button>
        </Box>
      </Container>
    </Box>
  );
};

export default NeoCyberReview; 