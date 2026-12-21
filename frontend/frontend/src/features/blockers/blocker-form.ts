import { z } from 'zod'
export const blockerFormSchema = z.object({ description: z.string().trim().min(1, 'Describe what is blocking this task.').max(2000, 'Use 2,000 characters or fewer.') })
export type BlockerFormValues = z.infer<typeof blockerFormSchema>
