import { z } from 'zod'
import { api } from './axios'
import { decode } from './decode'
import { activitySchema } from '../types/api'

export const activitiesApi = {
  recent: (limit = 20, signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/activities', { params: { limit }, signal }), z.array(activitySchema)),
  task: (taskId: number, limit = 20, signal?: AbortSignal) => decode(api.get<unknown>(`/tasks/${taskId}/activities`, { params: { limit }, signal }), z.array(activitySchema)),
}
