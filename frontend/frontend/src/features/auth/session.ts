import type { User } from '../../types/api'
import { queryClient } from '../../lib/query-client'

type Snapshot = { user: User | null; reason: string; checking: boolean }
let snapshot: Snapshot = { user: null, reason: '', checking: false }
let token: string | null = null
let generation = 0
const listeners = new Set<() => void>()
function publish(next: Snapshot) { snapshot = next; listeners.forEach(listener => listener()) }
export const session = {
  subscribe(listener: () => void) { listeners.add(listener); return () => { listeners.delete(listener) } },
  getSnapshot: () => snapshot,
  getToken: () => token,
  begin() { const current = ++generation; publish({ user: null, reason: '', checking: true }); return current },
  isCurrent: (current: number) => generation === current,
  setToken(next: string, current: number) { if (generation === current) token = next },
  complete(user: User, current: number) {
    if (generation !== current) return
    if (typeof window !== 'undefined') { try { sessionStorage.setItem('task-intelligence:returning', '1') } catch { /* No credential is persisted. */ } }
    publish({ user, reason: '', checking: false })
  },
  clear(reason = '') {
    ++generation; token = null
    if (typeof window !== 'undefined') { try { sessionStorage.removeItem('task-intelligence:returning') } catch { /* Storage may be unavailable. */ } }
    void queryClient.cancelQueries()
    queryClient.clear()
    publish({ user: null, reason, checking: false })
  },
}

// Decoding exp schedules local logout only. The backend verifies authenticity.
export function tokenExpiresAt(value: string): number | null {
  try {
    const part = value.split('.')[1]
    if (!part) return null
    const payload: unknown = JSON.parse(atob(part.replace(/-/g, '+').replace(/_/g, '/')))
    return payload && typeof payload === 'object' && 'exp' in payload && typeof payload.exp === 'number' ? payload.exp * 1000 : null
  } catch { return null }
}
