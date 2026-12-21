import { api } from './axios'
import { decode } from './decode'
import { tokenSchema, userSchema } from '../types/api'

export const authApi = {
  login: (credential: string) => decode(api.post<unknown>('/auth/google', { credential }), tokenSchema),
  me: (signal?: AbortSignal) => decode(api.get<unknown>('/auth/me', { signal }), userSchema),
}
