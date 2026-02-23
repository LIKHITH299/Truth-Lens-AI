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
            throw new Error(error.response.data.detail || 'Prediction failed');
        }
        throw new Error('Could not connect to the server');
    }
};

export default api;
