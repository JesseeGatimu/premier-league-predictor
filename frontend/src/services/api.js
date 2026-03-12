import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const predictMatch = async (features) => {
  try {
    const response = await api.post('/predict/match', features);
    return response.data;
  } catch (error) {
    console.error('Error predicting match:', error);
    throw error;
  }
};

export const simulateSeason = async () => {
  try {
    const response = await api.post('/season/simulate');
    return response.data;
  } catch (error) {
    console.error('Error simulating season:', error);
    throw error;
  }
};

export const getTeams = async () => {
  try {
    const response = await api.get('/teams');
    return response.data;
  } catch (error) {
    console.error('Error fetching teams:', error);
    throw error;
  }
};

export const getTeamStats = async (teamName) => {
  try {
    const response = await api.get(`/teams/${teamName}/stats`);
    return response.data;
  } catch (error) {
    console.error('Error fetching team stats:', error);
    throw error;
  }
};

export const predictMatchByTeams = async (teamPair) => {
  try {
    const response = await api.post('/predict/match-by-teams', teamPair);
    return response.data;
  } catch (error) {
    console.error('Error predicting match by teams:', error);
    throw error;
  }
};

export default api;