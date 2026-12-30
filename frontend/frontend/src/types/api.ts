import { z } from 'zod'

export const statuses = ['TODO', 'IN_PROGRESS', 'BLOCKED', 'COMPLETED', 'CANCELLED'] as const
export const priorities = ['LOW', 'MEDIUM', 'HIGH', 'URGENT'] as const
export const statusSchema = z.enum(statuses)
export const prioritySchema = z.enum(priorities)
const id = z.number().int().positive().max(Number.MAX_SAFE_INTEGER)
const datetime = z.string()
export const userSchema = z.object({ id, email: z.string(), full_name: z.string(), profile_picture: z.string().nullable(), is_active: z.boolean(), approval_status: z.enum(['pending', 'approved', 'rejected']) })
export const tokenSchema = z.object({ access_token: z.string().min(1), token_type: z.string(), user: userSchema })
export const taskSchema = z.object({
  id, title: z.string(), description: z.string().nullable(), status: statusSchema, priority: prioritySchema,
  progress_percentage: z.number().int().min(0).max(100), due_date: datetime.nullable(), started_at: datetime.nullable(),
  completed_at: datetime.nullable(), created_at: datetime, updated_at: datetime,
})
export const taskPageSchema = z.object({ items: z.array(taskSchema), total: z.number().int().nonnegative(), page: z.number().int().positive(), page_size: z.number().int().positive(), total_pages: z.number().int().nonnegative() })
export const blockerSchema = z.object({ id, task_id: id, description: z.string(), is_resolved: z.boolean(), created_at: datetime, resolved_at: datetime.nullable() })
export const activitySchema = z.object({ id, task_id: id, activity_type: z.string(), old_value: z.string().nullable(), new_value: z.string().nullable(), description: z.string().nullable(), created_at: datetime })
export const summarySchema = z.object({
  total_tasks: z.number(), todo_tasks: z.number(), in_progress_tasks: z.number(), blocked_tasks: z.number(), completed_tasks: z.number(),
  cancelled_tasks: z.number(), overdue_tasks: z.number(), unresolved_blockers: z.number(), completion_rate: z.number(), average_progress: z.number(),
})
export const statusBreakdownSchema = z.array(z.object({ status: statusSchema, count: z.number().int().nonnegative() }))
export const priorityBreakdownSchema = z.array(z.object({ priority: prioritySchema, count: z.number().int().nonnegative() }))
export type User = z.infer<typeof userSchema>
export type Task = z.infer<typeof taskSchema>
export type TaskPage = z.infer<typeof taskPageSchema>
export type Blocker = z.infer<typeof blockerSchema>
export type Activity = z.infer<typeof activitySchema>
export type Summary = z.infer<typeof summarySchema>
export type TaskStatus = z.infer<typeof statusSchema>
export type TaskPriority = z.infer<typeof prioritySchema>
export type TaskInput = Pick<Task, 'title' | 'description' | 'status' | 'priority' | 'progress_percentage' | 'due_date'>
export type TaskQuery = {
  search?: string; task_status?: TaskStatus; priority?: TaskPriority; page?: number; page_size?: number;
  sort_by?: 'created_at' | 'due_date' | 'title' | 'priority' | 'status'; sort_order?: 'asc' | 'desc';
}
