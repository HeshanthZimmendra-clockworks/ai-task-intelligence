import { useState } from 'react'
import { Link, useNavigate, useParams } from 'react-router-dom'
import { ArrowLeft, Pencil, Trash2 } from 'lucide-react'
import { activitiesApi } from '../../api/activities.api'
import { useApiQuery } from '../../hooks/useApiQuery'
import { Card, Field, PageHeading, Progress } from '../../components/ui/Surface'
import { Button } from '../../components/ui/Button'
import { ConfirmDialog } from '../../components/ui/Dialog'
import { ErrorState, PageSkeleton } from '../../components/ui/States'
import { dateTime, validId } from '../../lib/format'
import { useTask, useTaskActions } from './queries'
import { PriorityBadge, StatusBadge } from './TaskBadges'
import { TaskEditor } from './TaskEditor'
import { ActivityFeed } from '../activities/ActivityFeed'
import { BlockerPanel } from '../blockers/BlockerPanel'
import { TaskClassificationPanel } from '../ai-insights/TaskClassificationPanel'
import NotFoundPage from '../../pages/NotFoundPage'

export default function TaskDetailPage() {
  const { taskId } = useParams()
  const id = validId(taskId)
  const navigate = useNavigate()
  const query = useTask(id)
  const [edit, setEdit] = useState(false)
  const [deleting, setDeleting] = useState(false)
  const [limit, setLimit] = useState(20)
  const history = useApiQuery(['task-activities', id, limit], signal => activitiesApi.task(id!, limit, signal), id !== null)
  const { remove } = useTaskActions()
  if (!id) return <NotFoundPage />
  if (query.isPending) return <PageSkeleton />
  if (query.isError) return <ErrorState error={query.error} retry={() => { void query.refetch() }} />
  const task = query.data
  return <div className="space-y-6"><Link className="mb-2 inline-flex min-h-11 items-center gap-2 text-xs text-slate-500 hover:text-indigo-600" to="/tasks"><ArrowLeft size={15} />Back to tasks</Link>
    <PageHeading eyebrow={`Task #${task.id}`} title={task.title} description={`Created ${dateTime(task.created_at)} · Updated ${dateTime(task.updated_at, true)}`} action={<><Button variant="secondary" onClick={() => setEdit(true)}><Pencil size={15} />Edit task</Button><Button variant="ghost" onClick={() => { remove.reset(); setDeleting(true) }}><Trash2 size={15} />Delete</Button></>} />
    <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1.6fr)_minmax(0,1fr)]"><div className="min-w-0 space-y-6"><Card><div className="mb-6 flex flex-wrap gap-2"><StatusBadge status={task.status} /><PriorityBadge priority={task.priority} /></div><h2 className="section-title">Description</h2><p className="mt-3 whitespace-pre-wrap break-words text-sm leading-7 text-slate-600">{task.description || 'No description added.'}</p>
      <div className="mt-7 border-t border-slate-100 pt-5"><h2 className="section-title mb-4">Progress</h2><Progress value={task.progress_percentage} /></div>
      <dl className="mt-6 grid gap-5 border-t border-slate-100 pt-5 sm:grid-cols-3">{[['Due date', task.due_date], ['Started', task.started_at], ['Completed', task.completed_at]].map(([label, value]) => <div key={label}><dt className="text-xs text-slate-400">{label}</dt><dd className="mt-2 text-sm text-slate-700">{value ? dateTime(value, true) : 'Not set'}</dd></div>)}</dl></Card>
      <Card><div className="mb-5 flex flex-wrap items-end justify-between gap-3"><h2 className="section-title">Task history</h2><Field label="Show latest" htmlFor="task-history-limit"><select id="task-history-limit" className="input" value={limit} onChange={e => setLimit(Number(e.target.value))}><option value={20}>20 updates</option><option value={50}>50 updates</option><option value={100}>100 updates</option></select></Field></div>{history.isPending ? <PageSkeleton /> : history.isError ? <ErrorState error={history.error} retry={() => { void history.refetch() }} /> : <ActivityFeed items={history.data} />}</Card></div>
      <div className="min-w-0 space-y-6"><Card><h2 className="section-title mb-4">Blockers</h2><BlockerPanel key={id} taskId={id} /></Card><Card><h2 className="section-title mb-4">AI classification</h2><TaskClassificationPanel key={`${task.id}:${task.updated_at}`} taskId={task.id} /></Card></div></div>
    <TaskEditor key={edit ? 'edit' : 'closed'} open={edit} onClose={() => setEdit(false)} task={task} />
    <ConfirmDialog open={deleting} title="Delete this task?" description="This permanently deletes the task and its blockers, activity history, and stored insights. This cannot be undone." busy={remove.isPending} onClose={() => { setDeleting(false); remove.reset() }} onConfirm={() => remove.mutate(id, { onSuccess: () => navigate('/tasks', { replace: true }) })} error={remove.error ? <ErrorState error={remove.error} /> : undefined} /></div>
}
