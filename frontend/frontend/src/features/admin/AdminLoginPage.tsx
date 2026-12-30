import { useState, useSyncExternalStore } from 'react'
import type { FormEvent } from 'react'
import { Link, Navigate } from 'react-router-dom'
import { adminApi } from '../../api/admin.api'
import { Brand } from '../../components/layout/Navigation'
import { Button } from '../../components/ui/Button'
import { Card, Field } from '../../components/ui/Surface'
import { ErrorState } from '../../components/ui/States'
import { adminSession } from './admin-session'

export default function AdminLoginPage() {
  const admin = useSyncExternalStore(adminSession.subscribe, adminSession.getSnapshot)
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [busy, setBusy] = useState(false)
  const [error, setError] = useState<unknown>(null)

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault()
    if (busy) return
    setBusy(true); setError(null)
    try {
      const response = await adminApi.login(email.trim(), password)
      adminSession.set({ ...response.admin, token: response.access_token })
    } catch (failure) { setError(failure) }
    finally { setPassword(''); setBusy(false) }
  }
  if (admin) return <Navigate to="/admin" replace />
  return <main className="flex min-h-screen items-center justify-center bg-slate-50 p-6"><div className="w-full max-w-md space-y-8"><Brand />
    <Card><h1 className="text-2xl font-semibold">Administrator sign-in</h1><p className="mt-3 text-sm leading-6 text-slate-500">Manage requests to access Task Intelligence.</p>
      <form onSubmit={event => { void submit(event) }} className="mt-6 space-y-5">
        <Field label="Admin email" htmlFor="admin-email"><input id="admin-email" type="email" autoComplete="username" required maxLength={255} value={email} onChange={event => setEmail(event.target.value)} disabled={busy} /></Field>
        <Field label="Password" htmlFor="admin-password"><input id="admin-password" type="password" autoComplete="current-password" required maxLength={1024} value={password} onChange={event => setPassword(event.target.value)} disabled={busy} /></Field>
        {error != null && <ErrorState error={error} />}
        <Button type="submit" busy={busy} className="w-full">Sign in as administrator</Button>
      </form><p className="mt-5 text-xs leading-5 text-slate-500">Admin sessions expire after 30 minutes. Reloading this tab requires signing in again.</p>
    </Card><Link className="text-sm text-indigo-600" to="/login">Back to user sign-in</Link>
  </div></main>
}
