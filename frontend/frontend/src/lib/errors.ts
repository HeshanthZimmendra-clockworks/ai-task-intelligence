import { isAxiosError } from 'axios'

export function errorMessage(error: unknown): string {
  if (isAxiosError(error)) {
    const message: unknown = error.response?.data?.error?.message
    if (typeof message === 'string') return message
    if (error.code === 'ECONNABORTED') return 'The server took too long to respond. Please try again.'
    if (!error.response) return 'Cannot reach the server. Check your connection and try again.'
    return `The request failed (${error.response.status}). Please try again.`
  }
  return error instanceof Error ? error.message : 'An unexpected error occurred. Please try again.'
}

export function requestId(error: unknown): string | undefined {
  if (!isAxiosError(error)) return undefined
  const id: unknown = error.response?.headers['x-request-id']
  return typeof id === 'string' ? id : undefined
}

export function validationErrors(error: unknown): { field: string; message: string }[] {
  if (!isAxiosError(error)) return []
  const details: unknown = error.response?.data?.error?.details
  if (!Array.isArray(details)) return []
  return details.flatMap((item: unknown) => {
    if (!item || typeof item !== 'object' || !('loc' in item) || !('msg' in item)) return []
    if (!Array.isArray(item.loc) || typeof item.msg !== 'string') return []
    const field = item.loc.at(-1)
    return typeof field === 'string' ? [{ field, message: item.msg }] : []
  })
}
