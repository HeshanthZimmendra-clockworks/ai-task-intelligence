import { useEffect } from 'react'
import type { ReactNode } from 'react'
import { useAuth } from './useAuth'
import { session, tokenExpiresAt } from './session'

export function AuthProvider({ children }: { children: ReactNode }) {
  const { user } = useAuth()
  useEffect(() => {
    const token = session.getToken()
    if (!user || !token) return
    const expires = tokenExpiresAt(token)
    if (!expires) { session.clear('Please sign in again. The session expiry could not be read.'); return }
    const expire = () => { if (Date.now() >= expires) session.clear('Your session expired. Please sign in again.') }
    const timer = setTimeout(expire, Math.max(0, expires - Date.now()))
    const check = () => { if (document.visibilityState === 'visible') expire() }
    document.addEventListener('visibilitychange', check)
    return () => { clearTimeout(timer); document.removeEventListener('visibilitychange', check) }
  }, [user])
  return children
}
