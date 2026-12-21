import { api } from './axios'
import { decode } from './decode'
import { priorityBreakdownSchema, statusBreakdownSchema, summarySchema, taskPageSchema } from '../types/api'

export const dashboardApi = {
  summary: (signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/summary', { signal }), summarySchema),
  statuses: (signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/status-breakdown', { signal }), statusBreakdownSchema),
  priorities: (signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/priority-breakdown', { signal }), priorityBreakdownSchema),
  overdue: (page = 1, pageSize = 10, signal?: AbortSignal) => decode(api.get<unknown>('/dashboard/overdue', { params: { page, page_size: pageSize }, signal }), taskPageSchema),
}
