import React, { useState, useCallback } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container, Typography, Box, Grid, Card, CardContent,
  Button, TextField, Alert, CircularProgress, useTheme,
  Chip, List, ListItem, ListItemIcon, ListItemText,
  Dialog, DialogTitle, DialogContent, DialogActions,
  FormControl, InputLabel, Select, MenuItem,
  Accordion, AccordionSummary, AccordionDetails,
  IconButton, Tooltip
} from '@mui/material';
import {
  CheckCircle, Settings, Add, Upload, SmartToy,
  Edit, Delete, Visibility, CloudUpload, Psychology
} from '@mui/icons-material';
import axios from 'axios';
import toast from 'react-hot-toast';
import { useIntegration } from '../context/IntegrationContext';

const UniversalPlatformBuilder = () => {
  const navigate = useNavigate();
  const { updateIntegration, addTool, nextStep } = useIntegration();
  const theme = useTheme();

  // Core states
  const [step, setStep] = useState(1);
  const [platformName, setPlatformName] = useState('');
  const [platformDescription, setPlatformDescription] = useState('');
  const [integrationType, setIntegrationType] = useState(null);
  const [capabilities, setCapabilities] = useState([]);
  const [selectedCapabilities, setSelectedCapabilities] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [integrationTypes, setIntegrationTypes] = useState([]);
  const [customCapabilities, setCustomCapabilities] = useState([]);
  const [openApiCapabilities, setOpenApiCapabilities] = useState([]);
  const [openApiFile, setOpenApiFile] = useState(null);
  const [openApiLoading, setOpenApiLoading] = useState(false);
  const [showOpenApiDialog, setShowOpenApiDialog] = useState(false);
  const [platformAnalysis, setPlatformAnalysis] = useState(null);

  // Custom capability form
  const [showCustomForm, setShowCustomForm] = useState(false);
  const [customForm, setCustomForm] = useState({
    name: '',
    description: '',
    method: 'GET',
    endpoint: '',
    parameters: [],
    sample_prompts: [],
    category: 'general'
  });

  // Step 1: Platform Analysis
  const handlePlatformAnalysis = async () => {
    if (!platformName.trim()) {
      toast.error('Please enter a platform name');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await axios.post('/api/platforms/analyze', {
        platform_name: platformName,
        platform_description: platformDescription,
        openapi_spec: null // Will be added when OpenAPI is uploaded
      });

      if (response.data?.success) {
        setPlatformAnalysis(response.data.analysis);
        setIntegrationTypes(response.data.analysis.integration_types || []);
        setStep(2);
        toast.success('Platform analyzed successfully!');
      } else {
        setError('Failed to analyze platform');
      }
    } catch (error) {
      setError(error.response?.data?.detail || 'Failed to analyze platform');
      toast.error('Failed to analyze platform');
    } finally {
      setLoading(false);
    }
  };

  // Step 2: Integration Type Selection
  const handleIntegrationTypeSelect = async (type) => {
    setIntegrationType(type);
    setLoading(true);

    try {
      const response = await axios.post('/api/platforms/custom/capabilities', {
        platform_name: platformName,
        integration_type: type.name,
        platform_info: platformAnalysis,
        openapi_spec: null
      });

      if (response.data?.success) {
        setCapabilities(response.data.capabilities || []);
        setStep(3);
        toast.success(`Generated ${response.data.capabilities.length} capabilities!`);
      } else {
        setError('Failed to generate capabilities');
      }
    } catch (error) {
      setError(error.response?.data?.detail || 'Failed to generate capabilities');
      toast.error('Failed to generate capabilities');
    } finally {
      setLoading(false);
    }
  };

  // OpenAPI Upload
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
      formData.append('platform_name', platformName);
      formData.append('integration_type', integrationType?.name || 'general');

      const response = await axios.post('/api/openapi/parse', formData, {
        headers: { 'Content-Type': 'multipart/form-data' }
      });

      if (response.data?.success) {
        setOpenApiCapabilities(response.data.capabilities);
        setCapabilities(prev => [...prev, ...response.data.capabilities]);
        toast.success(`Imported ${response.data.capabilities.length} capabilities from OpenAPI!`);
        setShowOpenApiDialog(false);
      } else {
        toast.error('Failed to parse OpenAPI');
      }
    } catch (error) {
      toast.error('Failed to parse OpenAPI');
    } finally {
      setOpenApiLoading(false);
    }
  };

  // Custom Capability Management
  const handleAddCustomCapability = () => {
    if (!customForm.name || !customForm.description) {
      toast.error('Please fill in name and description');
      return;
    }

    const newCapability = {
      ...customForm,
      id: `custom_${Date.now()}`,
      source: 'custom'
    };

    setCustomCapabilities(prev => [...prev, newCapability]);
    setCapabilities(prev => [...prev, newCapability]);
    setCustomForm({
      name: '',
      description: '',
      method: 'GET',
      endpoint: '',
      parameters: [],
      sample_prompts: [],
      category: 'general'
    });
    setShowCustomForm(false);
    toast.success('Custom capability added!');
  };

  const handleCapabilityToggle = (capability) => {
    setSelectedCapabilities(prev => {
      const exists = prev.find(c => c.name === capability.name);
      if (exists) {
        return prev.filter(c => c.name !== capability.name);
      } else {
        return [...prev, capability];
      }
    });
  };

  const handleContinue = () => {
    if (selectedCapabilities.length === 0) {
      toast.error('Please select at least one capability');
      return;
    }

    // Update global integration state
    updateIntegration({
      name: platformName,
      description: platformDescription,
      platform: platformName,
      integration_type: integrationType?.name,
      base_url: platformAnalysis?.base_url,
      auth_methods: platformAnalysis?.auth_methods || ['bearer'],
      tools: selectedCapabilities
    });

    nextStep();
    navigate('/auth-setup');
  };

  const renderStep1 = () => (
    <Card>
      <CardContent>
        <Typography variant="h5" gutterBottom>
          🚀 Universal Platform Builder
        </Typography>
        <Typography variant="body1" color="text.secondary" gutterBottom>
          Build integrations for any API platform using AI analysis
        </Typography>

        <Box sx={{ mt: 3 }}>
          <TextField
            fullWidth
            label="Platform Name"
            value={platformName}
            onChange={(e) => setPlatformName(e.target.value)}
            placeholder="e.g., Zoho Mail, Slack, Notion, Custom API"
            sx={{ mb: 2 }}
          />
          <TextField
            fullWidth
            multiline
            rows={3}
            label="Platform Description (Optional)"
            value={platformDescription}
            onChange={(e) => setPlatformDescription(e.target.value)}
            placeholder="Describe what this platform does..."
            sx={{ mb: 3 }}
          />

          <Button
            variant="contained"
            size="large"
            onClick={handlePlatformAnalysis}
            disabled={loading || !platformName.trim()}
            startIcon={loading ? <CircularProgress size={20} /> : <Psychology />}
            sx={{ mr: 2 }}
          >
            {loading ? 'Analyzing...' : '🤖 Analyze Platform'}
          </Button>

          <Button
            variant="outlined"
            size="large"
            onClick={() => setShowOpenApiDialog(true)}
            startIcon={<CloudUpload />}
          >
            📄 Upload OpenAPI Spec
          </Button>
        </Box>

        {error && (
          <Alert severity="error" sx={{ mt: 2 }}>
            {error}
          </Alert>
        )}
      </CardContent>
    </Card>
  );

  const renderStep2 = () => (
    <Card>
      <CardContent>
        <Typography variant="h5" gutterBottom>
          Choose Integration Type
        </Typography>
        <Typography variant="body1" color="text.secondary" gutterBottom>
          Select how you want to integrate with {platformName}
        </Typography>

        <Grid container spacing={2} sx={{ mt: 2 }}>
          {integrationTypes.map((type) => (
            <Grid item xs={12} md={6} key={type.name}>
              <Card
                variant="outlined"
                sx={{
                  cursor: 'pointer',
                  border: integrationType?.name === type.name ? 2 : 1,
                  borderColor: integrationType?.name === type.name ? 'primary.main' : 'divider',
                  '&:hover': { borderColor: 'primary.main' }
                }}
                onClick={() => handleIntegrationTypeSelect(type)}
              >
                <CardContent>
                  <Typography variant="h6" gutterBottom>
                    {type.title}
                  </Typography>
                  <Typography variant="body2" color="text.secondary" gutterBottom>
                    {type.description}
                  </Typography>
                  {type.use_cases && (
                    <Box sx={{ mt: 1 }}>
                      {type.use_cases.map((useCase, index) => (
                        <Chip
                          key={index}
                          label={useCase}
                          size="small"
                          sx={{ mr: 0.5, mb: 0.5 }}
                        />
                      ))}
                    </Box>
                  )}
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>
      </CardContent>
    </Card>
  );

  const renderStep3 = () => (
    <Card>
      <CardContent>
        <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', mb: 2 }}>
          <Typography variant="h5">
            Configure Capabilities
          </Typography>
          <Box>
            <Button
              variant="outlined"
              size="small"
              onClick={() => setShowOpenApiDialog(true)}
              startIcon={<CloudUpload />}
              sx={{ mr: 1 }}
            >
              Upload OpenAPI
            </Button>
            <Button
              variant="outlined"
              size="small"
              onClick={() => setShowCustomForm(true)}
              startIcon={<Add />}
            >
              Add Custom
            </Button>
          </Box>
        </Box>

        <Typography variant="body2" color="text.secondary" gutterBottom>
          Select the capabilities you want in your integration ({selectedCapabilities.length} selected)
        </Typography>

        <Grid container spacing={2} sx={{ mt: 2 }}>
          {capabilities.map((capability, index) => (
            <Grid item xs={12} md={6} key={index}>
              <Card
                variant="outlined"
                sx={{
                  cursor: 'pointer',
                  border: selectedCapabilities.find(c => c.name === capability.name) ? 2 : 1,
                  borderColor: selectedCapabilities.find(c => c.name === capability.name) ? 'success.main' : 'divider',
                  '&:hover': { borderColor: 'success.main' }
                }}
                onClick={() => handleCapabilityToggle(capability)}
              >
                <CardContent>
                  <Box sx={{ display: 'flex', justifyContent: 'space-between', alignItems: 'flex-start' }}>
                    <Box sx={{ flex: 1 }}>
                      <Typography variant="h6" gutterBottom>
                        {capability.name}
                      </Typography>
                      <Typography variant="body2" color="text.secondary" gutterBottom>
                        {capability.description}
                      </Typography>
                      <Box sx={{ display: 'flex', gap: 1, mb: 1 }}>
                        <Chip label={capability.method} size="small" color="primary" />
                        <Chip label={capability.category || 'general'} size="small" />
                        {capability.source && (
                          <Chip label={capability.source} size="small" variant="outlined" />
                        )}
                      </Box>
                      <Typography variant="caption" color="text.secondary">
                        {capability.endpoint}
                      </Typography>
                    </Box>
                    {selectedCapabilities.find(c => c.name === capability.name) && (
                      <CheckCircle color="success" />
                    )}
                  </Box>
                </CardContent>
              </Card>
            </Grid>
          ))}
        </Grid>

        <Box sx={{ mt: 3, display: 'flex', gap: 2 }}>
          <Button
            variant="contained"
            onClick={handleContinue}
            disabled={selectedCapabilities.length === 0}
            size="large"
          >
            Continue to Authentication ({selectedCapabilities.length} capabilities)
          </Button>
          <Button
            variant="outlined"
            onClick={() => setStep(2)}
          >
            Back
          </Button>
        </Box>
      </CardContent>
    </Card>
  );

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      {step === 1 && renderStep1()}
      {step === 2 && renderStep2()}
      {step === 3 && renderStep3()}

      {/* OpenAPI Upload Dialog */}
      <Dialog open={showOpenApiDialog} onClose={() => setShowOpenApiDialog(false)} maxWidth="sm" fullWidth>
        <DialogTitle>Upload OpenAPI Specification</DialogTitle>
        <DialogContent>
          <Typography variant="body2" color="text.secondary" gutterBottom>
            Upload an OpenAPI/Swagger file to automatically generate capabilities
          </Typography>
          <Box sx={{ mt: 2 }}>
            <input
              accept=".json,.yaml,.yml"
              style={{ display: 'none' }}
              id="openapi-file"
              type="file"
              onChange={handleOpenApiFileChange}
            />
            <label htmlFor="openapi-file">
              <Button
                variant="outlined"
                component="span"
                startIcon={<Upload />}
                fullWidth
              >
                Choose OpenAPI File
              </Button>
            </label>
            {openApiFile && (
              <Typography variant="body2" sx={{ mt: 1 }}>
                Selected: {openApiFile.name}
              </Typography>
            )}
          </Box>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setShowOpenApiDialog(false)}>Cancel</Button>
          <Button
            onClick={handleOpenApiUpload}
            disabled={!openApiFile || openApiLoading}
            variant="contained"
          >
            {openApiLoading ? <CircularProgress size={20} /> : 'Upload'}
          </Button>
        </DialogActions>
      </Dialog>

      {/* Custom Capability Dialog */}
      <Dialog open={showCustomForm} onClose={() => setShowCustomForm(false)} maxWidth="md" fullWidth>
        <DialogTitle>Add Custom Capability</DialogTitle>
        <DialogContent>
          <Grid container spacing={2} sx={{ mt: 1 }}>
            <Grid item xs={12} md={6}>
              <TextField
                fullWidth
                label="Name"
                value={customForm.name}
                onChange={(e) => setCustomForm(prev => ({ ...prev, name: e.target.value }))}
                placeholder="e.g., send_message"
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <FormControl fullWidth>
                <InputLabel>Method</InputLabel>
                <Select
                  value={customForm.method}
                  onChange={(e) => setCustomForm(prev => ({ ...prev, method: e.target.value }))}
                >
                  <MenuItem value="GET">GET</MenuItem>
                  <MenuItem value="POST">POST</MenuItem>
                  <MenuItem value="PUT">PUT</MenuItem>
                  <MenuItem value="DELETE">DELETE</MenuItem>
                  <MenuItem value="PATCH">PATCH</MenuItem>
                </Select>
              </FormControl>
            </Grid>
            <Grid item xs={12}>
              <TextField
                fullWidth
                label="Description"
                value={customForm.description}
                onChange={(e) => setCustomForm(prev => ({ ...prev, description: e.target.value }))}
                multiline
                rows={2}
                placeholder="What does this capability do?"
              />
            </Grid>
            <Grid item xs={12}>
              <TextField
                fullWidth
                label="Endpoint"
                value={customForm.endpoint}
                onChange={(e) => setCustomForm(prev => ({ ...prev, endpoint: e.target.value }))}
                placeholder="e.g., /api/messages"
              />
            </Grid>
            <Grid item xs={12} md={6}>
              <FormControl fullWidth>
                <InputLabel>Category</InputLabel>
                <Select
                  value={customForm.category}
                  onChange={(e) => setCustomForm(prev => ({ ...prev, category: e.target.value }))}
                >
                  <MenuItem value="general">General</MenuItem>
                  <MenuItem value="messaging">Messaging</MenuItem>
                  <MenuItem value="data">Data</MenuItem>
                  <MenuItem value="files">Files</MenuItem>
                  <MenuItem value="users">Users</MenuItem>
                  <MenuItem value="channels">Channels</MenuItem>
                </Select>
              </FormControl>
            </Grid>
          </Grid>
        </DialogContent>
        <DialogActions>
          <Button onClick={() => setShowCustomForm(false)}>Cancel</Button>
          <Button onClick={handleAddCustomCapability} variant="contained">
            Add Capability
          </Button>
        </DialogActions>
      </Dialog>
    </Container>
  );
};

export default UniversalPlatformBuilder; 