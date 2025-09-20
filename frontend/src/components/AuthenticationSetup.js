import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Container, Typography, Box, Grid, Card, CardContent,
  Button, TextField, FormControl, InputLabel, Select, MenuItem,
  Alert, CircularProgress, useTheme
} from '@mui/material';
import { Security, ArrowBack, ArrowForward } from '@mui/icons-material';
import { useIntegration } from '../context/IntegrationContext';
import toast from 'react-hot-toast';

const AuthenticationSetup = () => {
  const navigate = useNavigate();
  const { integration, updateIntegration, nextStep } = useIntegration();
  const theme = useTheme();

  const [authConfig, setAuthConfig] = useState({
    auth_type: 'bearer',
    api_key: '',
    client_id: '',
    client_secret: '',
    redirect_uri: '',
    scopes: ''
  });

  const [loading, setLoading] = useState(false);

  const handleAuthTypeChange = (event) => {
    setAuthConfig(prev => ({
      ...prev,
      auth_type: event.target.value
    }));
  };

  const handleContinue = () => {
    // Validate based on auth type
    if (authConfig.auth_type === 'bearer' && !authConfig.api_key) {
      toast.error('Please enter your API key');
      return;
    }

    if (authConfig.auth_type === 'oauth2' && (!authConfig.client_id || !authConfig.client_secret)) {
      toast.error('Please enter client ID and client secret');
      return;
    }

    // Update integration with auth config
    updateIntegration({
      ...integration,
      auth: authConfig
    });

    nextStep();
    navigate('/review');
  };

  const renderAuthForm = () => {
    switch (authConfig.auth_type) {
      case 'bearer':
        return (
          <TextField
            fullWidth
            label="API Key / Bearer Token"
            value={authConfig.api_key}
            onChange={(e) => setAuthConfig(prev => ({ ...prev, api_key: e.target.value }))}
            placeholder="Enter your API key or bearer token"
            type="password"
            sx={{ mb: 2 }}
          />
        );

      case 'oauth2':
        return (
          <>
            <TextField
              fullWidth
              label="Client ID"
              value={authConfig.client_id}
              onChange={(e) => setAuthConfig(prev => ({ ...prev, client_id: e.target.value }))}
              placeholder="Enter your OAuth2 client ID"
              sx={{ mb: 2 }}
            />
            <TextField
              fullWidth
              label="Client Secret"
              value={authConfig.client_secret}
              onChange={(e) => setAuthConfig(prev => ({ ...prev, client_secret: e.target.value }))}
              placeholder="Enter your OAuth2 client secret"
              type="password"
              sx={{ mb: 2 }}
            />
            <TextField
              fullWidth
              label="Redirect URI"
              value={authConfig.redirect_uri}
              onChange={(e) => setAuthConfig(prev => ({ ...prev, redirect_uri: e.target.value }))}
              placeholder="https://your-app.com/callback"
              sx={{ mb: 2 }}
            />
            <TextField
              fullWidth
              label="Scopes (Optional)"
              value={authConfig.scopes}
              onChange={(e) => setAuthConfig(prev => ({ ...prev, scopes: e.target.value }))}
              placeholder="read write admin"
              sx={{ mb: 2 }}
            />
          </>
        );

      case 'api_key':
        return (
          <TextField
            fullWidth
            label="API Key"
            value={authConfig.api_key}
            onChange={(e) => setAuthConfig(prev => ({ ...prev, api_key: e.target.value }))}
            placeholder="Enter your API key"
            type="password"
            sx={{ mb: 2 }}
          />
        );

      case 'basic':
        return (
          <>
            <TextField
              fullWidth
              label="Username"
              value={authConfig.username}
              onChange={(e) => setAuthConfig(prev => ({ ...prev, username: e.target.value }))}
              placeholder="Enter your username"
              sx={{ mb: 2 }}
            />
            <TextField
              fullWidth
              label="Password"
              value={authConfig.password}
              onChange={(e) => setAuthConfig(prev => ({ ...prev, password: e.target.value }))}
              placeholder="Enter your password"
              type="password"
              sx={{ mb: 2 }}
            />
          </>
        );

      default:
        return null;
    }
  };

  return (
    <Container maxWidth="md" sx={{ py: 4 }}>
      <Card>
        <CardContent sx={{ p: 4 }}>
          <Box sx={{ display: 'flex', alignItems: 'center', mb: 3 }}>
            <Security sx={{ fontSize: 32, color: 'primary.main', mr: 2 }} />
            <Typography variant="h4" sx={{ fontWeight: 600 }}>
              Authentication Setup
            </Typography>
          </Box>

          <Typography variant="body1" color="text.secondary" sx={{ mb: 4 }}>
            Configure authentication for your {integration?.platform || 'platform'} integration
          </Typography>

          <Grid container spacing={3}>
            <Grid item xs={12}>
              <FormControl fullWidth sx={{ mb: 3 }}>
                <InputLabel>Authentication Type</InputLabel>
                <Select
                  value={authConfig.auth_type}
                  onChange={handleAuthTypeChange}
                  label="Authentication Type"
                >
                  <MenuItem value="bearer">Bearer Token</MenuItem>
                  <MenuItem value="oauth2">OAuth2</MenuItem>
                  <MenuItem value="api_key">API Key</MenuItem>
                  <MenuItem value="basic">Basic Auth</MenuItem>
                </Select>
              </FormControl>
            </Grid>

            <Grid item xs={12}>
              {renderAuthForm()}
            </Grid>
          </Grid>

          <Alert severity="info" sx={{ mt: 3, mb: 3 }}>
            <Typography variant="body2">
              <strong>Note:</strong> Your authentication credentials will be securely stored in the generated agent configuration.
              Make sure to keep your credentials safe and never share them publicly.
            </Typography>
          </Alert>

          <Box sx={{ display: 'flex', gap: 2, mt: 4 }}>
            <Button
              variant="outlined"
              onClick={() => navigate('/universal')}
              startIcon={<ArrowBack />}
            >
              Back
            </Button>
            <Button
              variant="contained"
              onClick={handleContinue}
              endIcon={<ArrowForward />}
              sx={{ ml: 'auto' }}
            >
              Continue to Review
            </Button>
          </Box>
        </CardContent>
      </Card>
    </Container>
  );
};

export default AuthenticationSetup; 