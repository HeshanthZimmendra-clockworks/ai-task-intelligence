import { api } from './axios'
import { decode } from './decode'
import { taskPageSchema, taskSchema } from '../types/api'
import type { TaskInput, TaskQuery } from '../types/api'

export const tasksApi = {
  list: (params: TaskQuery = {}, signal?: AbortSignal) => decode(api.get<unknown>('/tasks', { params, signal }), taskPageSchema),
  detail: (id: number, signal?: AbortSignal) => decode(api.get<unknown>(`/tasks/${id}`, { signal }), taskSchema),
  create: (body: TaskInput) => decode(api.post<unknown>('/tasks', body), taskSchema),
  update: (id: number, body: Partial<TaskInput>) => decode(api.patch<unknown>(`/tasks/${id}`, body), taskSchema),
  remove: async (id: number) => { await api.delete(`/tasks/${id}`) },
}
