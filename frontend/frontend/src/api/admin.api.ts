import axios from 'axios'
import { z } from 'zod'
import { apiBaseUrl } from '../config/public'
import { adminSession } from '../features/admin/admin-session'
import { decode } from './decode'

export const approvalStatuses = ['pending', 'approved', 'rejected'] as const
export type ApprovalStatus = typeof approvalStatuses[number]
const adminSchema = z.object({ id: z.number().int().positive(), email: z.string() })
const adminTokenSchema = z.object({ access_token: z.string().min(1), token_type: z.string(), admin: adminSchema })
const requestSchema = z.object({
  id: z.number().int().positive(), email: z.string(), full_name: z.string(), is_active: z.boolean(),
  approval_status: z.enum(approvalStatuses), created_at: z.string(), reviewed_at: z.string().nullable(), reviewed_by: z.number().nullable(),
})
const pageSchema = z.object({ items: z.array(requestSchema), total: z.number().int().nonnegative(), page: z.number().int().positive(), page_size: z.number().int().positive() })
export type AccessRequest = z.infer<typeof requestSchema>

// Admin credentials and tokens are kept separate from Google user sessions.
export const adminHttp = axios.create({ baseURL: apiBaseUrl, timeout: 15_000, headers: { Accept: 'application/json' } })
adminHttp.interceptors.request.use(config => {
  const session = adminSession.getSnapshot()
  if (session && config.url !== '/admin/login') config.headers.set('Authorization', `Bearer ${session.token}`)
  return config
})
adminHttp.interceptors.response.use(response => response, (error: unknown) => {
  if (axios.isAxiosError(error) && error.response?.status === 401 && error.config?.headers.get('Authorization') === `Bearer ${adminSession.getSnapshot()?.token}`) adminSession.clear()
  return Promise.reject(error)
})

export const adminApi = {
  login: (email: string, password: string) => decode(adminHttp.post<unknown>('/admin/login', { email, password }), adminTokenSchema),
  me: () => decode(adminHttp.get<unknown>('/admin/me'), adminSchema),
  users: (status: ApprovalStatus, page: number, signal?: AbortSignal) => decode(adminHttp.get<unknown>('/admin/users', { params: { status, page, page_size: 20 }, signal }), pageSchema),
  decide: (userId: number, approval_status: 'approved' | 'rejected') => decode(adminHttp.patch<unknown>(`/admin/users/${userId}/decision`, { approval_status }), requestSchema),
}
