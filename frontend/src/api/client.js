import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8000",
  headers: {
    "X-API-KEY": "supersecurekey"
  }
});

export default api;
