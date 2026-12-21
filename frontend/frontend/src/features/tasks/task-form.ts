import { z } from 'zod'
import { prioritySchema, statusSchema } from '../../types/api'
import type { TaskInput } from '../../types/api'

export const taskFormSchema = z.object({
  title: z.string().trim().min(1, 'Enter a title.').max(150, 'Use 150 characters or fewer.'),
  description: z.string().max(20000, 'Use 20,000 characters or fewer.'),
  status: statusSchema, priority: prioritySchema,
  progress_percentage: z.number({ error: 'Enter a number.' }).int('Use a whole number.').min(0).max(100),
  due_date: z.string().refine(value => !value || !Number.isNaN(new Date(value).getTime()), 'Enter a valid date and time.'),
})
export type TaskFormValues = z.infer<typeof taskFormSchema>
export function taskPayload(values: TaskFormValues): TaskInput {
  return { ...values, description: values.description.trim() || null, due_date: values.due_date ? new Date(values.due_date).toISOString() : null }
}

export function taskPatch(values: TaskFormValues, dirty: Partial<Record<keyof TaskFormValues, boolean>>): Partial<TaskInput> {
  const body = taskPayload(values)
  return {
    ...(dirty.title ? { title: body.title } : {}),
    ...(dirty.description ? { description: body.description } : {}),
    ...(dirty.status ? { status: body.status } : {}),
    ...(dirty.priority ? { priority: body.priority } : {}),
    ...(dirty.progress_percentage ? { progress_percentage: body.progress_percentage } : {}),
    ...(dirty.due_date ? { due_date: body.due_date } : {}),
  }
}
