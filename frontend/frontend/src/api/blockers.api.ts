import { z } from 'zod'
import { api } from './axios'
import { decode } from './decode'
import { blockerSchema } from '../types/api'

export const blockersApi = {
  list: (taskId: number, signal?: AbortSignal) => decode(api.get<unknown>(`/tasks/${taskId}/blockers`, { signal }), z.array(blockerSchema)),
  create: (taskId: number, description: string) => decode(api.post<unknown>(`/tasks/${taskId}/blockers`, { description }), blockerSchema),
  resolve: (taskId: number, blockerId: number, isResolved: boolean) => decode(api.patch<unknown>(`/tasks/${taskId}/blockers/${blockerId}`, { is_resolved: isResolved }), blockerSchema),
  remove: async (taskId: number, blockerId: number) => { await api.delete(`/tasks/${taskId}/blockers/${blockerId}`) },
}
