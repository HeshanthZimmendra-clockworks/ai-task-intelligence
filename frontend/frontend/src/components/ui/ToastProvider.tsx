import { useCallback, useEffect, useRef, useState } from 'react'
import type { ReactNode } from 'react'
import { CheckCircle2, AlertCircle, X } from 'lucide-react'
import { ToastContext } from './toast-context'
import type { Notice } from './toast-context'

function Toast({ notice, dismiss }: { notice: Notice; dismiss: (id: number) => void }) {
  useEffect(() => { const timer = setTimeout(() => dismiss(notice.id), 7000); return () => clearTimeout(timer) }, [notice.id, dismiss])
  return <div className={`toast toast-${notice.tone}`} role={notice.tone === 'error' ? 'alert' : 'status'}>
    {notice.tone === 'success' ? <CheckCircle2 size={19} className="shrink-0 text-emerald-600" /> : <AlertCircle size={19} className="shrink-0 text-red-600" />}
    <p className="min-w-0 flex-1 break-words text-sm">{notice.message}</p><button className="rounded p-1" aria-label="Dismiss notification" onClick={() => dismiss(notice.id)}><X size={16} /></button></div>
}

export function ToastProvider({ children }: { children: ReactNode }) {
  const [notices, setNotices] = useState<Notice[]>([])
  const counter = useRef(0)
  const notify = useCallback((message: string, tone: Notice['tone'] = 'success') => {
    setNotices(items => [...items.slice(-3), { id: ++counter.current, message, tone }])
  }, [])
  const dismiss = useCallback((id: number) => setNotices(items => items.filter(item => item.id !== id)), [])
  return <ToastContext.Provider value={notify}>{children}<div className="toast-region" aria-label="Notifications">{notices.map(notice => <Toast key={notice.id} notice={notice} dismiss={dismiss} />)}</div></ToastContext.Provider>
}
