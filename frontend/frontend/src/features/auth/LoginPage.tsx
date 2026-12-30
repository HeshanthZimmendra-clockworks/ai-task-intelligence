import { useEffect, useRef, useState } from 'react'
import { Link, Navigate, useLocation } from 'react-router-dom'
import { ArrowRight, CheckCircle2, Layers3, ShieldCheck } from 'lucide-react'
import { Brand } from '../../components/layout/Navigation'
import { Button } from '../../components/ui/Button'
import { ErrorState } from '../../components/ui/States'
import { authApi } from '../../api/auth.api'
import { initializeGoogle } from './google'
import { session } from './session'
import { useAuth } from './useAuth'

export default function LoginPage() {
  const { user, reason, checking } = useAuth()
  const [error, setError] = useState<unknown>(null)
  const [attempt, setAttempt] = useState(0)
  const [ready, setReady] = useState(false)
  const button = useRef<HTMLDivElement>(null)
  const pending = useRef(false)
  const location = useLocation()
  const from: unknown = location.state?.from
  const destination = typeof from === 'string' && from.startsWith('/') && !from.startsWith('//') && !from.startsWith('/login') ? from : '/'
  useEffect(() => {
    let active = true
    let observer: ResizeObserver | undefined
    const signIn = async (credential: string) => {
      if (!active || pending.current) return
      pending.current = true
      const generation = session.begin()
      setError(null)
      try {
        const response = await authApi.login(credential)
        if (!session.isCurrent(generation)) return
        session.setToken(response.access_token, generation)
        const currentUser = await authApi.me()
        if (!currentUser.is_active) throw new Error('Your account is inactive.')
        session.complete(currentUser, generation)
      } catch (failure) {
        if (session.isCurrent(generation)) session.clear()
        if (active) setError(failure)
      } finally { pending.current = false }
    }
    void initializeGoogle(credential => { void signIn(credential) }).then(google => {
      if (!active || !button.current) return
      const host = button.current
      let lastWidth = 0
      const renderButton = () => {
        const width = Math.floor(Math.min(320, host.clientWidth))
        if (width < 200 || width === lastWidth) return
        lastWidth = width
        host.replaceChildren()
        google.renderButton(host, { theme: 'outline', size: 'large', shape: 'rectangular', width, text: 'continue_with' })
      }
      renderButton()
      observer = new ResizeObserver(renderButton)
      observer.observe(host)
      setReady(true)
      // Browsers may decline One Tap; the sign-in button remains available.
      try { if (sessionStorage.getItem('task-intelligence:returning')) google.prompt() } catch { /* Storage may be unavailable. */ }
    }).catch(failure => { if (active) setError(failure) })
    return () => { active = false; observer?.disconnect(); window.google?.accounts.id.cancel() }
  }, [attempt])
  if (user) return <Navigate to={destination} replace />
  return <main className="login-page"><div className="login-story"><Brand /><div className="my-auto py-12"><span className="eyebrow text-indigo-500">Less noise. More momentum.</span>
    <h2 className="mt-5 max-w-lg text-4xl font-bold leading-tight tracking-tight sm:text-5xl">Your work, with<br /><span className="text-indigo-600">a clearer direction.</span></h2>
    <p className="mt-6 max-w-md text-base leading-7 text-slate-500">Bring tasks, progress, and blockers into one calm workspace. See what matters, and make your next move.</p>
    <div className="mt-10 space-y-5">{[[Layers3, 'Everything in one place', 'Organize priorities without losing the bigger picture.'], [CheckCircle2, 'Progress you can see', 'Track the work that moves you forward.'], [ShieldCheck, 'A workspace of your own', 'Your tasks and activity stay tied to your account.']].map(([Icon, title, text]) => {
      const FeatureIcon = Icon as typeof Layers3
      return <div className="flex gap-4" key={String(title)}><div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-white text-indigo-500 shadow-sm"><FeatureIcon size={20} aria-hidden="true" /></div><div><h2 className="text-sm font-semibold">{String(title)}</h2><p className="mt-1 text-xs leading-5 text-slate-500">{String(text)}</p></div></div>
    })}</div></div><p className="text-xs text-slate-400">Task Intelligence · Built for focused work</p></div>
    <div className="login-panel"><div className="min-w-0 w-full max-w-sm"><div className="mb-12 lg:hidden"><Brand /></div><div className="mb-6 flex h-11 w-11 items-center justify-center rounded-xl border border-indigo-100 bg-indigo-50 text-indigo-600"><ArrowRight size={22} /></div>
      <h1 className="text-2xl font-semibold tracking-tight text-slate-900">Welcome to your workspace</h1><p className="mt-3 text-sm leading-6 text-slate-500">Sign in with Google to request access. An administrator must approve your account once before you can enter. Rejected requests are final.</p>
      {reason && <p className="info-banner mt-5" role="status">{reason}</p>}
      <div ref={button} className={`mt-8 min-h-11 ${checking ? 'pointer-events-none opacity-50' : ''}`} aria-busy={checking} />
      {!ready && !error && <p className="text-sm text-slate-500" role="status">Loading Google sign-in…</p>}
      {checking && <p className="mt-3 text-sm text-indigo-600" role="status">Verifying your account…</p>}
      {error != null && <div className="mt-5"><ErrorState error={error} retry={() => { setError(null); setReady(false); setAttempt(value => value + 1) }} /></div>}
      <p className="mt-8 border-t border-slate-100 pt-6 text-xs leading-6 text-slate-400">Your session is kept in this tab’s memory. After a reload, Google may ask you to sign in again.</p>
      <Button variant="ghost" className="mt-4 px-0 text-xs" onClick={() => window.location.reload()}>Having trouble? Reload sign-in</Button>
      <p className="mt-4"><Link to="/admin/login" className="text-xs text-indigo-600">Administrator sign-in</Link></p>
    </div></div></main>
}
