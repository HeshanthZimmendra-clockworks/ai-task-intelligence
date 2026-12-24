import { isAxiosError } from 'axios'
import { z } from 'zod'
import { api } from './axios'
import { decode } from './decode'

const classificationSchema = z.object({
  result: z.object({
    category: z.enum(['feature', 'bug', 'maintenance', 'documentation', 'other']),
    suggested_priority: z.enum(['low', 'medium', 'high']).nullable(),
    explanation: z.string(),
    clarification_required: z.boolean(),
    clarification_questions: z.array(z.string()),
  }),
  metadata: z.object({
    run_id: z.string(),
    provider: z.enum(['groq', 'openai']),
    model: z.string(),
    prompt_version: z.string(),
    latency_ms: z.number().nonnegative(),
    input_tokens: z.number().int().nonnegative().nullable(),
    output_tokens: z.number().int().nonnegative().nullable(),
    retry_count: z.number().int().nonnegative(),
    validation_status: z.enum(['passed', 'failed', 'not_run']),
  }),
})

const aiErrorSchema = z.object({
  run_id: z.string(),
  code: z.string(),
  message: z.string(),
  retryable: z.boolean(),
  retry_after_seconds: z.number().nonnegative().nullable().optional(),
})

export type AIProvider = 'groq' | 'openai'

export class AIRequestError extends Error {
  readonly runId: string
  readonly retryAfterSeconds: number | null

  constructor(error: z.infer<typeof aiErrorSchema>) {
    super(error.message)
    this.name = 'AIRequestError'
    this.runId = error.run_id
    this.retryAfterSeconds = error.retry_after_seconds ?? null
  }
}

export const aiApi = {
  async classify(taskId: number, provider: AIProvider) {
    try {
      return await decode(api.post<unknown>(`/ai/tasks/${taskId}/classify`, undefined, {
        params: { provider_name: provider },
        // Model fallback and DB persistence can exceed the ordinary 15-second timeout.
        timeout: 180_000,
      }), classificationSchema)
    } catch (error) {
      if (isAxiosError(error)) {
        const parsed = aiErrorSchema.safeParse(error.response?.data)
        if (parsed.success) throw new AIRequestError(parsed.data)
      }
      throw error
    }
  },
}
