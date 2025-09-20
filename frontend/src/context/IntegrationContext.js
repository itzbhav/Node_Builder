import React, { createContext, useContext, useReducer, useEffect, useCallback } from 'react';
import { apiService } from '../services/api';

// Action types
const ACTIONS = {
  SET_LOADING: 'SET_LOADING',
  SET_ERROR: 'SET_ERROR',
  SET_PLATFORMS: 'SET_PLATFORMS',
  SET_CURRENT_PLATFORM: 'SET_CURRENT_PLATFORM',
  SET_CAPABILITIES: 'SET_CAPABILITIES',
  SET_INTEGRATIONS: 'SET_INTEGRATIONS',
  SET_CURRENT_INTEGRATION: 'SET_CURRENT_INTEGRATION',
  SET_GENERATED_AGENT: 'SET_GENERATED_AGENT',
  SET_PROGRESS: 'SET_PROGRESS',
  SET_ANALYTICS: 'SET_ANALYTICS',
  UPDATE_REALTIME: 'UPDATE_REALTIME',
  CLEAR_ERROR: 'CLEAR_ERROR',
  RESET_STATE: 'RESET_STATE'
};

// Initial state
const initialState = {
  loading: false,
  error: null,
  platforms: [],
  currentPlatform: null,
  capabilities: [],
  integrations: [],
  currentIntegration: null,
  generatedAgent: null,
  progress: {
    current: 0,
    total: 100,
    message: '',
    type: 'info'
  },
  analytics: {
    totalIntegrations: 0,
    totalAgents: 0,
    successRate: 0,
    averageGenerationTime: 0
  },
  realtimeUpdates: []
};

// Reducer function
function integrationReducer(state, action) {
  switch (action.type) {
    case ACTIONS.SET_LOADING:
      return { ...state, loading: action.payload };
    
    case ACTIONS.SET_ERROR:
      return { ...state, error: action.payload, loading: false };
    
    case ACTIONS.CLEAR_ERROR:
      return { ...state, error: null };
    
    case ACTIONS.SET_PLATFORMS:
      return { ...state, platforms: action.payload };
    
    case ACTIONS.SET_CURRENT_PLATFORM:
      return { ...state, currentPlatform: action.payload };
    
    case ACTIONS.SET_CAPABILITIES:
      return { ...state, capabilities: action.payload };
    
    case ACTIONS.SET_INTEGRATIONS:
      return { ...state, integrations: action.payload };
    
    case ACTIONS.SET_CURRENT_INTEGRATION:
      return { ...state, currentIntegration: action.payload };
    
    case ACTIONS.SET_GENERATED_AGENT:
      return { ...state, generatedAgent: action.payload };
    
    case ACTIONS.SET_PROGRESS:
      return { ...state, progress: { ...state.progress, ...action.payload } };
    
    case ACTIONS.SET_ANALYTICS:
      return { ...state, analytics: action.payload };
    
    case ACTIONS.UPDATE_REALTIME:
      return {
        ...state,
        realtimeUpdates: [...state.realtimeUpdates, action.payload].slice(-50) // Keep last 50 updates
      };
    
    case ACTIONS.RESET_STATE:
      return { ...initialState };
    
    default:
      return state;
  }
}

// Create context
const IntegrationContext = createContext();

