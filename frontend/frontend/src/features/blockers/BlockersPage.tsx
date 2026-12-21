import { useSearchParams, Link } from 'react-router-dom'
import { Card, Field, PageHeading, Pagination } from '../../components/ui/Surface'
import { EmptyState, ErrorState, Skeleton } from '../../components/ui/States'
import { validId } from '../../lib/format'
import { useTasks, useTask } from '../tasks/queries'
import { BlockerPanel } from './BlockerPanel'

export default function BlockersPage() {
  const [params, setParams] = useSearchParams()
  const id = validId(params.get('task_id') ?? undefined)
  const rawPage = Number(params.get('page') ?? 1)
  const page = Number.isSafeInteger(rawPage) && rawPage > 0 ? rawPage : 1
  const search = params.get('search')?.slice(0, 150) ?? ''
  const tasks = useTasks({ search: search || undefined, page, page_size: 20, sort_by: 'title', sort_order: 'asc' })
  const task = useTask(id)
  const change = (key: string, value: string) => setParams(previous => { const next = new URLSearchParams(previous); if (value) next.set(key, value); else next.delete(key); if (key === 'search') next.delete('page'); return next })
  return <div className="space-y-6"><PageHeading eyebrow="Clear the path" title="Blockers" description="Find a task, then track what it needs to move forward." />
    <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1fr)_minmax(0,1.4fr)]"><Card><h2 className="section-title mb-5">Choose a task</h2><form onSubmit={e => { e.preventDefault(); change('search', String(new FormData(e.currentTarget).get('search') ?? '').trim()) }}>
      <Field label="Find tasks" htmlFor="blocker-search"><div className="flex gap-2"><input key={search} id="blocker-search" name="search" className="input" defaultValue={search} maxLength={150} placeholder="Search tasks…" /><button className="btn btn-secondary" type="submit">Search</button></div></Field></form>
      <div className="mt-4">{tasks.isPending ? <Skeleton className="h-44" /> : tasks.isError ? <ErrorState error={tasks.error} retry={() => { void tasks.refetch() }} /> : <>{tasks.data.items.length ? <ul className="max-h-[440px] space-y-1 overflow-y-auto">{tasks.data.items.map(item => <li key={item.id}><button className={`w-full rounded-lg border p-3 text-left text-sm ${id === item.id ? 'border-indigo-200 bg-indigo-50 text-indigo-800' : 'border-transparent hover:bg-slate-50'}`} aria-pressed={id === item.id} onClick={() => change('task_id', String(item.id))}><span className="block break-words font-medium">{item.title}</span><span className="mt-1 block text-xs text-slate-400">#{item.id}</span></button></li>)}</ul> : <EmptyState title="No matching tasks" description="Create a task or adjust your search to find one." />}
        <div className="mt-4 border-t border-slate-100 pt-4"><Pagination page={page} total={tasks.data.total} totalPages={tasks.data.total_pages} onChange={next => change('page', String(next))} busy={tasks.isFetching} /></div></>}</div></Card>
      <Card>{!id ? <EmptyState title="What’s in the way?" description="Select a task to see its blockers, add context, or mark an issue resolved." /> : task.isPending ? <Skeleton className="h-44" /> : task.isError ? <ErrorState error={task.error} retry={() => { void task.refetch() }} /> : <><h2 className="section-title mb-2 break-words">{task.data.title}</h2><Link className="mb-5 inline-block text-xs text-indigo-600 hover:underline" to={`/tasks/${id}`}>View task details →</Link><BlockerPanel key={id} taskId={id} /></>}</Card></div></div>
}
