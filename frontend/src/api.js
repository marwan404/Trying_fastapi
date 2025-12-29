import axios from 'axios';

const api = axios.create({
    baseURL: "https://fast-f6bs.onrender.com"
})

export default api;
