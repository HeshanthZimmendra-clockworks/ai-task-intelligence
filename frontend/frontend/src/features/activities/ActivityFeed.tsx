import { Link } from 'react-router-dom'
import { Activity as ActivityIcon } from 'lucide-react'
import type { Activity } from '../../types/api'
import { dateTime } from '../../lib/format'
import { EmptyState } from '../../components/ui/States'

export function ActivityFeed({ items, compact = false }: { items: Activity[]; compact?: boolean }) {
  if (!items.length) return <EmptyState title="Your story starts here" description="Task changes and blocker updates will appear in your activity history." icon={<ActivityIcon size={24} />} />
  return <ol className="divide-y divide-slate-100">{items.map(item => <li key={item.id} className="flex min-w-0 gap-3 py-4"><span className="mt-0.5 flex h-8 w-8 shrink-0 items-center justify-center rounded-full border border-indigo-100 bg-indigo-50 text-indigo-500"><ActivityIcon size={14} aria-hidden="true" /></span>
    <div className="min-w-0 flex-1"><div className="flex flex-wrap items-start justify-between gap-2"><p className="break-words text-sm font-medium capitalize text-slate-700">{item.activity_type.toLowerCase().replaceAll('_', ' ')}</p><time dateTime={item.created_at} className="text-[11px] text-slate-400">{dateTime(item.created_at, true)}</time></div>
      <Link to={`/tasks/${item.task_id}`} className="mt-1 inline-block text-xs text-indigo-600 hover:underline">Task #{item.task_id}</Link>
      {item.description && <p className="mt-2 whitespace-pre-wrap break-words text-xs leading-5 text-slate-500">{item.description}</p>}
      {!compact && (item.old_value !== null || item.new_value !== null) && <details className="mt-2 text-xs text-slate-500"><summary className="cursor-pointer py-1">View change details</summary><dl className="mt-2 grid gap-2 rounded-lg bg-slate-50 p-3"><div><dt className="font-medium">Previous value</dt><dd className="mt-1 whitespace-pre-wrap break-all">{item.old_value ?? 'Not set'}</dd></div><div><dt className="font-medium">New value</dt><dd className="mt-1 whitespace-pre-wrap break-all">{item.new_value ?? 'Not set'}</dd></div></dl></details>}
    </div></li>)}</ol>
}
