import { queryClient } from '../../lib/query-client'

type AdminSession = { id: number; email: string; token: string } | null
let current: AdminSession = null
const listeners = new Set<() => void>()

export const adminSession = {
  subscribe(listener: () => void) { listeners.add(listener); return () => { listeners.delete(listener) } },
  getSnapshot: () => current,
  set(next: NonNullable<AdminSession>) { current = next; listeners.forEach(listener => listener()) },
  clear() {
    current = null
    void queryClient.cancelQueries({ queryKey: ['admin'] })
    queryClient.removeQueries({ queryKey: ['admin'] })
    listeners.forEach(listener => listener())
  },
}
