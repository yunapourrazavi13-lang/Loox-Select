import axios from 'axios'
const api = axios.create({ baseURL: import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000/api/' })
export const getProducts = async () => (await api.get('products/')).data
export const getBrands = async () => (await api.get('brands/')).data
export default api
