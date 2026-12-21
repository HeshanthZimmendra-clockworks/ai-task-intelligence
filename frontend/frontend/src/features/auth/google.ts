type Credential = { credential: string }
type GoogleIdentity = {
  initialize: (options: { client_id: string; callback: (response: Credential) => void; auto_select: boolean; ux_mode: 'popup' }) => void
  renderButton: (element: HTMLElement, options: { theme: string; size: string; shape: string; width: number; text: string }) => void
  prompt: () => void
  cancel: () => void
  disableAutoSelect: () => void
}
declare global { interface Window { google?: { accounts: { id: GoogleIdentity } } } }
let loading: Promise<GoogleIdentity> | undefined
let callback: ((credential: string) => void) | undefined
let initialized = false

export function loadGoogle(): Promise<GoogleIdentity> {
  if (window.google?.accounts.id) return Promise.resolve(window.google.accounts.id)
  if (loading) return loading
  loading = new Promise((resolve, reject) => {
    const script = document.createElement('script')
    script.src = 'https://accounts.google.com/gsi/client'
    script.async = true
    script.defer = true
    const timer = setTimeout(() => { loading = undefined; script.remove(); reject(new Error('Google sign-in took too long to load. Check your connection and retry.')) }, 15000)
    script.onload = () => {
      clearTimeout(timer)
      if (window.google?.accounts.id) resolve(window.google.accounts.id)
      else { loading = undefined; reject(new Error('Google sign-in is unavailable. Please reload and try again.')) }
    }
    script.onerror = () => { clearTimeout(timer); loading = undefined; script.remove(); reject(new Error('Google sign-in could not load. Check your connection or browser content blocker.')) }
    document.head.appendChild(script)
  })
  return loading
}

export async function initializeGoogle(onCredential: (credential: string) => void) {
  const clientId = import.meta.env.VITE_GOOGLE_CLIENT_ID
  if (!clientId) throw new Error('Google sign-in is not configured. Set the public VITE_GOOGLE_CLIENT_ID to match the backend.')
  callback = onCredential
  const google = await loadGoogle()
  if (!initialized) {
    google.initialize({ client_id: clientId, callback: result => callback?.(result.credential), auto_select: true, ux_mode: 'popup' })
    initialized = true
  }
  return google
}
