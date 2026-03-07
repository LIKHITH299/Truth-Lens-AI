import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const api = axios.create({
    baseURL: API_BASE_URL,
    headers: {
        'Content-Type': 'application/json',
    },
});

export const predictNews = async (text) => {
    try {
        const response = await api.post('/predict', { text });
        return response.data;
    } catch (error) {
        if (error.response) {
            // Priority: show the specific validation error if available
            throw new Error(error.response.data.detail || 'Prediction failed connecting to the server.');
        }
        throw new Error('Network error. Check if the backend is running.');
    }
};

export const axiosInstance = api;
export default api;
