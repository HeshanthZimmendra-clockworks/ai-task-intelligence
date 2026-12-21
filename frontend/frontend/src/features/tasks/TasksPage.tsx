import { useState } from 'react'
import { useSearchParams } from 'react-router-dom'
import { Plus, Search, SlidersHorizontal } from 'lucide-react'
import { Button } from '../../components/ui/Button'
import { Card, Field, PageHeading, Pagination } from '../../components/ui/Surface'
import { EmptyState, ErrorState, PageSkeleton } from '../../components/ui/States'
import { priorities, prioritySchema, statuses, statusSchema } from '../../types/api'
import type { TaskQuery } from '../../types/api'
import { priorityLabels, statusLabels } from '../../lib/format'
import { useTasks } from './queries'
import { TaskEditor } from './TaskEditor'
import { TaskTable } from './TaskTable'

export default function TasksPage() {
  const [searchParams, setSearchParams] = useSearchParams()
  const [editorOpen, setEditorOpen] = useState(false)
  const search = searchParams.get('search')?.slice(0, 150) ?? ''
  const rawPage = Number(searchParams.get('page') ?? 1)
  const page = Number.isSafeInteger(rawPage) && rawPage > 0 ? rawPage : 1
  const status = statusSchema.safeParse(searchParams.get('task_status'))
  const priority = prioritySchema.safeParse(searchParams.get('priority'))
  const rawSort = searchParams.get('sort_by')
  const sort: TaskQuery['sort_by'] = rawSort === 'due_date' || rawSort === 'title' || rawSort === 'priority' || rawSort === 'status' ? rawSort : 'created_at'
  const order = searchParams.get('sort_order') === 'asc' ? 'asc' : 'desc'
  const params: TaskQuery = { search: search || undefined, task_status: status.success ? status.data : undefined, priority: priority.success ? priority.data : undefined, page, page_size: 20, sort_by: sort, sort_order: order }
  const query = useTasks(params)
  const setFilter = (key: string, value: string) => { setSearchParams(previous => { const next = new URLSearchParams(previous); if (value) next.set(key, value); else next.delete(key); if (key !== 'page') next.delete('page'); return next }) }
  return <div className="space-y-6"><PageHeading eyebrow="Your next move" title="My tasks" description="Keep your priorities organized and your progress in view." action={<Button onClick={() => setEditorOpen(true)}><Plus size={17} />Create task</Button>} />
    <Card><form className="flex flex-wrap items-end gap-4" onSubmit={e => { e.preventDefault(); const data = new FormData(e.currentTarget); setFilter('search', String(data.get('search') ?? '').trim()) }}>
      <div className="min-w-0 flex-1 basis-52"><Field label="Search tasks" htmlFor="task-search"><div className="flex gap-2"><input key={search} id="task-search" name="search" className="input" defaultValue={search} maxLength={150} placeholder="Search title or description…" /><Button variant="secondary" type="submit" aria-label="Search tasks"><Search size={18} /></Button></div></Field></div>
      <Field label="Status" htmlFor="filter-status"><select id="filter-status" className="input" value={params.task_status ?? ''} onChange={e => setFilter('task_status', e.target.value)}><option value="">All statuses</option>{statuses.map(item => <option key={item} value={item}>{statusLabels[item]}</option>)}</select></Field>
      <Field label="Priority" htmlFor="filter-priority"><select id="filter-priority" className="input" value={params.priority ?? ''} onChange={e => setFilter('priority', e.target.value)}><option value="">All priorities</option>{priorities.map(item => <option key={item} value={item}>{priorityLabels[item]}</option>)}</select></Field>
      <Field label="Sort by" htmlFor="filter-sort"><select id="filter-sort" className="input" value={sort} onChange={e => setFilter('sort_by', e.target.value)}><option value="created_at">Created date</option><option value="due_date">Due date</option><option value="title">Title</option><option value="priority">Priority</option><option value="status">Status</option></select></Field>
      <Field label="Order" htmlFor="filter-order"><select id="filter-order" className="input" value={order} onChange={e => setFilter('sort_order', e.target.value)}><option value="desc">Descending</option><option value="asc">Ascending</option></select></Field>
      {searchParams.size > 0 && <Button variant="ghost" onClick={() => setSearchParams({})}><SlidersHorizontal size={16} />Reset</Button>}</form></Card>
    {query.isPending ? <PageSkeleton /> : query.isError ? <ErrorState error={query.error} retry={() => { void query.refetch() }} /> : <Card>
      <div className="mb-5 flex items-center justify-between gap-2"><h2 className="section-title">All tasks <span className="ml-2 font-normal text-slate-400">{query.data.total}</span></h2>{query.isFetching && <span className="text-xs text-slate-400" role="status">Refreshing…</span>}</div>
      {query.data.items.length ? <TaskTable tasks={query.data.items} /> : <EmptyState title={query.data.total ? 'No tasks on this page' : searchParams.size ? 'No matching tasks' : 'No tasks yet'} description={searchParams.size ? 'Try changing your filters or returning to the first page.' : 'Create your first task to start making progress.'} action={<Button variant="secondary" onClick={() => query.data.total ? setFilter('page', '1') : searchParams.size ? setSearchParams({}) : setEditorOpen(true)}>{query.data.total ? 'Go to first page' : searchParams.size ? 'Clear filters' : 'Create task'}</Button>} />}
      <div className="mt-5 border-t border-slate-100 pt-5"><Pagination page={page} total={query.data.total} totalPages={query.data.total_pages} onChange={next => setFilter('page', String(next))} busy={query.isFetching} /></div></Card>}
    <TaskEditor key={editorOpen ? 'open' : 'closed'} open={editorOpen} onClose={() => setEditorOpen(false)} /></div>
}
