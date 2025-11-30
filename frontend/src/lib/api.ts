const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

const getHeaders = () => {
  const headers: Record<string, string> = {
    'Content-Type': 'application/json',
  };
  
  if (typeof window !== 'undefined') {
    const token = localStorage.getItem('authToken');
    if (token) {
      headers['Authorization'] = `Bearer ${token}`;
    }
  }
  
  return headers;
};

// Jobs API
export const jobsAPI = {
  getAll: async (params?: any) => {
    const queryString = new URLSearchParams(params).toString();
    const url = `${API_URL}/api/jobs/${queryString ? '?' + queryString : ''}`;
    const response = await fetch(url, { headers: getHeaders() });
    return response.json();
  },
  getById: async (id: string) => {
    const response = await fetch(`${API_URL}/api/jobs/${id}/`, { headers: getHeaders() });
    return response.json();
  },
  search: async (query: string, params?: any) => {
    const searchParams = { ...params, q: query };
    const queryString = new URLSearchParams(searchParams).toString();
    const url = `${API_URL}/api/jobs/search/${queryString ? '?' + queryString : ''}`;
    const response = await fetch(url, { headers: getHeaders() });
    return response.json();
  },
};

// Auth API
export const authAPI = {
  register: async (data: any) => {
    const response = await fetch(`${API_URL}/api/auth/register/`, {
      method: 'POST',
      headers: getHeaders(),
      body: JSON.stringify(data),
    });
    return response.json();
  },
  login: async (email: string, password: string) => {
    const response = await fetch(`${API_URL}/api/auth/login/`, {
      method: 'POST',
      headers: getHeaders(),
      body: JSON.stringify({ email, password }),
    });
    return response.json();
  },
  logout: async () => {
    const response = await fetch(`${API_URL}/api/auth/logout/`, {
      method: 'POST',
      headers: getHeaders(),
    });
    return response.json();
  },
  getCurrentUser: async () => {
    const response = await fetch(`${API_URL}/api/auth/user/`, { headers: getHeaders() });
    return response.json();
  },
};

// Employers API
export const employersAPI = {
  getAll: async (params?: any) => {
    const queryString = new URLSearchParams(params).toString();
    const url = `${API_URL}/api/employers/${queryString ? '?' + queryString : ''}`;
    const response = await fetch(url, { headers: getHeaders() });
    return response.json();
  },
  getById: async (id: string) => {
    const response = await fetch(`${API_URL}/api/employers/${id}/`, { headers: getHeaders() });
    return response.json();
  },
  getJobs: async (id: string) => {
    const response = await fetch(`${API_URL}/api/employers/${id}/jobs/`, { headers: getHeaders() });
    return response.json();
  },
};

// Applications API
export const applicationsAPI = {
  create: async (data: any) => {
    const response = await fetch(`${API_URL}/api/applications/`, {
      method: 'POST',
      headers: getHeaders(),
      body: JSON.stringify(data),
    });
    return response.json();
  },
  getMyApplications: async () => {
    const response = await fetch(`${API_URL}/api/applications/my-applications/`, {
      headers: getHeaders(),
    });
    return response.json();
  },
};
