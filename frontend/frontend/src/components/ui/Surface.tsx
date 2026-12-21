import type { ReactNode } from 'react'

export function Card({ children, className = '' }: { children: ReactNode; className?: string }) {
  return <section className={`card ${className}`}>{children}</section>
}

export function PageHeading({ eyebrow, title, description, action }: { eyebrow?: string; title: string; description: string; action?: ReactNode }) {
  return <div className="page-heading"><div>{eyebrow && <p className="eyebrow">{eyebrow}</p>}
    <h1>{title}</h1><p className="mt-2 max-w-2xl text-sm leading-6 text-slate-500">{description}</p></div>
    {action && <div className="flex shrink-0 flex-wrap gap-2">{action}</div>}</div>
}

export function Field({ label, htmlFor, error, hint, children }: { label: string; htmlFor: string; error?: string; hint?: string; children: ReactNode }) {
  return <div className="field"><label htmlFor={htmlFor}>{label}</label>{children}
    {hint && <p id={`${htmlFor}-hint`} className="text-xs leading-5 text-slate-500">{hint}</p>}
    {error && <p id={`${htmlFor}-error`} className="text-sm text-red-700" role="alert">{error}</p>}</div>
}

export function Progress({ value }: { value: number }) {
  return <div className="flex min-w-24 items-center gap-3"><div role="progressbar" aria-label="Task progress" aria-valuemin={0} aria-valuemax={100} aria-valuenow={value} className="h-1.5 flex-1 overflow-hidden rounded-full bg-slate-100">
    <div className="h-full rounded-full bg-indigo-500" style={{ width: `${Math.min(100, Math.max(0, value))}%` }} /></div><span className="text-xs tabular-nums text-slate-500">{value}%</span></div>
}

export function Pagination({ page, totalPages, total, busy, onChange }: { page: number; totalPages: number; total: number; busy?: boolean; onChange: (page: number) => void }) {
  return <nav aria-label="Pagination" className="pagination"><span className="text-sm text-slate-500">{total.toLocaleString()} results · Page {page} of {Math.max(1, totalPages)}</span>
    <div className="flex gap-2"><button className="btn btn-secondary" disabled={page <= 1 || busy} onClick={() => onChange(page - 1)}>Previous</button>
      <button className="btn btn-secondary" disabled={page >= totalPages || busy} onClick={() => onChange(page + 1)}>Next</button></div></nav>
}
