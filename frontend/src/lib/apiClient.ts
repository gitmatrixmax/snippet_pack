import axios from "axios";

const client = axios.create({
  baseURL: import.meta.env.VITE_API_URL || "http://localhost:8000/api/v1",
  timeout: 10000,
});

client.interceptors.response.use(
  (r) => r,
  (error) => {
    // Centralized error logging; redacted PII
    console.error("API error", { url: error?.config?.url, status: error?.response?.status });
    return Promise.reject(error);
  }
);

export { client };
