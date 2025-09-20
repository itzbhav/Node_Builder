import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container, Typography, Box, Grid, Card, CardContent,
  Button, Chip, List, ListItem, ListItemText,
  Divider, Alert, CircularProgress, useTheme
} from '@mui/material';
import {
  CheckCircle, Download, PlayArrow, ArrowBack,
  Code, Security, Settings
} from '@mui/icons-material';
import { useIntegration } from '../context/IntegrationContext';
import axios from 'axios';
import toast from 'react-hot-toast';

const ReviewAndGenerate = () => {
  const navigate = useNavigate();
  const { integration } = useIntegration();
  const theme = useTheme();

  const [generating, setGenerating] = useState(false);
  const [generatedAgent, setGeneratedAgent] = useState(null);

  const handleGenerate = async () => {
    setGenerating(true);
    try {
      // Ensure proper data structure
      const requestData = {
        name: integration.name || 'Test Integration',
        description: integration.description || 'Test integration',
        platform: integration.platform || 'Test Platform',
        base_url: integration.base_url || 'https://api.example.com',
        auth: {
          auth_type: integration.auth?.auth_type || 'bearer_token',
          api_key: integration.auth?.token || 'test-token',
          ...integration.auth
        },
        tools: integration.tools?.map(tool => ({
          name: tool.name || 'default_tool',
          description: tool.description || 'Default tool description',
          method: tool.method || 'GET',
          endpoint: tool.endpoint || '/api/endpoint',
          parameters: tool.parameters || [],
          sample_prompts: tool.sample_prompts || []
        })) || []
      };

      console.log('Sending integration data:', requestData);
      
      const response = await axios.post('/api/integrations', requestData);

      if (response.data?.integration_id) {
        const agentResponse = await axios.post(`/api/integrations/${response.data.integration_id}/generate`);
        
        if (agentResponse.data?.success) {
          setGeneratedAgent(agentResponse.data);
          toast.success('Agent generated successfully!');
        } else {
          toast.error('Failed to generate agent');
        }
      } else {
        toast.error('Failed to create integration');
      }
    } catch (error) {
      toast.error('Failed to generate agent');
      console.error('Generation error:', error);
    } finally {
      setGenerating(false);
    }
  };

  const handleExport = async (format = 'zip') => {
    if (!generatedAgent?.integration_id) {
      toast.error('Please generate the agent first');
      return;
    }

    try {
      const response = await axios.get(`/api/agents/${generatedAgent.integration_id}/export`);

      if (response.data?.success) {
        // Download the agent files
        const downloadResponse = await axios.get(`/api/agents/${generatedAgent.integration_id}/download`, {
          responseType: 'blob'
        });

        // Create download link
        const url = window.URL.createObjectURL(new Blob([downloadResponse.data]));
        const link = document.createElement('a');
        link.href = url;
        link.setAttribute('download', `${integration.name || 'agent'}_package.zip`);
        document.body.appendChild(link);
        link.click();
        link.remove();
        window.URL.revokeObjectURL(url);

        toast.success('Agent package downloaded successfully!');
      } else {
        toast.error('Failed to export agent');
      }
    } catch (error) {
      console.error('Export error:', error);
      toast.error('Failed to export agent');
    }
  };

  const renderIntegrationSummary = () => (
    <Card sx={{ mb: 3 }}>
      <CardContent>
        <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
          <Settings sx={{ mr: 1 }} />
          Integration Summary
        </Typography>
        <Grid container spacing={2}>
          <Grid item xs={12} md={6}>
            <Typography variant="body2" color="text.secondary">Platform</Typography>
            <Typography variant="body1" sx={{ mb: 2 }}>{integration?.platform}</Typography>
          </Grid>
          <Grid item xs={12} md={6}>
            <Typography variant="body2" color="text.secondary">Integration Type</Typography>
            <Typography variant="body1" sx={{ mb: 2 }}>{integration?.integration_type}</Typography>
          </Grid>
          <Grid item xs={12}>
            <Typography variant="body2" color="text.secondary">Base URL</Typography>
            <Typography variant="body1" sx={{ mb: 2 }}>{integration?.base_url}</Typography>
          </Grid>
        </Grid>
      </CardContent>
    </Card>
  );

  const renderCapabilities = () => (
    <Card sx={{ mb: 3 }}>
      <CardContent>
        <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
          <Code sx={{ mr: 1 }} />
          Selected Capabilities ({integration?.capabilities?.length || integration?.tools?.length || 0})
        </Typography>
        <List dense>
          {(integration?.capabilities || integration?.tools || []).map((capability, index) => (
            <ListItem key={index} sx={{ px: 0 }}>
              <ListItemText
                primary={
                  <Box sx={{ display: 'flex', alignItems: 'center' }}>
                    <span style={{ marginRight: '8px' }}>{capability.icon || '🔗'}</span>
                    {capability.name || capability.title || `Capability ${index + 1}`}
                  </Box>
                }
                secondary={
                  <Box>
                    <Typography variant="body2" color="text.secondary" component="span">
                      {capability.description || capability.desc || 'No description available'}
                    </Typography>
                    <Box sx={{ mt: 1 }}>
                      <Chip 
                        label={capability.method || 'GET'} 
                        size="small" 
                        sx={{ mr: 1 }}
                        color={capability.method === 'POST' ? 'primary' : 
                               capability.method === 'GET' ? 'success' : 
                               capability.method === 'PUT' ? 'warning' : 
                               capability.method === 'DELETE' ? 'error' : 'default'}
                      />
                      <Chip 
                        label={capability.category || 'general'} 
                        size="small" 
                        variant="outlined" 
                      />
                    </Box>
                  </Box>
                }
              />
            </ListItem>
          ))}
        </List>
      </CardContent>
    </Card>
  );

  const renderAuthentication = () => (
    <Card sx={{ mb: 3 }}>
      <CardContent>
        <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
          <Security sx={{ mr: 1 }} />
          Authentication
        </Typography>
        <Grid container spacing={2}>
          <Grid item xs={12} md={6}>
            <Typography variant="body2" color="text.secondary">Type</Typography>
            <Typography variant="body1" sx={{ mb: 2 }}>
              {integration?.auth?.auth_type?.toUpperCase()}
            </Typography>
          </Grid>
          <Grid item xs={12} md={6}>
            <Typography variant="body2" color="text.secondary">Status</Typography>
            <Chip 
              label="Configured" 
              color="success" 
              size="small" 
              icon={<CheckCircle />}
            />
          </Grid>
        </Grid>
      </CardContent>
    </Card>
  );

  const renderGeneratedAgent = () => (
    <Card sx={{ mb: 3 }}>
      <CardContent>
        <Typography variant="h6" gutterBottom sx={{ display: 'flex', alignItems: 'center' }}>
          <CheckCircle sx={{ mr: 1, color: 'success.main' }} />
          Generated Agent
        </Typography>
        
        <Alert severity="success" sx={{ mb: 2 }}>
          Your agent has been successfully generated and is ready for deployment!
        </Alert>

        <Grid container spacing={2} sx={{ mb: 3 }}>
          <Grid item xs={12} md={6}>
            <Button
              variant="contained"
              fullWidth
              startIcon={<Download />}
              onClick={() => handleExport('zip')}
              sx={{ mb: 1 }}
            >
              Download ZIP
            </Button>
          </Grid>
          <Grid item xs={12} md={6}>
            <Button
              variant="outlined"
              fullWidth
              startIcon={<PlayArrow />}
              onClick={() => handleExport('docker')}
            >
              Docker Export
            </Button>
          </Grid>
        </Grid>

        <Typography variant="body2" color="text.secondary">
          The generated agent includes:
        </Typography>
        <List dense>
          <ListItem sx={{ px: 0 }}>
            <ListItemText primary="• Flask web server with REST API endpoints" />
          </ListItem>
          <ListItem sx={{ px: 0 }}>
            <ListItemText primary="• Natural language processing for intent recognition" />
          </ListItem>
          <ListItem sx={{ px: 0 }}>
            <ListItemText primary="• Authentication handling and API client" />
          </ListItem>
          <ListItem sx={{ px: 0 }}>
            <ListItemText primary="• Docker configuration for easy deployment" />
          </ListItem>
          <ListItem sx={{ px: 0 }}>
            <ListItemText primary="• Complete documentation and usage examples" />
          </ListItem>
        </List>
      </CardContent>
    </Card>
  );

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h4" gutterBottom sx={{ fontWeight: 600, mb: 4 }}>
        Review & Generate
      </Typography>

      {renderIntegrationSummary()}
      {renderCapabilities()}
      {renderAuthentication()}

      {!generatedAgent ? (
        <Card>
          <CardContent sx={{ textAlign: 'center', py: 4 }}>
            <Typography variant="h6" gutterBottom>
              Ready to Generate Your Agent?
            </Typography>
            <Typography variant="body2" color="text.secondary" sx={{ mb: 3 }}>
              Review the configuration above and click generate to create your deployable agent
            </Typography>
            
            <Button
              variant="contained"
              size="large"
              onClick={handleGenerate}
              disabled={generating}
              startIcon={generating ? <CircularProgress size={20} /> : <Code />}
              sx={{ mr: 2 }}
            >
              {generating ? 'Generating...' : 'Generate Agent'}
            </Button>
            
            <Button
              variant="outlined"
              onClick={() => navigate('/auth-setup')}
              startIcon={<ArrowBack />}
            >
              Back
            </Button>
          </CardContent>
        </Card>
      ) : (
        renderGeneratedAgent()
      )}

      <Alert severity="info" sx={{ mt: 3 }}>
        <Typography variant="body2">
          <strong>Next Steps:</strong> After downloading your agent, you can deploy it to any cloud platform, 
          integrate it with orchestrators like LangChain or n8n, or run it locally for testing.
        </Typography>
      </Alert>
    </Container>
  );
};

export default ReviewAndGenerate; 