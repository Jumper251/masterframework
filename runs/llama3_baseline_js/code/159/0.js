import axios from 'axios';

const api = axios.create({
  baseURL: 'https://example.com/api', // adjust the base URL as per your needs
});

const login = () => api.get('/login');
const doLogin = (data) => api.post('/login', data);
const index = () => api.get('/');
const user_page = () => api.get('/user');
const admin_page = () => api.get('/admin');
