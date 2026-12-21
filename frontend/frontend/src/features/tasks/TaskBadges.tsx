import type { TaskPriority, TaskStatus } from '../../types/api'
import { priorityLabels, statusLabels } from '../../lib/format'

const statusColors: Record<TaskStatus, string> = { TODO: 'bg-slate-100 text-slate-600', IN_PROGRESS: 'bg-blue-50 text-blue-700', BLOCKED: 'bg-amber-50 text-amber-800', COMPLETED: 'bg-emerald-50 text-emerald-700', CANCELLED: 'bg-slate-100 text-slate-500' }
const priorityColors: Record<TaskPriority, string> = { LOW: 'bg-slate-100 text-slate-600', MEDIUM: 'bg-indigo-50 text-indigo-700', HIGH: 'bg-orange-50 text-orange-700', URGENT: 'bg-red-50 text-red-700' }
export function StatusBadge({ status }: { status: TaskStatus }) { return <span className={`badge ${statusColors[status]}`}><span className="h-1.5 w-1.5 rounded-full bg-current" aria-hidden="true" />{statusLabels[status]}</span> }
export function PriorityBadge({ priority }: { priority: TaskPriority }) { return <span className={`badge ${priorityColors[priority]}`}>{priorityLabels[priority]}</span> }
