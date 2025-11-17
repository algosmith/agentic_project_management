/**
 * API service for backend communication
 * 
 * Provides typed API methods for all backend endpoints
 */

import axios, { AxiosInstance, AxiosResponse } from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api/v1';

/**
 * API client instance with default configuration
 */
class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_BASE_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add request interceptor for authentication
    this.client.interceptors.request.use((config) => {
      // TODO: Add JWT token from auth store
      return config;
    });

    // Add response interceptor for error handling
    this.client.interceptors.response.use(
      (response) => response,
      (error) => {
        // TODO: Handle common errors (401, 403, 500, etc.)
        return Promise.reject(error);
      }
    );
  }

  /**
   * Project API methods
   */
  projects = {
    /**
     * Get list of projects
     */
    list: async (params?: { skip?: number; limit?: number }) => {
      // TODO: Implement
    },

    /**
     * Get single project by ID
     */
    get: async (projectId: string) => {
      // TODO: Implement
    },

    /**
     * Create new project
     */
    create: async (projectData: any) => {
      // TODO: Implement
    },

    /**
     * Update existing project
     */
    update: async (projectId: string, updates: any) => {
      // TODO: Implement
    },

    /**
     * Delete project
     */
    delete: async (projectId: string) => {
      // TODO: Implement
    },

    /**
     * Get project statistics
     */
    getStatistics: async (projectId: string) => {
      // TODO: Implement
    },
  };

  /**
   * Task API methods
   */
  tasks = {
    /**
     * Get tasks for a project
     */
    list: async (projectId: string) => {
      // TODO: Implement
    },

    /**
     * Get single task
     */
    get: async (taskId: string) => {
      // TODO: Implement
    },

    /**
     * Create new task
     */
    create: async (taskData: any) => {
      // TODO: Implement
    },

    /**
     * Update task
     */
    update: async (taskId: string, updates: any) => {
      // TODO: Implement
    },

    /**
     * Delete task
     */
    delete: async (taskId: string) => {
      // TODO: Implement
    },

    /**
     * Add task dependency
     */
    addDependency: async (dependencyData: any) => {
      // TODO: Implement
    },
  };

  /**
   * Resource API methods
   */
  resources = {
    /**
     * Get all resources
     */
    list: async () => {
      // TODO: Implement
    },

    /**
     * Create new resource
     */
    create: async (resourceData: any) => {
      // TODO: Implement
    },

    /**
     * Assign resource to task
     */
    assign: async (assignmentData: any) => {
      // TODO: Implement
    },
  };

  /**
   * Chat/Conversation API methods
   */
  chat = {
    /**
     * Send message and get AI response
     */
    sendMessage: async (message: string, conversationId?: string, projectId?: string) => {
      // TODO: Implement
    },

    /**
     * Get conversation history
     */
    getConversation: async (conversationId: string) => {
      // TODO: Implement
    },
  };

  /**
   * Scheduling API methods
   */
  scheduling = {
    /**
     * Calculate project schedule
     */
    calculate: async (projectId: string) => {
      // TODO: Implement
    },

    /**
     * Get critical path
     */
    getCriticalPath: async (projectId: string) => {
      // TODO: Implement
    },
  };

  /**
   * Reporting API methods
   */
  reports = {
    /**
     * Generate report
     */
    generate: async (projectId: string, reportType: string) => {
      // TODO: Implement
    },

    /**
     * Export report
     */
    export: async (projectId: string, format: string) => {
      // TODO: Implement
    },
  };
}

export const apiClient = new ApiClient();
export default apiClient;

