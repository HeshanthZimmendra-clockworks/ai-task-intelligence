import axios from 'axios'
import { session } from '../features/auth/session'

export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api/v1',
  timeout: 15_000,
  headers: { Accept: 'application/json' },
})

api.interceptors.request.use(config => {
  // A Google ID credential exchange must never carry an old access token.
  const token = session.getToken()
  if (token && config.url !== '/auth/google') config.headers.set('Authorization', `Bearer ${token}`)
  return config
})
api.interceptors.response.use(response => response, (error: unknown) => {
  if (axios.isAxiosError(error) && error.config?.headers.has('Authorization') && [401, 403].includes(error.response?.status ?? 0)) {
    // Ignore failures belonging to an already replaced session.
    if (error.config.headers.get('Authorization') === `Bearer ${session.getToken()}`) {
      session.clear(error.response?.status === 403 ? 'Your account is inactive. Please contact your administrator.' : 'Your session expired. Please sign in again.')
    }
  }
  return Promise.reject(error)
})
