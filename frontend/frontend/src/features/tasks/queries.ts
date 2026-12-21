import { useMutation } from '@tanstack/react-query'
import { tasksApi } from '../../api/tasks.api'
import { useApiQuery, useRefreshWorkspace } from '../../hooks/useApiQuery'
import { useToast } from '../../components/ui/toast-context'
import type { TaskInput, TaskQuery } from '../../types/api'

export function useTasks(params: TaskQuery) { return useApiQuery(['tasks', params], signal => tasksApi.list(params, signal)) }
export function useTask(id: number | null) { return useApiQuery(['task', id], signal => tasksApi.detail(id!, signal), id !== null) }
export function useTaskActions() {
  const refresh = useRefreshWorkspace()
  const notify = useToast()
  const create = useMutation({ mutationFn: tasksApi.create, onSuccess: async () => { notify('Task created.'); await refresh() } })
  const update = useMutation({ mutationFn: ({ id, body }: { id: number; body: Partial<TaskInput> }) => tasksApi.update(id, body), onSuccess: async () => { notify('Task updated.'); await refresh() } })
  const remove = useMutation({ mutationFn: tasksApi.remove, onSuccess: async (_result, id) => { notify('Task deleted.'); await refresh(id) } })
  return { create, update, remove }
}
