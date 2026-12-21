import { lazy, Suspense, useState } from 'react'
import { Link } from 'react-router-dom'
import { AlertTriangle, ArrowRight, CheckCircle2, Clock3, ListTodo, Plus, RefreshCw } from 'lucide-react'
import { dashboardApi } from '../../api/dashboard.api'
import { activitiesApi } from '../../api/activities.api'
import { useApiQuery, useRefreshWorkspace } from '../../hooks/useApiQuery'
import { useAuth } from '../auth/useAuth'
import { useTasks } from '../tasks/queries'
import { TaskTable } from '../tasks/TaskTable'
import { TaskEditor } from '../tasks/TaskEditor'
import { ActivityFeed } from '../activities/ActivityFeed'
import { Card, PageHeading, Progress } from '../../components/ui/Surface'
import { Button } from '../../components/ui/Button'
import { EmptyState, ErrorState, Skeleton } from '../../components/ui/States'
import { priorityLabels, statusLabels } from '../../lib/format'

const DistributionChart = lazy(() => import('../../components/charts/DistributionChart'))
const statusColors = ['#a5b4fc', '#6366f1', '#fbbf24', '#34d399', '#cbd5e1']
const priorityColors = ['#cbd5e1', '#a5b4fc', '#818cf8', '#4f46e5']

