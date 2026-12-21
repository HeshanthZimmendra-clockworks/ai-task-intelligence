import type { AxiosResponse } from 'axios'
import type { ZodType } from 'zod'

export async function decode<T>(request: Promise<AxiosResponse<unknown>>, schema: ZodType<T>): Promise<T> {
  const response = await request
  const result = schema.safeParse(response.data)
  if (!result.success) throw new Error('The server returned an unexpected response. Please contact support with the request details.')
  return result.data
}
