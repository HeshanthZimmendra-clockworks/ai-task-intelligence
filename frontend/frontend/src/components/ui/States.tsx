import { AlertCircle, Inbox, RefreshCw } from 'lucide-react'
import type { ReactNode } from 'react'
import { Button } from './Button'
import { errorMessage, requestId } from '../../lib/errors'

export function EmptyState({ title, description, action, icon }: { title: string; description: string; action?: ReactNode; icon?: ReactNode }) {
  return <div className="empty-state"><div className="empty-icon">{icon ?? <Inbox size={24} aria-hidden="true" />}</div><h3>{title}</h3>
    <p>{description}</p>{action && <div className="mt-5">{action}</div>}</div>
}

export function ErrorState({ error, retry }: { error: unknown; retry?: () => void }) {
  const id = requestId(error)
  return <div className="error-state" role="alert"><AlertCircle className="shrink-0" size={20} aria-hidden="true" /><div className="min-w-0 flex-1"><h3>Something needs attention</h3>
    <p className="mt-1 break-words text-sm">{errorMessage(error)}</p>{id && <p className="mt-2 break-all text-xs">Reference: {id}</p>}
    {retry && <Button variant="secondary" onClick={retry} className="mt-3"><RefreshCw size={14} aria-hidden="true" />Try again</Button>}</div></div>
}

export function Skeleton({ className = '' }: { className?: string }) {
  return <div aria-hidden="true" className={`skeleton ${className}`} />
}

export function PageSkeleton() {
  return <div role="status" aria-label="Loading page" className="space-y-6"><span className="sr-only">Loading…</span><Skeleton className="h-10 w-48" />
    <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">{[0, 1, 2, 3].map(i => <Skeleton key={i} className="h-32" />)}</div><Skeleton className="h-72" /></div>
}
