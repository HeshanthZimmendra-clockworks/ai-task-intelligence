import { Link } from 'react-router-dom'
import { ArrowUpRight } from 'lucide-react'
import type { Task } from '../../types/api'
import { dateTime } from '../../lib/format'
import { Progress } from '../../components/ui/Surface'
import { PriorityBadge, StatusBadge } from './TaskBadges'

export function TaskTable({ tasks }: { tasks: Task[] }) {
  return <><div className="space-y-3 sm:hidden">{tasks.map(task => <article key={task.id} className="rounded-lg border border-slate-200 p-4"><Link to={`/tasks/${task.id}`} className="block break-words text-sm font-semibold text-slate-800 hover:text-indigo-600">{task.title}</Link>
    <div className="my-3 flex flex-wrap gap-2"><StatusBadge status={task.status} /><PriorityBadge priority={task.priority} /></div><Progress value={task.progress_percentage} /><p className="mt-3 text-xs text-slate-500">{task.due_date ? `Due ${dateTime(task.due_date)}` : 'No due date'}</p></article>)}</div>
    <div className="table-scroll hidden sm:block"><table className="data-table"><caption className="sr-only">Tasks with status, priority, progress, and due date</caption><thead><tr><th scope="col">Task</th><th scope="col">Status</th><th scope="col">Priority</th><th scope="col">Progress</th><th scope="col">Due date</th><th scope="col"><span className="sr-only">Open task</span></th></tr></thead>
      <tbody>{tasks.map(task => <tr key={task.id} className="hover:bg-slate-50/60"><td className="min-w-44 max-w-80"><Link to={`/tasks/${task.id}`} className="block break-words font-medium text-slate-800 hover:text-indigo-600">{task.title}</Link><p className="mt-1 text-[11px] text-slate-400">#{task.id}</p></td>
        <td><StatusBadge status={task.status} /></td><td><PriorityBadge priority={task.priority} /></td><td><Progress value={task.progress_percentage} /></td><td className="whitespace-nowrap text-xs text-slate-500">{dateTime(task.due_date)}</td><td><Link to={`/tasks/${task.id}`} className="flex h-11 w-11 items-center justify-center rounded-lg text-slate-400 hover:bg-indigo-50 hover:text-indigo-600" aria-label={`Open task: ${task.title}`}><ArrowUpRight size={17} /></Link></td></tr>)}</tbody></table></div></>
}