export default function DashboardPage() {
  const { user } = useAuth()
  const [create, setCreate] = useState(false)
  const summary = useApiQuery(['summary'], dashboardApi.summary)
  const status = useApiQuery(['status-breakdown'], dashboardApi.statuses)
  const priority = useApiQuery(['priority-breakdown'], dashboardApi.priorities)
  const recent = useTasks({ page_size: 5, sort_by: 'created_at', sort_order: 'desc' })
  const activities = useApiQuery(['activities', 5], signal => activitiesApi.recent(5, signal))
  const overdue = useApiQuery(['overdue', 1, 5], signal => dashboardApi.overdue(1, 5, signal))
  const refresh = useRefreshWorkspace()
  const firstName = user?.full_name.trim().split(/\s+/)[0] || 'there'
  return <div className="space-y-6"><PageHeading eyebrow="Your workspace at a glance" title={`Let’s make progress, ${firstName}.`} description="A clear picture of your work, so you can focus on what comes next." action={<><Button variant="secondary" onClick={() => { void refresh() }} aria-label="Refresh dashboard"><RefreshCw size={16} /></Button><Button onClick={() => setCreate(true)}><Plus size={17} />Create task</Button></>} />
    {summary.isPending ? <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4" role="status" aria-label="Loading metrics">{[0, 1, 2, 3].map(i => <Skeleton key={i} className="h-36" />)}</div> : summary.isError ? <ErrorState error={summary.error} retry={() => { void summary.refetch() }} /> : <>
      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">{[
        { title: 'Total tasks', value: summary.data.total_tasks, icon: ListTodo, color: 'bg-indigo-50 text-indigo-600', note: 'Everything in your workspace' },
        { title: 'In progress', value: summary.data.in_progress_tasks, icon: Clock3, color: 'bg-blue-50 text-blue-600', note: 'Moving in the right direction' },
        { title: 'Completed', value: summary.data.completed_tasks, icon: CheckCircle2, color: 'bg-emerald-50 text-emerald-600', note: `${summary.data.completion_rate}% completion rate` },
        { title: 'Overdue', value: summary.data.overdue_tasks, icon: AlertTriangle, color: 'bg-amber-50 text-amber-600', note: 'Past their due date' },
      ].map(({ title, value, icon: Icon, color, note }) => <Card key={title}><div className="flex items-center justify-between"><p className="text-xs font-medium text-slate-500">{title}</p><span className={`rounded-lg p-2 ${color}`}><Icon size={17} aria-hidden="true" /></span></div><p className="metric-value">{value.toLocaleString()}</p><p className="mt-2 text-[11px] text-slate-400">{note}</p></Card>)}</div>
      <Card><dl className="grid grid-cols-2 gap-x-6 gap-y-5 sm:grid-cols-3 xl:grid-cols-5">{[
        ['To do', summary.data.todo_tasks], ['Blocked tasks', summary.data.blocked_tasks], ['Cancelled', summary.data.cancelled_tasks], ['Unresolved blockers', summary.data.unresolved_blockers], ['Average progress', `${summary.data.average_progress}%`],
      ].map(([label, value]) => <div key={label}><dt className="text-xs text-slate-500">{label}</dt><dd className="mt-2 text-lg font-semibold tabular-nums text-slate-800">{value}</dd></div>)}</dl></Card></>}
    <div className="grid gap-6 lg:grid-cols-2"><Card><h2 className="section-title">Task status</h2><p className="mt-1 text-xs text-slate-400">How your current workload is distributed</p><div className="mt-4">{status.isPending ? <Skeleton className="h-64" /> : status.isError ? <ErrorState error={status.error} retry={() => { void status.refetch() }} /> : <Suspense fallback={<Skeleton className="h-64" />}><DistributionChart label="Task counts by status; exact counts are listed below" items={status.data.map((item, i) => ({ name: statusLabels[item.status], count: item.count, color: statusColors[i % statusColors.length] }))} /></Suspense>}</div></Card>
      <Card><h2 className="section-title">Priority breakdown</h2><p className="mt-1 text-xs text-slate-400">Where your attention is needed</p><div className="mt-4">{priority.isPending ? <Skeleton className="h-64" /> : priority.isError ? <ErrorState error={priority.error} retry={() => { void priority.refetch() }} /> : <Suspense fallback={<Skeleton className="h-64" />}><DistributionChart kind="bar" label="Task counts by priority; exact counts are listed below" items={priority.data.map((item, i) => ({ name: priorityLabels[item.priority], count: item.count, color: priorityColors[i % priorityColors.length] }))} /></Suspense>}</div></Card></div>
    <div className="grid items-start gap-6 xl:grid-cols-[minmax(0,1.8fr)_minmax(0,1fr)]"><Card><div className="mb-5 flex items-center justify-between gap-3"><h2 className="section-title">Recent tasks</h2><Link className="inline-flex min-h-11 items-center gap-1 text-xs text-indigo-600 hover:underline" to="/tasks">All tasks<ArrowRight size={13} /></Link></div>{recent.isPending ? <Skeleton className="h-56" /> : recent.isError ? <ErrorState error={recent.error} retry={() => { void recent.refetch() }} /> : recent.data.items.length ? <TaskTable tasks={recent.data.items} /> : <EmptyState title="A fresh start" description="Your next idea, project, or small win starts with a task." action={<Button variant="secondary" onClick={() => setCreate(true)}><Plus size={15} />Create your first task</Button>} />}</Card>
      <Card><div className="flex items-center justify-between gap-3"><h2 className="section-title">Recent activity</h2><Link className="inline-flex min-h-11 items-center text-xs text-indigo-600 hover:underline" to="/activities">View all</Link></div>{activities.isPending ? <Skeleton className="mt-4 h-56" /> : activities.isError ? <ErrorState error={activities.error} retry={() => { void activities.refetch() }} /> : <ActivityFeed items={activities.data} compact />}</Card></div>
    <div className="grid gap-6 lg:grid-cols-2"><Card><h2 className="section-title">Needs attention</h2><p className="mt-1 text-xs text-slate-400">Your earliest overdue tasks</p>{overdue.isPending ? <Skeleton className="mt-5 h-32" /> : overdue.isError ? <ErrorState error={overdue.error} retry={() => { void overdue.refetch() }} /> : overdue.data.items.length ? <><ul className="mt-4 divide-y divide-slate-100">{overdue.data.items.map(task => <li key={task.id}><Link to={`/tasks/${task.id}`} className="flex min-h-11 items-center justify-between gap-3 py-3 text-sm text-slate-700 hover:text-indigo-600"><span className="break-words">{task.title}</span><ArrowRight size={15} className="shrink-0" /></Link></li>)}</ul><Link to="/overdue" className="mt-3 inline-flex min-h-11 items-center text-xs text-indigo-600 hover:underline">View all {overdue.data.total} overdue tasks →</Link></> : <EmptyState title="No overdue tasks" description="Your deadlines are looking clear." />}</Card>
      <Card><h2 className="section-title">Completion overview</h2><p className="mt-1 text-xs text-slate-400">Completed tasks as a share of all your tasks</p>{summary.data ? <><p className="metric-value mt-7">{summary.data.completion_rate}%</p><div className="mt-5"><Progress value={summary.data.completion_rate} /></div><p className="mt-5 text-xs leading-6 text-slate-500">{summary.data.completed_tasks} completed out of {summary.data.total_tasks} tasks. Cancelled tasks are included in the total.</p><Link className="mt-5 inline-flex min-h-11 items-center text-xs text-indigo-600 hover:underline" to="/blockers">Review outstanding blockers →</Link></> : summary.isError ? <ErrorState error={summary.error} /> : <Skeleton className="mt-5 h-32" />}</Card></div>
    <TaskEditor key={create ? 'create' : 'closed'} open={create} onClose={() => setCreate(false)} /></div>
}
