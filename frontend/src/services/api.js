import axios from 'axios';

// Enhanced API configuration with retry logic and better error handling
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

// Create axios instance with enhanced configuration
const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000, // 30 seconds
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for authentication and logging
apiClient.interceptors.request.use(
  (config) => {
    // Add auth token if available
    const token = localStorage.getItem('auth_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    
    // Add request ID for tracking
    config.metadata = { startTime: new Date() };
    
    console.log(`🚀 API Request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('❌ Request Error:', error);
    return Promise.reject(error);
  }
);

// Response interceptor for error handling and retry logic
apiClient.interceptors.response.use(
  (response) => {
    const duration = new Date() - response.config.metadata.startTime;
    console.log(`✅ API Response: ${response.config.method?.toUpperCase()} ${response.config.url} (${duration}ms)`);
    return response;
  },
  async (error) => {
    const originalRequest = error.config;
    
    // Retry logic for network errors
    if (error.code === 'ECONNABORTED' && !originalRequest._retry) {
      originalRequest._retry = true;
      console.log('🔄 Retrying request...');
      return apiClient(originalRequest);
    }
    
    // Handle specific error types
    if (error.response) {
      const { status, data } = error.response;
      console.error(`❌ API Error ${status}:`, data);
      
      // Handle authentication errors
      if (status === 401) {
        localStorage.removeItem('auth_token');
        window.location.href = '/login';
      }
      
      // Handle rate limiting
      if (status === 429) {
        const retryAfter = error.response.headers['retry-after'] || 5;
        await new Promise(resolve => setTimeout(resolve, retryAfter * 1000));
        return apiClient(originalRequest);
      }
    }
    
    return Promise.reject(error);
  }
);

// Enhanced API service with progress tracking and better error handling
class ApiService {
  constructor() {
    this.subscribers = new Set();
    this.websocket = null;
    this.reconnectAttempts = 0;
    this.maxReconnectAttempts = 5;
  }

  // Subscribe to real-time updates
  subscribe(callback) {
    this.subscribers.add(callback);
    return () => this.subscribers.delete(callback);
  }

  // Notify subscribers of updates
  notify(data) {
    this.subscribers.forEach(callback => callback(data));
  }

  // Initialize WebSocket connection
  connectWebSocket() {
    if (this.websocket) return;

    const wsUrl = API_BASE_URL.replace('http', 'ws') + '/ws';
    this.websocket = new WebSocket(wsUrl);

    this.websocket.onopen = () => {
      console.log('🔌 WebSocket connected');
      this.reconnectAttempts = 0;
    };

    this.websocket.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        this.notify(data);
      } catch (error) {
        console.error('WebSocket message parse error:', error);
      }
    };

    this.websocket.onclose = () => {
      console.log('🔌 WebSocket disconnected');
      this.websocket = null;
      
      // Auto-reconnect with exponential backoff
      if (this.reconnectAttempts < this.maxReconnectAttempts) {
        const delay = Math.pow(2, this.reconnectAttempts) * 1000;
        setTimeout(() => {
          this.reconnectAttempts++;
          this.connectWebSocket();
        }, delay);
      }
    };

    this.websocket.onerror = (error) => {
      console.error('WebSocket error:', error);
    };
  }

  // Health check
  async healthCheck() {
    try {
      const response = await apiClient.get('/api/health');
      return response.data;
    } catch (error) {
      throw new Error('Backend service unavailable');
    }
  }

  // Platform operations
  async getPlatforms() {
    const response = await apiClient.get('/api/platforms');
    return response.data;
  }

  async analyzePlatform(platformData) {
    const response = await apiClient.post('/api/platforms/analyze', platformData);
    return response.data;
  }

  async getCapabilities(platformId, requestData) {
    const response = await apiClient.post(`/api/platforms/${platformId}/capabilities`, requestData);
    return response.data;
  }

  async mergeCapabilities(platformId, capabilities) {
    const response = await apiClient.post(`/api/platforms/${platformId}/capabilities/merge`, capabilities);
    return response.data;
  }

  // Integration operations
  async createIntegration(integrationData) {
    const response = await apiClient.post('/api/integrations', integrationData);
    return response.data;
  }

  async getIntegrations() {
    const response = await apiClient.get('/api/integrations');
    return response.data;
  }

  async getIntegration(integrationId) {
    const response = await apiClient.get(`/api/integrations/${integrationId}`);
    return response.data;
  }

  // Agent operations
  async generateAgent(integrationId, onProgress) {
    const response = await apiClient.post(`/api/integrations/${integrationId}/generate`);
    return response.data;
  }

  async previewAgent(agentId) {
    const response = await apiClient.get(`/api/agents/${agentId}/preview`);
    return response.data;
  }

  async exportAgent(agentId, exportType = 'zip') {
    const response = await apiClient.post(`/api/agents/${agentId}/export`, { export_type: exportType }, {
      responseType: 'blob',
      onDownloadProgress: (progressEvent) => {
        const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total);
        console.log(`Download progress: ${percentCompleted}%`);
      }
    });
    return response.data;
  }

  async testAgent(agentId, testInput) {
    const response = await apiClient.post(`/api/agents/${agentId}/test`, testInput);
    return response.data;
  }

  // OpenAPI operations
  async parseOpenAPI(file, platformName, integrationType) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('platform_name', platformName);
    formData.append('integration_type', integrationType);

    const response = await apiClient.post('/api/openapi/parse', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      onUploadProgress: (progressEvent) => {
        const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total);
        console.log(`Upload progress: ${percentCompleted}%`);
      }
    });
    return response.data;
  }

  // Capability enhancement
  async enhanceCapability(capability) {
    const response = await apiClient.post('/api/capabilities/enhance', { capability });
    return response.data;
  }

  // Analytics and metrics
  async getAnalytics() {
    const response = await apiClient.get('/api/analytics');
    return response.data;
  }

  // User management
  async login(credentials) {
    const response = await apiClient.post('/api/auth/login', credentials);
    if (response.data.token) {
      localStorage.setItem('auth_token', response.data.token);
    }
    return response.data;
  }

  async logout() {
    localStorage.removeItem('auth_token');
    const response = await apiClient.post('/api/auth/logout');
    return response.data;
  }

  // File operations with progress tracking
  async uploadFile(file, onProgress) {
    const formData = new FormData();
    formData.append('file', file);

    const response = await apiClient.post('/api/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
      onUploadProgress: (progressEvent) => {
        const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total);
        if (onProgress) onProgress(percentCompleted);
      }
    });
    return response.data;
  }

  // Download file with progress
  async downloadFile(url, filename, onProgress) {
    const response = await apiClient.get(url, {
      responseType: 'blob',
      onDownloadProgress: (progressEvent) => {
        const percentCompleted = Math.round((progressEvent.loaded * 100) / progressEvent.total);
        if (onProgress) onProgress(percentCompleted);
      }
    });

    // Create download link
    const blob = new Blob([response.data]);
    const downloadUrl = window.URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = downloadUrl;
    link.download = filename;
    document.body.appendChild(link);
    link.click();
    document.body.removeChild(link);
    window.URL.revokeObjectURL(downloadUrl);
  }
}

// Create and export singleton instance
export const apiService = new ApiService();

// Export for backward compatibility
export default apiService; 