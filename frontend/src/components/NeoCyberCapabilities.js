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
  Checkbox,
  FormControlLabel,
  Paper,
  Alert,
  CircularProgress,
  Dialog,
  DialogTitle,
  DialogContent,
  DialogActions,
  TextField,
  Select,
  MenuItem,
  FormControl,
  InputLabel,
  Chip,
  IconButton,
  Tooltip
} from '@mui/material';
import { 
  ArrowBack, 
  CheckCircle, 
  Send,
  Add,
  Close,
  Search,
  Code,
  Analytics,
  Download,
  SelectAll,
  Clear,
  BugReport
} from '@mui/icons-material';
import axios from 'axios';

const NeoCyberCapabilities = () => {
  const navigate = useNavigate();
  const [selectedCapabilities, setSelectedCapabilities] = useState([]);
  const [capabilities, setCapabilities] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [showCustomDialog, setShowCustomDialog] = useState(false);
  const [customCapability, setCustomCapability] = useState({
    id: '',
    name: '',
    description: '',
    category: 'custom'
  });

  const categories = [
    { value: 'user_management', label: '👥 User Management', color: '#8e44f3' },
    { value: 'file_operations', label: '📁 File Operations', color: '#3498db' },
    { value: 'communication', label: '💬 Communication', color: '#2ecc71' },
    { value: 'create_operations', label: '➕ Create Operations', color: '#e74c3c' },
    { value: 'read_operations', label: '📖 Read Operations', color: '#f39c12' },
    { value: 'update_operations', label: '✏️ Update Operations', color: '#9b59b6' },
    { value: 'delete_operations', label: '🗑️ Delete Operations', color: '#e67e22' },
    { value: 'search_operations', label: '🔍 Search Operations', color: '#1abc9c' },
    { value: 'webhooks', label: '🔗 Webhooks', color: '#34495e' },
    { value: 'authentication', label: '🔐 Authentication', color: '#95a5a6' },
    { value: 'general', label: '⚙️ General', color: '#7f8c8d' },
    { value: 'custom_section', label: '➕ Custom Capabilities', color: '#e74c3c' }
  ];

  useEffect(() => {
    // Clear any old cached data first
    console.log('🧹 Clearing old capability cache...');
    
    loadCapabilities();
  }, []);

  const loadCapabilities = async () => {
    try {
      setLoading(true);
      setError('');
      console.log('🔄 Starting to load capabilities...');
      
      // Get stored analysis results
      const analysisData = localStorage.getItem('platformAnalysis');
      const integrationId = localStorage.getItem('integrationId');
      
      if (analysisData) {
        const analysis = JSON.parse(analysisData);
        
        console.log('🔍 Loading capabilities for:', analysis.platform);
        console.log('🔍 Platform name from analysis:', analysis.platform);
        console.log('🔍 Platform name from localStorage:', localStorage.getItem('platformName'));
        console.log('🔍 Success status:', analysis.success);
        console.log('🔍 Capabilities count:', analysis.total_capabilities);
        console.log('🔍 Discovery method:', analysis.discovery_method);
        console.log('🔍 Full analysis data:', analysis);
        console.log('🔍 Raw capabilities array length:', analysis.capabilities ? analysis.capabilities.length : 'undefined');
        console.log('🔍 Raw capabilities array:', analysis.capabilities);
        
        // Check if analysis was successful and has capabilities
        console.log('🔍 Analysis success:', analysis.success);
        console.log('🔍 Capabilities count:', analysis.capabilities ? analysis.capabilities.length : 0);
        console.log('🔍 Total capabilities:', analysis.total_capabilities);
        
        if (analysis.success && analysis.capabilities && analysis.capabilities.length > 0) {
          const discoveredCapabilities = analysis.capabilities;
          console.log(`✅ Discovered ${discoveredCapabilities.length} capabilities from analysis data`);
          
          // Map backend capabilities to frontend format
          const mappedCapabilities = discoveredCapabilities.map((cap, index) => {
            // Use the ID from backend if available
            const uniqueId = cap.id || cap.operation || `capability_${index}`;
            
            // Handle both 'endpoint' and 'path' fields from backend
            const endpoint = cap.endpoint || cap.path || '';
            
            return {
              id: uniqueId,
              name: cap.name || cap.display_name || `${cap.method || 'GET'} ${endpoint || 'unknown'}`,
              description: cap.description || `API endpoint: ${endpoint}`,
              category: cap.category || 'general',
              method: cap.method || 'GET',
              endpoint: endpoint,
              path: endpoint,  // Include both for compatibility
              parameters: cap.parameters || [],
              valid: cap.valid !== false
            };
          });
          
          console.log('🔍 Mapped capabilities sample:', mappedCapabilities.slice(0, 3));
          
          // Add custom capabilities section
          const allCapabilities = [
            ...mappedCapabilities,
            // Add a "Custom Capabilities" section
            {
              id: 'custom_section_header',
              name: 'Custom Capabilities',
              description: 'Add your own custom API capabilities',
              category: 'custom_section',
              method: 'CUSTOM',
              endpoint: '/custom',
              isHeader: true
            }
          ];
          
          setCapabilities(allCapabilities);
          
          // Auto-select some initial capabilities
          const initialSelection = mappedCapabilities
            .filter(cap => ['communication', 'user_management', 'development', 'authentication'].includes(cap.category))
            .slice(0, 5)
            .map(cap => cap.id);
          
          setSelectedCapabilities(initialSelection);
          console.log('✅ Successfully loaded capabilities from analysis data');
        } else {
          // Fallback: try to get capabilities from API discovery system
          console.log('⚠️ Analysis data incomplete or no capabilities found, trying API discovery');
          console.log('⚠️ Analysis success:', analysis.success);
          console.log('⚠️ Capabilities count:', analysis.capabilities ? analysis.capabilities.length : 0);
          console.log('⚠️ Total capabilities from analysis:', analysis.total_capabilities);
          
          // If we have total_capabilities but no capabilities array, try to get them from API
          if (analysis.success && analysis.total_capabilities > 0) {
            console.log('⚠️ Analysis was successful but capabilities array is empty, trying API discovery');
          }
          
          // Get the actual platform name from analysis data or localStorage
          const platformName = analysis.platform || analysis.platform_name || localStorage.getItem('platformName') || 'github';
          console.log(`🔍 Trying API discovery for platform: ${platformName}`);
          
          try {
            const response = await axios.get(`http://localhost:8000/api/discover/${platformName}`);

            if (response.data.capabilities && response.data.capabilities.length > 0) {
              const discoveredCapabilities = response.data.capabilities;
              console.log(`✅ Discovered ${discoveredCapabilities.length} capabilities from API`);
              
              // Map backend capabilities to frontend format
              const mappedCapabilities = discoveredCapabilities.map((cap, index) => {
                // Use the ID from backend if available
                const uniqueId = cap.id || cap.operation || `capability_${index}_${Date.now()}`;
                
                // Handle both 'endpoint' and 'path' fields from backend
                const endpoint = cap.endpoint || cap.path || '';
                
                return {
                  id: uniqueId,
                  name: cap.name || cap.display_name || `${cap.method || 'GET'} ${endpoint || 'unknown'}`,
                  description: cap.description || `API endpoint: ${endpoint}`,
                  category: cap.category || 'general',
                  method: cap.method || 'GET',
                  endpoint: endpoint,
                  path: endpoint,  // Include both for compatibility
                  parameters: cap.parameters || [],
                  valid: cap.valid !== false
                };
              });
              
              // Add custom capabilities section
              const allCapabilities = [
                ...mappedCapabilities,
                // Add a "Custom Capabilities" section
                {
                  id: 'custom_section_header',
                  name: 'Custom Capabilities',
                  description: 'Add your own custom API capabilities',
                  category: 'custom_section',
                  method: 'CUSTOM',
                  endpoint: '/custom',
                  isHeader: true
                }
              ];
              
              setCapabilities(allCapabilities);
              
              // Auto-select some initial capabilities
              const initialSelection = mappedCapabilities
                .filter(cap => ['communication', 'user_management'].includes(cap.category))
                .slice(0, 3)
                .map(cap => cap.id);
              
              setSelectedCapabilities(initialSelection);
              console.log('✅ Successfully loaded capabilities from API discovery');
            } else {
              throw new Error('No capabilities found in response');
            }
          } catch (apiError) {
            console.error('❌ API discovery failed:', apiError);
            const errorDetail = apiError.response?.data?.detail || apiError.message;
            console.error('❌ Error details:', errorDetail);
            throw new Error(`API discovery failed for platform "${platformName}": ${errorDetail}`);
          }
        }
      } else {
        // Fallback to default capabilities if no analysis data
        console.log('⚠️ No analysis data found, using fallback capabilities');
        const fallbackCapabilities = [
          {
            id: 'send_message',
            name: 'POST Send Message',
            description: 'Send a message to a channel',
            category: 'communication',
            method: 'POST',
            endpoint: '/api/chat.postMessage'
          },
          {
            id: 'list_users',
            name: 'GET List Users',
            description: 'Get list of all users',
            category: 'user_management',
            method: 'GET',
            endpoint: '/api/users.list'
          },
          {
            id: 'upload_file',
            name: 'POST Upload File',
            description: 'Upload a file to the platform',
            category: 'file_operations',
            method: 'POST',
            endpoint: '/api/files.upload'
          }
        ];
        
        setCapabilities([
          ...fallbackCapabilities,
          {
            id: 'custom_section_header',
            name: 'Custom Capabilities',
            description: 'Add your own custom API capabilities',
            category: 'custom_section',
            method: 'CUSTOM',
            endpoint: '/custom',
            isHeader: true
          }
        ]);
        
        setSelectedCapabilities(['send_message', 'list_users']);
      }
      
      setLoading(false);
      console.log('✅ Capabilities loading completed');
    } catch (error) {
      console.error('❌ Error loading capabilities:', error);
      
      // Show specific error message
      const errorMessage = error.message || 'Failed to load capabilities';
      setError(`▲ ${errorMessage}. Using fallback data.`);
      
      // Set fallback capabilities
      const fallbackCapabilities = [
        {
          id: 'send_message',
          name: 'POST Send Message',
          description: 'Send a message to a channel',
          category: 'communication',
          method: 'POST',
          endpoint: '/api/chat.postMessage'
        },
        {
          id: 'list_users',
          name: 'GET List Users',
          description: 'Get list of all users',
          category: 'user_management',
          method: 'GET',
          endpoint: '/api/users.list'
        }
      ];
      
      setCapabilities([
        ...fallbackCapabilities,
        {
          id: 'custom_section_header',
          name: 'Custom Capabilities',
          description: 'Add your own custom API capabilities',
          category: 'custom_section',
          method: 'CUSTOM',
          endpoint: '/custom',
          isHeader: true
        }
      ]);
      
      setSelectedCapabilities(['send_message', 'list_users']);
    } finally {
      setLoading(false);
    }
  };

  const handleCapabilityToggle = (capabilityId) => {
    setSelectedCapabilities(prev => {
      // Only toggle the specific capability, not multiple
      if (prev.includes(capabilityId)) {
        return prev.filter(id => id !== capabilityId);
      } else {
        return [...prev, capabilityId];
      }
    });
  };

  const handleSelectAll = () => {
    const allCapabilityIds = capabilities
      .filter(cap => !cap.isHeader && cap.id !== 'custom_section_header')
      .map(cap => cap.id);
    setSelectedCapabilities(allCapabilityIds);
  };

  const handleClearAll = () => {
    setSelectedCapabilities([]);
  };

  const handleDownloadAllCapabilities = async () => {
    try {
      // Get stored analysis results
      const analysisData = localStorage.getItem('platformAnalysis');
      
      if (!analysisData) {
        alert('No platform analysis data found. Please analyze a platform first.');
        return;
      }
      
      const analysis = JSON.parse(analysisData);
      
      // Use the capabilities from the analysis data
      const allCapabilities = analysis.capabilities || [];
      const platformName = analysis.platform || analysis.platform_name || 'notion';
      
      if (allCapabilities.length === 0) {
        alert('No capabilities found. Please analyze a platform first.');
        return;
      }
      
      console.log('🔧 Generating complete agent with all capabilities:', { platformName, capabilitiesCount: allCapabilities.length });
      
      // Create the integration request with full capability objects
      const integrationRequest = {
        platform_name: platformName,
        selected_capabilities: allCapabilities
      };
      
      // Generate the agent using the correct endpoint
      const generateResponse = await axios.post('http://localhost:8000/api/generate/agent-builder', integrationRequest);
      
      if (!generateResponse.data.success) {
        alert('Failed to generate agent: ' + (generateResponse.data.error || 'Unknown error'));
        return;
      }
      
      // Get the generated files from the response
      const agentPackage = generateResponse.data.agent_builder_package;
      const files = agentPackage.files;
      
      console.log('✅ Complete agent generation successful, creating ZIP...');
      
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
      link.download = `${platformName.toLowerCase().replace(/\s+/g, '_')}_complete_agent.zip`;
      document.body.appendChild(link);
      link.click();
      document.body.removeChild(link);
      window.URL.revokeObjectURL(url);
      
      console.log('✅ Complete agent download completed');
      alert(`Complete agent with ${capabilities.length} capabilities generated and downloaded successfully!`);
      
    } catch (error) {
      console.error('Error downloading complete agent:', error);
      alert('Failed to generate complete agent. Please try again.');
    }
  };

  const handleAddCustomCapability = () => {
    if (customCapability.id && customCapability.name && customCapability.description) {
      const newCapability = {
        ...customCapability,
        id: customCapability.id.toLowerCase().replace(/\s+/g, '_'),
        method: 'POST', // Default method
        endpoint: `/api/${customCapability.id.toLowerCase().replace(/\s+/g, '_')}`,
        parameters: []
      };
      
      setCapabilities(prev => [...prev, newCapability]);
      setSelectedCapabilities(prev => [...prev, newCapability.id]);
      setCustomCapability({ id: '', name: '', description: '', category: 'custom' });
      setShowCustomDialog(false);
    }
  };

  const handleContinue = () => {
    if (selectedCapabilities.length === 0) {
      alert('Please select at least one capability');
      return;
    }
    
    // Store selected capabilities
    localStorage.setItem('selectedCapabilities', JSON.stringify(selectedCapabilities));
    navigate('/review');
  };

  const handleTestCapabilities = async () => {
    try {
      if (selectedCapabilities.length === 0) {
        alert('Please select capabilities to test');
        return;
      }
      
      // Get stored analysis results
      const analysisData = localStorage.getItem('platformAnalysis');
      if (!analysisData) {
        alert('No platform analysis data found. Please analyze a platform first.');
        return;
      }
      
      const analysis = JSON.parse(analysisData);
      
      // Test selected capabilities
      const response = await axios.post(`http://localhost:8000/api/capabilities/test`, {
        platform_name: analysis.platform_name,
        capabilities: selectedCapabilities
      });
      
      if (response.data.success) {
        const results = response.data.results;
        const validCount = results.filter(r => r.test_result.is_valid).length;
        const totalCount = results.length;
        
        let message = `Test Results:\n\n`;
        results.forEach(result => {
          const status = result.test_result.is_valid ? '✅ VALID' : '❌ INVALID';
          message += `${result.capability_name}\n`;
          message += `  Endpoint: ${result.method} ${result.endpoint}\n`;
          message += `  Status: ${status}\n`;
          if (result.test_result.http_status) {
            message += `  HTTP Status: ${result.test_result.http_status}\n`;
          }
          if (result.test_result.error) {
            message += `  Error: ${result.test_result.error}\n`;
          }
          message += '\n';
        });
        
        message += `\nSummary: ${validCount}/${totalCount} capabilities are valid`;
        
        alert(message);
      } else {
        alert('Failed to test capabilities');
      }
      
    } catch (error) {
      console.error('Error testing capabilities:', error);
      alert('Failed to test capabilities. Please try again.');
    }
  };

  const getCapabilitiesByCategory = () => {
    const grouped = {};
    capabilities.forEach(cap => {
      const category = cap.category || 'general';
      if (!grouped[category]) {
        grouped[category] = [];
      }
      grouped[category].push(cap);
    });
    return grouped;
  };

  const getCategoryInfo = (category) => {
    return categories.find(c => c.value === category) || { label: category, color: '#7f8c8d' };
  };

  const selectedCount = selectedCapabilities.length;
  const totalCount = capabilities.filter(cap => !cap.isHeader && cap.id !== 'custom_section_header').length;
  
  // Debug logging
  console.log('🔍 Current state:', {
    capabilitiesCount: capabilities.length,
    totalCount,
    selectedCount,
    capabilities: capabilities.slice(0, 3), // Show first 3 for debugging
    allCapabilities: capabilities.map(cap => ({ id: cap.id, name: cap.name, category: cap.category }))
  });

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
            onClick={() => navigate('/processing')}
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
            Select Capabilities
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
            Choose the capabilities you want to include in your integration
          </Typography>

          {/* Selection Summary */}
          <Box sx={{ display: 'flex', alignItems: 'center', gap: 2, mb: 4 }}>
            <Chip 
              label={`${selectedCount} of ${totalCount} selected`}
              color="primary"
              variant="outlined"
              sx={{ fontWeight: 600 }}
            />
            <Button
              variant="outlined"
              size="small"
              startIcon={<SelectAll />}
              onClick={handleSelectAll}
              sx={{ borderColor: '#2ecc71', color: '#2ecc71' }}
            >
              Select All
            </Button>
            <Button
              variant="outlined"
              size="small"
              startIcon={<Clear />}
              onClick={handleClearAll}
              sx={{ borderColor: '#e74c3c', color: '#e74c3c' }}
            >
              Clear All
            </Button>
          </Box>

          {/* Action Buttons */}
          <Box sx={{ display: 'flex', gap: 2, mb: 4 }}>
            <Button
              variant="outlined"
              startIcon={<Add />}
              onClick={() => setShowCustomDialog(true)}
              sx={{
                borderColor: 'primary.main',
                color: 'primary.main',
                '&:hover': {
                  borderColor: 'primary.light',
                  backgroundColor: 'rgba(142, 68, 243, 0.1)',
                },
              }}
            >
              Add Custom Capability
            </Button>
            
            <Tooltip title="Generate and download complete agent with ALL capabilities">
              <Button
                variant="outlined"
                startIcon={<Download />}
                onClick={handleDownloadAllCapabilities}
                sx={{
                  borderColor: '#3498db',
                  color: '#3498db',
                  '&:hover': {
                    borderColor: '#2980b9',
                    backgroundColor: 'rgba(52, 152, 219, 0.1)',
                  },
                }}
              >
                Download Complete Agent
              </Button>
            </Tooltip>

            <Tooltip title="Test selected capabilities against the platform">
              <Button
                variant="outlined"
                startIcon={<BugReport />}
                onClick={handleTestCapabilities}
                sx={{
                  borderColor: '#e74c3c',
                  color: '#e74c3c',
                  '&:hover': {
                    borderColor: '#c0392b',
                    backgroundColor: 'rgba(231, 76, 60, 0.1)',
                  },
                }}
              >
                Test Capabilities
              </Button>
            </Tooltip>
          </Box>

          {/* Error Alert */}
          {error && (
            <Alert severity="warning" sx={{ mb: 3, background: 'rgba(255, 193, 7, 0.1)' }}>
              {error}
            </Alert>
          )}

          {/* Custom Capability Explanation */}
          <Box sx={{ textAlign: 'center', mb: 4 }}>
            <Typography variant="body2" sx={{ color: 'text.secondary', maxWidth: 600, mx: 'auto' }}>
              <strong>What are Custom Capabilities?</strong> If the platform doesn't have a specific API endpoint you need, 
              you can create your own custom capability. This allows you to define custom API operations that will be 
              included in your generated agent.
            </Typography>
          </Box>

          {/* Loading State */}
          {loading ? (
            <Box sx={{ textAlign: 'center', py: 8 }}>
              <CircularProgress 
                size={80}
                sx={{ 
                  color: 'primary.main',
                  mb: 3
                }}
              />
              <Typography variant="h5" sx={{ color: 'text.primary', mb: 2, fontWeight: 600 }}>
                Discovering Capabilities
              </Typography>
              <Typography variant="body1" sx={{ color: 'text.secondary', mb: 4 }}>
                Analyzing platform APIs and extracting comprehensive capabilities...
              </Typography>
              
              {/* Progress Steps */}
              <Grid container spacing={2} sx={{ maxWidth: 600, mx: 'auto' }}>
                <Grid item xs={12} sm={4}>
                  <Box sx={{ textAlign: 'center', p: 2 }}>
                    <Search sx={{ fontSize: 40, color: '#8e44f3', mb: 1 }} />
                    <Typography variant="body2" sx={{ color: 'text.secondary' }}>
                      Fetching API docs
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} sm={4}>
                  <Box sx={{ textAlign: 'center', p: 2 }}>
                    <Code sx={{ fontSize: 40, color: '#3498db', mb: 1 }} />
                    <Typography variant="body2" sx={{ color: 'text.secondary' }}>
                      Parsing endpoints
                    </Typography>
                  </Box>
                </Grid>
                <Grid item xs={12} sm={4}>
                  <Box sx={{ textAlign: 'center', p: 2 }}>
                    <Analytics sx={{ fontSize: 40, color: '#2ecc71', mb: 1 }} />
                    <Typography variant="body2" sx={{ color: 'text.secondary' }}>
                      Categorizing
                    </Typography>
                  </Box>
                </Grid>
              </Grid>
            </Box>
          ) : (
            <Grid container spacing={3} sx={{ mb: 6, width: '100%' }}>
              {Object.entries(getCapabilitiesByCategory()).map(([category, caps]) => {
                const categoryInfo = getCategoryInfo(category);
                const isCustomSection = category === 'custom_section';
                
                return (
                  <Grid item xs={12} key={category}>
                    <Box sx={{ mb: 3 }}>
                      <Typography 
                        variant="h5" 
                        sx={{ 
                          color: 'text.primary', 
                          mb: 2,
                          display: 'flex',
                          alignItems: 'center',
                          gap: 1
                        }}
                      >
                        {categoryInfo.label}
                        <Chip 
                          label={`${caps.length} capabilities`}
                          size="small"
                          sx={{ 
                            backgroundColor: categoryInfo.color + '20',
                            color: categoryInfo.color,
                            fontSize: '0.75rem'
                          }}
                        />
                      </Typography>
                      
                      {isCustomSection ? (
                        <Box sx={{ textAlign: 'center', py: 4 }}>
                          <Button
                            variant="outlined"
                            startIcon={<Add />}
                            onClick={() => setShowCustomDialog(true)}
                            sx={{
                              borderColor: categoryInfo.color,
                              color: categoryInfo.color,
                              '&:hover': {
                                borderColor: categoryInfo.color,
                                backgroundColor: categoryInfo.color + '10',
                              },
                            }}
                          >
                            Add Custom Capability
                          </Button>
                        </Box>
                      ) : (
                        <Grid container spacing={2}>
                          {caps.map((capability) => (
                            <Grid item xs={12} sm={6} md={4} key={capability.id}>
                              <Card 
                                sx={{ 
                                  background: 'rgba(255, 255, 255, 0.05)',
                                  border: selectedCapabilities.includes(capability.id) 
                                    ? '2px solid #8e44f3' 
                                    : '1px solid rgba(255, 255, 255, 0.1)',
                                  transition: 'all 0.3s ease',
                                  '&:hover': {
                                    borderColor: '#8e44f3',
                                    transform: 'translateY(-2px)',
                                    boxShadow: '0 8px 25px rgba(142, 68, 243, 0.3)',
                                  },
                                  cursor: 'pointer'
                                }}
                                onClick={() => handleCapabilityToggle(capability.id)}
                              >
                                <CardContent sx={{ p: 2 }}>
                                  <Box sx={{ display: 'flex', alignItems: 'flex-start', gap: 1 }}>
                                    <Checkbox
                                      checked={selectedCapabilities.includes(capability.id)}
                                      sx={{ 
                                        color: 'primary.main',
                                        '&.Mui-checked': {
                                          color: 'primary.main',
                                        },
                                      }}
                                    />
                                    <Box sx={{ flex: 1 }}>
                                      <Typography 
                                        variant="h6" 
                                        sx={{ 
                                          color: 'text.primary',
                                          fontWeight: 600,
                                          mb: 1
                                        }}
                                      >
                                        {capability.name}
                                      </Typography>
                                      <Typography 
                                        variant="body2" 
                                        sx={{ 
                                          color: 'text.secondary',
                                          mb: 2,
                                          lineHeight: 1.4
                                        }}
                                      >
                                        {capability.description}
                                      </Typography>
                                      
                                      <Box sx={{ display: 'flex', gap: 1, flexWrap: 'wrap' }}>
                                        <Chip 
                                          label={capability.method}
                                          size="small"
                                          sx={{ 
                                            backgroundColor: capability.method === 'GET' ? '#2ecc71' : 
                                                           capability.method === 'POST' ? '#3498db' :
                                                           capability.method === 'PUT' ? '#f39c12' :
                                                           capability.method === 'DELETE' ? '#e74c3c' : '#95a5a6',
                                            color: 'white',
                                            fontSize: '0.7rem',
                                            fontWeight: 600
                                          }}
                                        />
                                        <Chip 
                                          label={capability.endpoint}
                                          size="small"
                                          variant="outlined"
                                          sx={{ 
                                            borderColor: 'rgba(255, 255, 255, 0.3)',
                                            color: 'text.secondary',
                                            fontSize: '0.7rem'
                                          }}
                                        />
                                      </Box>
                                    </Box>
                                  </Box>
                                </CardContent>
                              </Card>
                            </Grid>
                          ))}
                        </Grid>
                      )}
                    </Box>
                  </Grid>
                );
              })}
            </Grid>
          )}

          {/* Continue Button */}
          <Box sx={{ mt: 4, mb: 6 }}>
            <Button
              variant="contained"
              size="large"
              onClick={handleContinue}
              disabled={selectedCapabilities.length === 0}
              sx={{
                background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
                color: 'white',
                px: 4,
                py: 1.5,
                fontSize: '1.1rem',
                fontWeight: 600,
                '&:hover': {
                  background: 'linear-gradient(45deg, #7c3aed, #9333ea)',
                  transform: 'translateY(-2px)',
                  boxShadow: '0 8px 25px rgba(142, 68, 243, 0.4)',
                },
                '&:disabled': {
                  background: 'rgba(255, 255, 255, 0.1)',
                  color: 'rgba(255, 255, 255, 0.3)',
                }
              }}
            >
              Continue with {selectedCapabilities.length} Capabilities
            </Button>
          </Box>
        </Box>
      </Container>

      {/* Custom Capability Dialog */}
      <Dialog 
        open={showCustomDialog} 
        onClose={() => setShowCustomDialog(false)}
        maxWidth="sm"
        fullWidth
      >
        <DialogTitle sx={{ 
          background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
          color: 'white',
          fontWeight: 600
        }}>
          Add Custom Capability
        </DialogTitle>
        <DialogContent sx={{ pt: 3 }}>
          <Typography variant="body2" sx={{ color: 'text.secondary', mb: 3 }}>
            Define a custom API capability that will be included in your generated agent.
          </Typography>
          
          <Grid container spacing={2}>
            <Grid item xs={12}>
              <TextField
                fullWidth
                label="Capability ID"
                value={customCapability.id}
                onChange={(e) => setCustomCapability(prev => ({ ...prev, id: e.target.value }))}
                placeholder="e.g., custom_webhook"
                helperText="Unique identifier for the capability (lowercase, no spaces)"
              />
            </Grid>
            <Grid item xs={12}>
              <TextField
                fullWidth
                label="Capability Name"
                value={customCapability.name}
                onChange={(e) => setCustomCapability(prev => ({ ...prev, name: e.target.value }))}
                placeholder="e.g., POST Custom Webhook"
                helperText="Human-readable name for the capability"
              />
            </Grid>
            <Grid item xs={12}>
              <TextField
                fullWidth
                multiline
                rows={3}
                label="Description"
                value={customCapability.description}
                onChange={(e) => setCustomCapability(prev => ({ ...prev, description: e.target.value }))}
                placeholder="e.g., Send data to a custom webhook endpoint"
                helperText="Clear description of what this capability does"
              />
            </Grid>
            <Grid item xs={12}>
              <FormControl fullWidth>
                <InputLabel>Category</InputLabel>
                <Select
                  value={customCapability.category}
                  onChange={(e) => setCustomCapability(prev => ({ ...prev, category: e.target.value }))}
                  label="Category"
                >
                  {categories.filter(cat => cat.value !== 'custom_section').map((category) => (
                    <MenuItem key={category.value} value={category.value}>
                      {category.label}
                    </MenuItem>
                  ))}
                </Select>
              </FormControl>
            </Grid>
          </Grid>
        </DialogContent>
        <DialogActions sx={{ p: 3 }}>
          <Button 
            onClick={() => setShowCustomDialog(false)}
            sx={{ color: 'text.secondary' }}
          >
            Cancel
          </Button>
          <Button 
            onClick={handleAddCustomCapability}
            variant="contained"
            disabled={!customCapability.id || !customCapability.name || !customCapability.description}
            sx={{
              background: 'linear-gradient(45deg, #8e44f3, #a855f7)',
              '&:hover': {
                background: 'linear-gradient(45deg, #7c3aed, #9333ea)',
              }
            }}
          >
            Add Capability
          </Button>
        </DialogActions>
      </Dialog>
    </Box>
  );
};

export default NeoCyberCapabilities; 