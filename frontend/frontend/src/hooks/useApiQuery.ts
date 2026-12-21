import { useQuery, useQueryClient } from '@tanstack/react-query'
import { useAuth } from '../features/auth/useAuth'

export function useApiQuery<T>(key: readonly unknown[], load: (signal: AbortSignal) => Promise<T>, enabled = true) {
  const { user } = useAuth()
  return useQuery({ queryKey: ['workspace', user?.id, ...key], queryFn: ({ signal }) => load(signal), enabled: !!user && enabled })
}

export function useRefreshWorkspace() {
  const client = useQueryClient()
  const { user } = useAuth()
  return async (deletedTaskId?: number) => {
    // Leave the removed task visible until navigation; never refetch a just-deleted resource.
    if (deletedTaskId !== undefined) {
      await client.invalidateQueries({ queryKey: ['workspace', user?.id], refetchType: 'none', predicate: query =>
        ['task', 'blockers', 'task-activities'].includes(String(query.queryKey[2])) && query.queryKey[3] === deletedTaskId })
    }
    await client.invalidateQueries({ queryKey: ['workspace', user?.id], predicate: query =>
      deletedTaskId === undefined || !(['task', 'blockers', 'task-activities'].includes(String(query.queryKey[2])) && query.queryKey[3] === deletedTaskId) })
  }
}
