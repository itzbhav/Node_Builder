import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import {
  Container,
  Typography,
  Box,
  Grid,
  Card,
  CardContent,
  TextField,
  Button,
  Paper,
  Chip,
  Alert,
  List,
  ListItem,
  ListItemText,
  Divider,
  IconButton,
  CircularProgress,
  Accordion,
  AccordionSummary,
  AccordionDetails,
  useTheme,
  alpha
} from '@mui/material';
import {
  Send,
  ArrowBack,
  Psychology,
  Api,
  CheckCircle,
  Error,
  ContentCopy,
  Refresh,
  ExpandMore,
  PlayArrow,
  Settings,
  Help
} from '@mui/icons-material';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import { tomorrow } from 'react-syntax-highlighter/dist/esm/styles/prism';
import axios from 'axios';
import toast from 'react-hot-toast';

function IntentTester() {
  const theme = useTheme();
  const navigate = useNavigate();
  const { agentId } = useParams();
  
  const [agent, setAgent] = useState(null);
  const [loading, setLoading] = useState(true);
  const [testing, setTesting] = useState(false);
  const [prompt, setPrompt] = useState('');
  const [testHistory, setTestHistory] = useState([]);
  const [suggestions, setSuggestions] = useState([]);

  useEffect(() => {
    if (agentId) {
      fetchAgentDetails();
    } else {
      navigate('/dashboard');
    }
  }, [agentId]);

  const fetchAgentDetails = async () => {
    try {
      const response = await axios.get(`/api/agents/${agentId}/preview`);
      setAgent(response.data);
      
      // Generate suggestions from sample prompts
      const allPrompts = [];
      response.data.samples?.tools?.forEach(tool => {
        if (tool.sample_prompts) {
          allPrompts.push(...tool.sample_prompts);
        }
      });
      setSuggestions(allPrompts.slice(0, 5)); // Take first 5 suggestions
      
    } catch (error) {
      console.error('Error fetching agent details:', error);
      toast.error('Failed to load agent details');
      navigate('/dashboard');
    } finally {
      setLoading(false);
    }
  };

  const handleTest = async () => {
    if (!prompt.trim()) {
      toast.error('Please enter a prompt to test');
      return;
    }

    setTesting(true);
    const testId = Date.now();
    
    // Add to history immediately with pending status
    const testItem = {
      id: testId,
      input: prompt,
      timestamp: new Date().toLocaleTimeString(),
      status: 'testing',
      result: null
    };
    setTestHistory(prev => [testItem, ...prev]);

    try {
      const response = await axios.post(`/api/agents/${agentId}/test`, {
        prompt: prompt
      });

      // Update the test item with results
      setTestHistory(prev => 
        prev.map(item => 
          item.id === testId 
            ? { 
                ...item, 
                status: 'success',
                result: response.data 
              }
            : item
        )
      );

      setPrompt(''); // Clear input after successful test
      
    } catch (error) {
      console.error('Test failed:', error);
      
      // Update the test item with error
      setTestHistory(prev => 
        prev.map(item => 
          item.id === testId 
            ? { 
                ...item, 
                status: 'error',
                error: error.response?.data?.detail || error.message 
              }
            : item
        )
      );
      
      toast.error(`Test failed: ${error.response?.data?.detail || error.message}`);
    } finally {
      setTesting(false);
    }
  };

  const handleSuggestionClick = (suggestion) => {
    setPrompt(suggestion);
  };

  const copyToClipboard = (text) => {
    navigator.clipboard.writeText(text);
    toast.success('Copied to clipboard!');
  };

  const clearHistory = () => {
    setTestHistory([]);
    toast.success('Test history cleared');
  };

  if (loading) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Box display="flex" justifyContent="center" alignItems="center" minHeight="60vh">
          <CircularProgress size={60} />
        </Box>
      </Container>
    );
  }

  if (!agent) {
    return (
      <Container maxWidth="lg" sx={{ py: 4 }}>
        <Alert severity="error">Agent not found</Alert>
      </Container>
    );
  }

  return (
    <Container maxWidth="lg" sx={{ py: 4 }}>
      {/* Header */}
      <Box mb={4}>
        <Button
          startIcon={<ArrowBack />}
          onClick={() => navigate('/dashboard')}
          sx={{ mb: 2 }}
        >
          Back to Dashboard
        </Button>
        
        <Typography variant="h3" gutterBottom>
          Intent Tester
        </Typography>
        <Typography variant="h6" color="text.secondary">
          Test your agent's natural language understanding
        </Typography>
      </Box>

      <Grid container spacing={4}>
        {/* Left Column - Testing Interface */}
        <Grid item xs={12} md={8}>
          {/* Test Input */}
          <Card sx={{ mb: 3 }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                <Psychology sx={{ mr: 1, verticalAlign: 'middle' }} />
                Test Your Agent
              </Typography>
              
              <Box display="flex" gap={2} mb={2}>
                <TextField
                  fullWidth
                  multiline
                  rows={3}
                  placeholder="Enter a natural language command..."
                  value={prompt}
                  onChange={(e) => setPrompt(e.target.value)}
                  onKeyPress={(e) => {
                    if (e.key === 'Enter' && !e.shiftKey) {
                      e.preventDefault();
                      handleTest();
                    }
                  }}
                  variant="outlined"
                />
                <Button
                  variant="contained"
                  startIcon={testing ? <CircularProgress size={20} /> : <Send />}
                  onClick={handleTest}
                  disabled={testing || !prompt.trim()}
                  sx={{ minWidth: 120, height: 'fit-content' }}
                >
                  {testing ? 'Testing...' : 'Test'}
                </Button>
              </Box>

              {/* Suggestions */}
              {suggestions.length > 0 && (
                <Box>
                  <Typography variant="subtitle2" gutterBottom>
                    Quick suggestions:
                  </Typography>
                  <Box display="flex" flexWrap="wrap" gap={1}>
                    {suggestions.map((suggestion, index) => (
                      <Chip
                        key={index}
                        label={suggestion}
                        onClick={() => handleSuggestionClick(suggestion)}
                        variant="outlined"
                        size="small"
                        sx={{ cursor: 'pointer' }}
                      />
                    ))}
                  </Box>
                </Box>
              )}
            </CardContent>
          </Card>

          {/* Test Results */}
          <Card>
            <CardContent>
              <Box display="flex" justifyContent="space-between" alignItems="center" mb={2}>
                <Typography variant="h6">
                  Test Results ({testHistory.length})
                </Typography>
                {testHistory.length > 0 && (
                  <Button
                    size="small"
                    startIcon={<Refresh />}
                    onClick={clearHistory}
                  >
                    Clear History
                  </Button>
                )}
              </Box>

              {testHistory.length === 0 ? (
                <Box textAlign="center" py={4}>
                  <Typography variant="body1" color="text.secondary" gutterBottom>
                    No tests run yet
                  </Typography>
                  <Typography variant="body2" color="text.secondary">
                    Enter a prompt above to test your agent's understanding
                  </Typography>
                </Box>
              ) : (
                <List>
                  {testHistory.map((test, index) => (
                    <React.Fragment key={test.id}>
                      <ListItem sx={{ px: 0, flexDirection: 'column', alignItems: 'stretch' }}>
                        {/* Input */}
                        <Box mb={2} width="100%">
                          <Box display="flex" justifyContent="space-between" alignItems="center" mb={1}>
                            <Typography variant="subtitle2" color="text.secondary">
                              Input - {test.timestamp}
                            </Typography>
                            <IconButton
                              size="small"
                              onClick={() => copyToClipboard(test.input)}
                            >
                              <ContentCopy fontSize="small" />
                            </IconButton>
                          </Box>
                          <Paper sx={{ p: 2, bgcolor: 'grey.50' }}>
                            <Typography variant="body1">
                              "{test.input}"
                            </Typography>
                          </Paper>
                        </Box>

                        {/* Result */}
                        <Box width="100%">
                          {test.status === 'testing' && (
                            <Box display="flex" alignItems="center" gap={2} p={2}>
                              <CircularProgress size={20} />
                              <Typography variant="body2" color="text.secondary">
                                Processing...
                              </Typography>
                            </Box>
                          )}

                          {test.status === 'error' && (
                            <Alert severity="error" sx={{ mb: 2 }}>
                              <Typography variant="body2">
                                {test.error}
                              </Typography>
                            </Alert>
                          )}

                          {test.status === 'success' && test.result && (
                            <Box>
                              <Box display="flex" alignItems="center" gap={1} mb={2}>
                                <CheckCircle color="success" fontSize="small" />
                                <Typography variant="subtitle2" color="success.main">
                                  Intent Resolved
                                </Typography>
                                <Chip 
                                  label={`${Math.round(test.result.confidence * 100)}% confidence`}
                                  size="small"
                                  color={test.result.confidence > 0.7 ? "success" : test.result.confidence > 0.4 ? "warning" : "error"}
                                />
                              </Box>

                              <Grid container spacing={2}>
                                <Grid item xs={12} md={6}>
                                  <Typography variant="subtitle2" gutterBottom>
                                    Resolved Tool:
                                  </Typography>
                                  <Paper sx={{ p: 2, bgcolor: alpha(theme.palette.success.main, 0.1) }}>
                                    <Typography variant="h6" color="success.main">
                                      {test.result.resolved_tool || 'None'}
                                    </Typography>
                                  </Paper>
                                </Grid>

                                {Object.keys(test.result.parameters || {}).length > 0 && (
                                  <Grid item xs={12} md={6}>
                                    <Typography variant="subtitle2" gutterBottom>
                                      Extracted Parameters:
                                    </Typography>
                                    <Paper sx={{ p: 2, bgcolor: 'grey.50' }}>
                                      <SyntaxHighlighter
                                        language="json"
                                        style={tomorrow}
                                        customStyle={{
                                          margin: 0,
                                          fontSize: '0.8rem',
                                          background: 'transparent'
                                        }}
                                      >
                                        {JSON.stringify(test.result.parameters, null, 2)}
                                      </SyntaxHighlighter>
                                    </Paper>
                                  </Grid>
                                )}
                              </Grid>

                              {test.result.explanation && (
                                <Box mt={2}>
                                  <Typography variant="subtitle2" gutterBottom>
                                    Explanation:
                                  </Typography>
                                  <Typography variant="body2" color="text.secondary">
                                    {test.result.explanation}
                                  </Typography>
                                </Box>
                              )}
                            </Box>
                          )}
                        </Box>
                      </ListItem>
                      {index < testHistory.length - 1 && <Divider />}
                    </React.Fragment>
                  ))}
                </List>
              )}
            </CardContent>
          </Card>
        </Grid>

        {/* Right Column - Agent Info */}
        <Grid item xs={12} md={4}>
          {/* Agent Overview */}
          <Card sx={{ mb: 3 }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                Agent Overview
              </Typography>
              
              <Box mb={2}>
                <Typography variant="subtitle2" color="text.secondary">
                  Files Generated:
                </Typography>
                <Typography variant="h4" color="primary.main">
                  {agent.structure?.length || 0}
                </Typography>
              </Box>

              <Divider sx={{ my: 2 }} />

              <Typography variant="subtitle2" gutterBottom>
                Generated Files:
              </Typography>
              <List dense>
                {agent.structure?.map((fileName) => (
                  <ListItem key={fileName} sx={{ py: 0.5, px: 0 }}>
                    <ListItemText 
                      primary={fileName}
                      primaryTypographyProps={{ variant: 'body2' }}
                    />
                  </ListItem>
                ))}
              </List>
            </CardContent>
          </Card>

          {/* Available Tools */}
          <Card sx={{ mb: 3 }}>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                <Api sx={{ mr: 1, verticalAlign: 'middle' }} />
                Available Tools
              </Typography>

              {agent.samples?.tools?.map((tool, index) => (
                <Accordion key={index} elevation={0}>
                  <AccordionSummary expandIcon={<ExpandMore />}>
                    <Box>
                      <Typography variant="subtitle1">{tool.name}</Typography>
                      <Chip label={tool.method} size="small" sx={{ mt: 0.5 }} />
                    </Box>
                  </AccordionSummary>
                  <AccordionDetails>
                    <Typography variant="body2" color="text.secondary" gutterBottom>
                      {tool.description}
                    </Typography>
                    
                    {tool.sample_prompts?.length > 0 && (
                      <Box mt={2}>
                        <Typography variant="subtitle2" gutterBottom>
                          Sample Prompts:
                        </Typography>
                        {tool.sample_prompts.map((prompt, promptIndex) => (
                          <Chip
                            key={promptIndex}
                            label={prompt}
                            size="small"
                            variant="outlined"
                            onClick={() => handleSuggestionClick(prompt)}
                            sx={{ 
                              mb: 1, 
                              mr: 1, 
                              cursor: 'pointer',
                              fontSize: '0.75rem'
                            }}
                          />
                        ))}
                      </Box>
                    )}
                  </AccordionDetails>
                </Accordion>
              ))}
            </CardContent>
          </Card>

          {/* Testing Tips */}
          <Card>
            <CardContent>
              <Typography variant="h6" gutterBottom>
                <Help sx={{ mr: 1, verticalAlign: 'middle' }} />
                Testing Tips
              </Typography>
              
              <List dense>
                <ListItem sx={{ px: 0 }}>
                  <ListItemText
                    primary="Use natural language"
                    secondary="Write commands as you would speak them"
                  />
                </ListItem>
                <ListItem sx={{ px: 0 }}>
                  <ListItemText
                    primary="Be specific"
                    secondary="Include relevant details like names, IDs, or values"
                  />
                </ListItem>
                <ListItem sx={{ px: 0 }}>
                  <ListItemText
                    primary="Try variations"
                    secondary="Test different ways of expressing the same intent"
                  />
                </ListItem>
                <ListItem sx={{ px: 0 }}>
                  <ListItemText
                    primary="Check confidence"
                    secondary="Higher confidence means better intent matching"
                  />
                </ListItem>
              </List>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
    </Container>
  );
}

export default IntentTester; 