// Provider component
export function IntegrationProvider({ children }) {
  const [state, dispatch] = useReducer(integrationReducer, initialState);

  // Initialize WebSocket connection
  useEffect(() => {
    apiService.connectWebSocket();
    
    const unsubscribe = apiService.subscribe((data) => {
      dispatch({ type: ACTIONS.UPDATE_REALTIME, payload: data });
    });

    return unsubscribe;
  }, []);

  // Load initial data
  useEffect(() => {
    loadInitialData();
  }, []);

  const loadInitialData = useCallback(async () => {
    try {
      dispatch({ type: ACTIONS.SET_LOADING, payload: true });
      
      // Load platforms
      const platformsData = await apiService.getPlatforms();
      dispatch({ type: ACTIONS.SET_PLATFORMS, payload: platformsData.platforms });
      
      // Load integrations
      const integrationsData = await apiService.getIntegrations();
      dispatch({ type: ACTIONS.SET_INTEGRATIONS, payload: integrationsData.integrations });
      
      // Load analytics
      try {
        const analyticsData = await apiService.getAnalytics();
        dispatch({ type: ACTIONS.SET_ANALYTICS, payload: analyticsData });
      } catch (error) {
        console.warn('Analytics not available:', error.message);
      }
      
    } catch (error) {
      dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
    } finally {
      dispatch({ type: ACTIONS.SET_LOADING, payload: false });
    }
  }, []);

  // Action creators
  const actions = {
    // Platform actions
    async loadPlatforms() {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        const data = await apiService.getPlatforms();
        dispatch({ type: ACTIONS.SET_PLATFORMS, payload: data.platforms });
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async analyzePlatform(platformData) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 0, message: 'Analyzing platform...' } });
        
        const data = await apiService.analyzePlatform(platformData);
        dispatch({ type: ACTIONS.SET_CURRENT_PLATFORM, payload: data.platform_info });
        
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 100, message: 'Analysis complete!' } });
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async loadCapabilities(platformId, requestData) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 0, message: 'Loading capabilities...' } });
        
        const data = await apiService.getCapabilities(platformId, requestData);
        dispatch({ type: ACTIONS.SET_CAPABILITIES, payload: data.capabilities });
        
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 100, message: 'Capabilities loaded!' } });
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async mergeCapabilities(platformId, capabilities) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        const data = await apiService.mergeCapabilities(platformId, capabilities);
        dispatch({ type: ACTIONS.SET_CAPABILITIES, payload: data.capabilities });
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    // Integration actions
    async createIntegration(integrationData) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 0, message: 'Creating integration...' } });
        
        const data = await apiService.createIntegration(integrationData);
        
        // Reload integrations
        const integrationsData = await apiService.getIntegrations();
        dispatch({ type: ACTIONS.SET_INTEGRATIONS, payload: integrationsData.integrations });
        
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 100, message: 'Integration created!' } });
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async loadIntegrations() {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        const data = await apiService.getIntegrations();
        dispatch({ type: ACTIONS.SET_INTEGRATIONS, payload: data.integrations });
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async loadIntegration(integrationId) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        const data = await apiService.getIntegration(integrationId);
        dispatch({ type: ACTIONS.SET_CURRENT_INTEGRATION, payload: data });
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    // Agent actions
    async generateAgent(integrationId, onProgress) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 0, message: 'Generating agent...' } });
        
        const data = await apiService.generateAgent(integrationId, onProgress);
        dispatch({ type: ACTIONS.SET_GENERATED_AGENT, payload: data });
        
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 100, message: 'Agent generated successfully!' } });
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async previewAgent(agentId) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        const data = await apiService.previewAgent(agentId);
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async exportAgent(agentId, exportType) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 0, message: 'Preparing export...' } });
        
        await apiService.exportAgent(agentId, exportType);
        
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 100, message: 'Export completed!' } });
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async testAgent(agentId, testInput) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        const data = await apiService.testAgent(agentId, testInput);
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    // File operations
    async parseOpenAPI(file, platformName, integrationType) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 0, message: 'Parsing OpenAPI file...' } });
        
        const data = await apiService.parseOpenAPI(file, platformName, integrationType);
        
        dispatch({ type: ACTIONS.SET_PROGRESS, payload: { current: 100, message: 'File parsed successfully!' } });
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    async enhanceCapability(capability) {
      try {
        dispatch({ type: ACTIONS.SET_LOADING, payload: true });
        const data = await apiService.enhanceCapability(capability);
        return data;
      } catch (error) {
        dispatch({ type: ACTIONS.SET_ERROR, payload: error.message });
        throw error;
      } finally {
        dispatch({ type: ACTIONS.SET_LOADING, payload: false });
      }
    },

    // Utility actions
    clearError() {
      dispatch({ type: ACTIONS.CLEAR_ERROR });
    },

    resetState() {
      dispatch({ type: ACTIONS.RESET_STATE });
    },

    setProgress(progress) {
      dispatch({ type: ACTIONS.SET_PROGRESS, payload: progress });
    }
  };

  const value = {
    state,
    actions
  };

  return (
    <IntegrationContext.Provider value={value}>
      {children}
    </IntegrationContext.Provider>
  );
}

// Custom hook to use the context
export function useIntegration() {
  const context = useContext(IntegrationContext);
  if (!context) {
    throw new Error('useIntegration must be used within an IntegrationProvider');
  }
  return context;
}

// Export for backward compatibility
export { IntegrationContext }; 