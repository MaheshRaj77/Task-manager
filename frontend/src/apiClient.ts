// API Client Service for handling all backend API calls
// This provides a centralized, reusable client with error handling and token injection

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api/v1';

interface RequestOptions extends Omit<RequestInit, 'body'> {
  skipAuth?: boolean;
  body?: Record<string, unknown>;
}

interface ApiResponse<T> {
  success: boolean;
  data?: T;
  error?: string;
}

/**
 * Get JWT token from storage
 * Uses localStorage in browser, accessible in client components
 */
function getAuthToken(): string | null {
  if (globalThis.window !== undefined) {
    return globalThis.window.localStorage.getItem('authToken');
  }
  return null;
}

/**
 * Set JWT token in storage
 */
function setAuthToken(token: string): void {
  if (globalThis.window !== undefined) {
    globalThis.window.localStorage.setItem('authToken', token);
  }
}

/**
 * Remove JWT token from storage
 */
function removeAuthToken(): void {
  if (globalThis.window !== undefined) {
    globalThis.window.localStorage.removeItem('authToken');
  }
}

/**
 * Main API call function
 * Handles request setup, token injection, and error handling
 */
async function apiCall<T>(
  endpoint: string,
  options: RequestOptions = {}
): Promise<ApiResponse<T>> {
  const {
    method = 'GET',
    headers = {},
    body,
    skipAuth = false,
    ...restOptions
  } = options;

  const url = `${API_URL}${endpoint}`;
  
  const finalHeaders: Record<string, string> = {
    'Content-Type': 'application/json',
    ...(headers as Record<string, string>),
  };

  // Inject JWT token for authenticated requests
  if (!skipAuth) {
    const token = getAuthToken();
    if (token) {
      finalHeaders['Authorization'] = `Bearer ${token}`;
    }
  }

  try {
    const response = await fetch(url, {
      method,
      headers: finalHeaders,
      body: body ? JSON.stringify(body) : undefined,
      ...restOptions,
    });

    // Handle unauthorized response (token expired, invalid, etc.)
    if (response.status === 401) {
      removeAuthToken();
      if (globalThis.window !== undefined) {
        globalThis.window.location.href = '/login';
      }
      return {
        success: false,
        error: 'Unauthorized. Please login again.',
      };
    }

    if (!response.ok) {
      const errorData = await response.json().catch(() => ({}));
      return {
        success: false,
        error: errorData.detail || `HTTP ${response.status}`,
      };
    }

    const data = await response.json();
    return {
      success: true,
      data,
    };
  } catch (error) {
    const errorMessage = error instanceof Error ? error.message : 'Unknown error';
    console.error('API call failed:', errorMessage);
    return {
      success: false,
      error: errorMessage,
    };
  }
}

// ============= Auth Endpoints =============

export const authApi = {
  // Register a new user
  register: (email: string, password: string, name: string) =>
    apiCall('/auth/register', {
      method: 'POST',
      skipAuth: true,
      body: { email, password, name },
    }),

  // Login user
  login: (email: string, password: string) =>
    apiCall('/auth/login', {
      method: 'POST',
      skipAuth: true,
      body: { email, password },
    }),

  // Logout user
  logout: () => {
    removeAuthToken();
    return Promise.resolve({ success: true });
  },

  // Get current user info
  getCurrentUser: () =>
    apiCall('/auth/me', { method: 'GET' }),
};

// ============= Project Endpoints =============

export const projectApi = {
  // Get all projects for current user
  getProjects: () =>
    apiCall('/projects', { method: 'GET' }),

  // Get single project by ID
  getProject: (projectId: string) =>
    apiCall(`/projects/${projectId}`, { method: 'GET' }),

  // Create new project
  createProject: (name: string, description: string) =>
    apiCall('/projects', {
      method: 'POST',
      body: { name, description },
    }),

  // Update project
  updateProject: (projectId: string, name: string, description: string) =>
    apiCall(`/projects/${projectId}`, {
      method: 'PUT',
      body: { name, description },
    }),

  // Delete project
  deleteProject: (projectId: string) =>
    apiCall(`/projects/${projectId}`, { method: 'DELETE' }),
};

// ============= Task Endpoints =============

export const taskApi = {
  // Get tasks for a project
  getProjectTasks: (projectId: string) =>
    apiCall(`/projects/${projectId}/tasks`, { method: 'GET' }),

  // Get single task
  getTask: (projectId: string, taskId: string) =>
    apiCall(`/projects/${projectId}/tasks/${taskId}`, { method: 'GET' }),

  // Create task in a project
  createTask: (
    projectId: string,
    title: string,
    description: string,
    status: string = 'todo',
    priority: string = 'medium'
  ) =>
    apiCall(`/projects/${projectId}/tasks`, {
      method: 'POST',
      body: { title, description, status, priority },
    }),

  // Update task
  updateTask: (
    projectId: string,
    taskId: string,
    updates: Record<string, unknown>
  ) =>
    apiCall(`/projects/${projectId}/tasks/${taskId}`, {
      method: 'PUT',
      body: updates,
    }),

  // Delete task
  deleteTask: (projectId: string, taskId: string) =>
    apiCall(`/projects/${projectId}/tasks/${taskId}`, {
      method: 'DELETE',
    }),
};

// ============= Comment Endpoints =============

export const commentApi = {
  // Get comments for a task
  getTaskComments: (projectId: string, taskId: string) =>
    apiCall(`/projects/${projectId}/tasks/${taskId}/comments`, {
      method: 'GET',
    }),

  // Add comment to task
  addComment: (projectId: string, taskId: string, text: string) =>
    apiCall(`/projects/${projectId}/tasks/${taskId}/comments`, {
      method: 'POST',
      body: { text },
    }),

  // Delete comment
  deleteComment: (projectId: string, taskId: string, commentId: string) =>
    apiCall(
      `/projects/${projectId}/tasks/${taskId}/comments/${commentId}`,
      {
        method: 'DELETE',
      }
    ),
};

// ============= Token Management =============

export const tokenApi = {
  getToken: getAuthToken,
  setToken: setAuthToken,
  removeToken: removeAuthToken,
  isAuthenticated: () => getAuthToken() !== null,
};

export default apiCall;
