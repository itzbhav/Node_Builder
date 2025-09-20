import React, { useState, useCallback } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container, Typography, Box, Grid, Card, CardContent,
  Button, TextField, Alert, CircularProgress, useTheme,
  Chip, List, ListItem, ListItemIcon, ListItemText
} from '@mui/material';
import { CheckCircle, Settings } from '@mui/icons-material';
import axios from 'axios';
import toast from 'react-hot-toast';
import { useIntegration } from '../context/IntegrationContext';
import CloudUploadIcon from '@mui/icons-material/CloudUpload';

const CapabilityBuilder = () => {
  const navigate = useNavigate();
  const { updateIntegration, addTool, nextStep } = useIntegration();

  // Core states
  const [platformName, setPlatformName] = useState('');
  const [platformDescription, setPlatformDescription] = useState('');
  const [integrationType, setIntegrationType] = useState(null);
  const [capabilities, setCapabilities] = useState([]);
  const [selectedCapabilities, setSelectedCapabilities] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [integrationTypes, setIntegrationTypes] = useState([]);
  const [customCapabilities, setCustomCapabilities] = useState([]);
  const [showCustomForm, setShowCustomForm] = useState(false);
  const [customForm, setCustomForm] = useState({
    name: '',
    description: '',
    method: 'GET',
    endpoint: '',
    scope_type: '',
    required_scope: '',
    parameters: [],
    sample_prompts: []
  });

  const [openApiCapabilities, setOpenApiCapabilities] = useState([]);
  const [showOpenApiUpload, setShowOpenApiUpload] = useState(false);
  const [openApiFile, setOpenApiFile] = useState(null);
  const [openApiLoading, setOpenApiLoading] = useState(false);

  // Handle OpenAPI file upload
  const handleOpenApiFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setOpenApiFile(e.target.files[0]);
    }
  };

  const handleOpenApiUpload = async () => {
    if (!openApiFile) return;
    setOpenApiLoading(true);
    try {
      const formData = new FormData();
      formData.append('file', openApiFile);
      const response = await axios.post('/api/openapi/parse', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });
      if (response.data?.success) {
        setOpenApiCapabilities(response.data.capabilities);
        toast.success(`Imported ${response.data.capabilities.length} capabilities from OpenAPI!`);
      } else {
        toast.error('Failed to parse OpenAPI');
      }
    } catch (e) {
      toast.error('Failed to parse OpenAPI');
    } finally {
      setOpenApiLoading(false);
    }
  };

  // Step 1: Handle platform name submission
  const handlePlatformSubmit = useCallback(async () => {
    if (!platformName.trim()) {
      toast.error('Please enter a platform name');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      // First, get integration types
      const response = await axios.post('/api/platforms/custom/analyze', {
        platform_name: platformName,
        platform_description: platformDescription
      });

      if (response.data?.success && response.data?.platform_info?.integration_types?.length > 0) {
        // Show integration type selection
        setIntegrationType(null);
        setCapabilities([]);
        setSelectedCapabilities([]);
        setIntegrationTypes(response.data.platform_info.integration_types);
        
        // Update global state
        updateIntegration({
          name: platformName,
          description: platformDescription,
          platform: platformName.toLowerCase().replace(/\s+/g, '_'),
          base_url: response.data.platform_info.base_url
        });
      } else {
        throw new Error('No integration types found');
      }
    } catch (error) {
      console.error('Error:', error);
      setError('Failed to analyze platform. Please try again.');
      toast.error('Failed to analyze platform');
    } finally {
      setLoading(false);
    }
  }, [platformName, platformDescription, updateIntegration]);

  // Step 2: Handle integration type selection
  const handleTypeSelect = useCallback(async (type) => {
    setIntegrationType(type);
    setLoading(true);
    setError(null);

    try {
      // Get capabilities for selected type
      const response = await axios.post('/api/platforms/custom/capabilities', {
        platform_name: platformName,
        integration_type: type
      });

      if (response.data?.capabilities?.length > 0) {
        setCapabilities(response.data.capabilities);
        toast.success(`Found ${response.data.capabilities.length} capabilities!`);
      } else {
        throw new Error('No capabilities found');
      }
    } catch (error) {
      console.error('Error:', error);
      setError('Failed to get capabilities. You can add them manually.');
      toast.error('Failed to get capabilities');
    } finally {
      setLoading(false);
    }
  }, [platformName]);

  // Step 3: Handle capability selection
  const handleCapabilityToggle = useCallback((capability) => {
    setSelectedCapabilities(prev => {
      const isSelected = prev.some(cap => cap.name === capability.name);
      return isSelected 
        ? prev.filter(cap => cap.name !== capability.name)
        : [...prev, capability];
    });
  }, []);

  // Step 4: Handle capability addition
  const handleAddCapabilities = useCallback(() => {
    if (selectedCapabilities.length === 0) {
      toast.error('Please select at least one capability');
      return;
    }

    selectedCapabilities.forEach(capability => {
      addTool({
        name: capability.name,
        description: capability.description,
        method: capability.method,
        endpoint: capability.endpoint,
        parameters: capability.parameters || [],
        sample_prompts: capability.sample_prompts || [],
        scope_type: capability.scope_type,
        required_scope: capability.required_scope
      });
    });

    toast.success('Added selected capabilities');
    nextStep();
    navigate('/auth');
  }, [selectedCapabilities, addTool, nextStep, navigate]);

  // Add custom capability to the list
  const handleAddCustomCapability = useCallback(() => {
    if (!customForm.name || !customForm.endpoint || !customForm.method) {
      toast.error('Name, method, and endpoint are required');
      return;
    }
    setCustomCapabilities(prev => [...prev, { ...customForm }]);
    setShowCustomForm(false);
    setCustomForm({
      name: '', description: '', method: 'GET', endpoint: '', scope_type: '', required_scope: '', parameters: [], sample_prompts: []
    });
    toast.success('Custom capability added');
  }, [customForm]);

  // Merge all capabilities for selection
  const allCapabilities = [...capabilities, ...customCapabilities, ...openApiCapabilities];

  // Render platform input
  if (!integrationType && capabilities.length === 0) {
    return (
      <Container maxWidth="sm" sx={{ py: 4 }}>
        <Card>
          <CardContent sx={{ p: 4 }}>
            <Typography variant="h5" gutterBottom align="center">
              Define Your Integration
            </Typography>
            
            <Box mt={3}>
              <TextField
                fullWidth
                label="Platform Name"
                value={platformName}
                onChange={(e) => setPlatformName(e.target.value)}
                placeholder="e.g., Slack, Zoho Mail"
                disabled={loading}
                required
              />
            </Box>
            
            <Box mt={2}>
              <TextField
                fullWidth
                label="Description (Optional)"
                value={platformDescription}
                onChange={(e) => setPlatformDescription(e.target.value)}
                placeholder="Briefly describe what this platform does"
                multiline
                rows={3}
                disabled={loading}
              />
            </Box>

            {error && (
              <Alert severity="error" sx={{ mt: 2 }}>
                {error}
              </Alert>
            )}

            <Box mt={3} textAlign="center">
              <Button
                variant="contained"
                onClick={handlePlatformSubmit}
                disabled={loading || !platformName.trim()}
              >
                {loading ? (
                  <CircularProgress size={24} color="inherit" />
                ) : (
                  'Research Platform'
                )}
              </Button>
            </Box>
          </CardContent>
        </Card>
      </Container>
    );
  }

  // Render integration type selection
  if (!integrationType) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Typography variant="h5" gutterBottom align="center">
          Choose Integration Type
        </Typography>
        
        <Grid container spacing={3} sx={{ mt: 2 }}>
          <Grid item xs={12} md={6}>
            <Card
              sx={{
                cursor: 'pointer',
                '&:hover': { transform: 'translateY(-4px)', boxShadow: 4 },
                transition: 'all 0.2s'
              }}
              onClick={() => handleTypeSelect('bot')}
            >
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  Bot Integration
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Create an automated bot that can send messages, monitor channels, and respond to events
                </Typography>
                <Box mt={2}>
                  <Typography variant="subtitle2" gutterBottom>
                    Common Use Cases:
                  </Typography>
                  <List dense>
                    <ListItem>
                      <ListItemIcon>
                        <CheckCircle fontSize="small" color="success" />
                      </ListItemIcon>
                      <ListItemText primary="Automated messaging" />
                    </ListItem>
                    <ListItem>
                      <ListItemIcon>
                        <CheckCircle fontSize="small" color="success" />
                      </ListItemIcon>
                      <ListItemText primary="Channel monitoring" />
                    </ListItem>
                    <ListItem>
                      <ListItemIcon>
                        <CheckCircle fontSize="small" color="success" />
                      </ListItemIcon>
                      <ListItemText primary="Event handling" />
                    </ListItem>
                  </List>
                </Box>
              </CardContent>
            </Card>
          </Grid>
          
          <Grid item xs={12} md={6}>
            <Card
              sx={{
                cursor: 'pointer',
                '&:hover': { transform: 'translateY(-4px)', boxShadow: 4 },
                transition: 'all 0.2s'
              }}
              onClick={() => handleTypeSelect('user')}
            >
              <CardContent>
                <Typography variant="h6" gutterBottom>
                  User Integration
                </Typography>
                <Typography variant="body2" color="text.secondary">
                  Build integration that acts on behalf of users with their permissions
                </Typography>
                <Box mt={2}>
                  <Typography variant="subtitle2" gutterBottom>
                    Common Use Cases:
                  </Typography>
                  <List dense>
                    <ListItem>
                      <ListItemIcon>
                        <CheckCircle fontSize="small" color="success" />
                      </ListItemIcon>
                      <ListItemText primary="User-specific actions" />
                    </ListItem>
                    <ListItem>
                      <ListItemIcon>
                        <CheckCircle fontSize="small" color="success" />
                      </ListItemIcon>
                      <ListItemText primary="File management" />
                    </ListItem>
                    <ListItem>
                      <ListItemIcon>
                        <CheckCircle fontSize="small" color="success" />
                      </ListItemIcon>
                      <ListItemText primary="Personal automation" />
                    </ListItem>
                  </List>
                </Box>
              </CardContent>
            </Card>
          </Grid>
        </Grid>
      </Container>
    );
  }

  // Render capabilities
  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      <Typography variant="h5" gutterBottom align="center">
        Select Capabilities
      </Typography>

      {loading ? (
        <Box display="flex" justifyContent="center" my={4}>
          <CircularProgress />
        </Box>
      ) : error ? (
        <Alert 
          severity="warning" 
          action={
            <Button color="inherit" size="small" onClick={() => navigate('/auth')}>
              Continue Manually
            </Button>
          }
        >
          {error}
        </Alert>
      ) : allCapabilities.length === 0 ? (
        <Box textAlign="center" mt={4}>
          <Typography color="text.secondary" gutterBottom>
            No capabilities found automatically
          </Typography>
          <Button
            variant="contained"
            onClick={() => setShowCustomForm(true)}
            startIcon={<Settings />}
          >
            Add Capabilities Manually
          </Button>
        </Box>
      ) : (
        <>
          <Grid container spacing={2} sx={{ mt: 2 }}>
            {allCapabilities.map((capability, index) => (
              <Grid item xs={12} key={index}>
                <Card
                  variant="outlined"
                  sx={{
                    cursor: 'pointer',
                    bgcolor: selectedCapabilities.some(cap => cap.name === capability.name)
                      ? 'primary.50'
                      : 'background.paper'
                  }}
                  onClick={() => handleCapabilityToggle(capability)}
                >
                  <CardContent>
                    <Box display="flex" alignItems="center" gap={1}>
                      <Typography variant="h6">
                        {capability.name}
                      </Typography>
                      <Chip 
                        label={capability.method} 
                        size="small"
                        color="primary"
                      />
                      <Chip 
                        label={capability.scope_type}
                        size="small"
                        variant="outlined"
                      />
                    </Box>
                    
                    <Typography variant="body2" color="text.secondary" sx={{ mt: 1 }}>
                      {capability.description}
                    </Typography>
                    
                    <Typography variant="caption" color="text.secondary" display="block" sx={{ mt: 1 }}>
                      Endpoint: {capability.endpoint}
                    </Typography>
                  </CardContent>
                </Card>
              </Grid>
            ))}
          </Grid>

          <Box mt={4} textAlign="center">
            <Button
              variant="contained"
              onClick={handleAddCapabilities}
              disabled={selectedCapabilities.length === 0}
            >
              Continue with Selected ({selectedCapabilities.length})
            </Button>
            <Button
              variant="outlined"
              sx={{ ml: 2 }}
              onClick={() => setShowCustomForm(true)}
            >
              Add Custom Capability
            </Button>
          </Box>
        </>
      )}

      {/* Custom Capability Form Dialog */}
      {showCustomForm && (
        <Box mt={4} p={3} bgcolor="#f9f9f9" borderRadius={2} boxShadow={2} maxWidth={600} mx="auto">
          <Typography variant="h6" gutterBottom>Add Custom Capability</Typography>
          <Grid container spacing={2}>
            <Grid item xs={12} sm={6}>
              <TextField label="Name" fullWidth value={customForm.name} onChange={e => setCustomForm(f => ({ ...f, name: e.target.value }))} required />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField label="HTTP Method" fullWidth value={customForm.method} onChange={e => setCustomForm(f => ({ ...f, method: e.target.value }))} required />
            </Grid>
            <Grid item xs={12}>
              <TextField label="Endpoint" fullWidth value={customForm.endpoint} onChange={e => setCustomForm(f => ({ ...f, endpoint: e.target.value }))} required />
            </Grid>
            <Grid item xs={12}>
              <TextField label="Description" fullWidth value={customForm.description} onChange={e => setCustomForm(f => ({ ...f, description: e.target.value }))} />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField label="Scope Type" fullWidth value={customForm.scope_type} onChange={e => setCustomForm(f => ({ ...f, scope_type: e.target.value }))} />
            </Grid>
            <Grid item xs={12} sm={6}>
              <TextField label="Required Scope" fullWidth value={customForm.required_scope} onChange={e => setCustomForm(f => ({ ...f, required_scope: e.target.value }))} />
            </Grid>
            <Grid item xs={12}>
              <TextField label="Sample Prompts (comma separated)" fullWidth value={customForm.sample_prompts.join(', ')} onChange={e => setCustomForm(f => ({ ...f, sample_prompts: e.target.value.split(',').map(s => s.trim()) }))} />
            </Grid>
          </Grid>
          <Box mt={2} display="flex" gap={2}>
            <Button variant="contained" onClick={handleAddCustomCapability}>Add</Button>
            <Button variant="text" onClick={() => setShowCustomForm(false)}>Cancel</Button>
          </Box>
        </Box>
      )}

      {/* Add OpenAPI upload button and dialog */}
      <Box mb={2} display="flex" justifyContent="flex-end">
        <Button
          variant="outlined"
          startIcon={<CloudUploadIcon />}
          onClick={() => setShowOpenApiUpload(true)}
        >
          Import OpenAPI/Swagger
        </Button>
      </Box>

      {showOpenApiUpload && (
        <Box mt={2} p={3} bgcolor="#f9f9f9" borderRadius={2} boxShadow={2} maxWidth={600} mx="auto">
          <Typography variant="h6" gutterBottom>Import OpenAPI/Swagger</Typography>
          <input type="file" accept=".json,.yaml,.yml" onChange={handleOpenApiFileChange} />
          <Box mt={2} display="flex" gap={2}>
            <Button
              variant="contained"
              onClick={handleOpenApiUpload}
              disabled={!openApiFile || openApiLoading}
              startIcon={<CloudUploadIcon />}
            >
              {openApiLoading ? 'Uploading...' : 'Upload & Parse'}
            </Button>
            <Button variant="text" onClick={() => setShowOpenApiUpload(false)}>Cancel</Button>
          </Box>
          {openApiCapabilities.length > 0 && (
            <Box mt={2}>
              <Typography variant="subtitle1">Extracted Capabilities:</Typography>
              <ul>
                {openApiCapabilities.map((cap, idx) => (
                  <li key={idx}>{cap.method} {cap.endpoint} - {cap.name}</li>
                ))}
              </ul>
            </Box>
          )}
        </Box>
      )}
    </Container>
  );
};

export default CapabilityBuilder; 