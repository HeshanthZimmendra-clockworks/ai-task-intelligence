import { useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { Check, RotateCcw, Trash2 } from 'lucide-react'
import { blockersApi } from '../../api/blockers.api'
import { useApiQuery, useRefreshWorkspace } from '../../hooks/useApiQuery'
import { useToast } from '../../components/ui/toast-context'
import { Button } from '../../components/ui/Button'
import { ConfirmDialog } from '../../components/ui/Dialog'
import { Field } from '../../components/ui/Surface'
import { EmptyState, ErrorState, Skeleton } from '../../components/ui/States'
import { dateTime } from '../../lib/format'
import { validationErrors } from '../../lib/errors'
import type { Blocker } from '../../types/api'
import { blockerFormSchema } from './blocker-form'
import type { BlockerFormValues } from './blocker-form'

export function BlockerPanel({ taskId }: { taskId: number }) {
  const query = useApiQuery(['blockers', taskId], signal => blockersApi.list(taskId, signal))
  const refresh = useRefreshWorkspace()
  const notify = useToast()
  const [deleting, setDeleting] = useState<Blocker | null>(null)
  const { register, handleSubmit, reset, setError, formState: { errors } } = useForm<BlockerFormValues>({ resolver: zodResolver(blockerFormSchema), defaultValues: { description: '' } })
  const create = useMutation({ mutationFn: (description: string) => blockersApi.create(taskId, description), onSuccess: async () => { reset(); notify('Blocker added.'); await refresh() } })
  const resolve = useMutation({ mutationFn: (blocker: Blocker) => blockersApi.resolve(taskId, blocker.id, !blocker.is_resolved), onSuccess: async blocker => { notify(blocker.is_resolved ? 'Blocker resolved.' : 'Blocker reopened.'); await refresh() } })
  const remove = useMutation({ mutationFn: (id: number) => blockersApi.remove(taskId, id), onSuccess: async () => { setDeleting(null); notify('Blocker deleted.'); await refresh() } })
  const busy = create.isPending || resolve.isPending || remove.isPending
  const submit = handleSubmit(async values => {
    try { await create.mutateAsync(values.description) } catch (error) {
      for (const detail of validationErrors(error)) if (detail.field === 'description') setError('description', { type: 'server', message: detail.message })
    }
  })
  return <div className="space-y-5"><p className="text-xs leading-5 text-slate-500">Record what is in the way. Resolving a blocker leaves the task’s status unchanged.</p>
    {query.isPending ? <div role="status" aria-label="Loading blockers"><Skeleton className="h-24" /></div> : query.isError ? <ErrorState error={query.error} retry={() => { void query.refetch() }} /> : query.data.length ? <ul className="divide-y divide-slate-100">{query.data.map(blocker => <li key={blocker.id} className="py-4"><div className="flex items-center gap-2"><span className={`badge ${blocker.is_resolved ? 'bg-emerald-50 text-emerald-700' : 'bg-amber-50 text-amber-800'}`}>{blocker.is_resolved ? 'Resolved' : 'Open'}</span><time className="text-[11px] text-slate-400" dateTime={blocker.created_at}>{dateTime(blocker.created_at)}</time></div>
      <p className="mt-3 whitespace-pre-wrap break-words text-sm leading-6 text-slate-700">{blocker.description}</p>{blocker.resolved_at && <p className="mt-2 text-xs text-slate-500">Resolved {dateTime(blocker.resolved_at, true)}</p>}
      <div className="mt-3 flex flex-wrap gap-2"><Button variant="secondary" disabled={busy} onClick={() => resolve.mutate(blocker)}>{blocker.is_resolved ? <RotateCcw size={14} /> : <Check size={14} />}{blocker.is_resolved ? 'Reopen' : 'Resolve'}</Button><Button variant="ghost" disabled={busy} aria-label={`Delete blocker: ${blocker.description.slice(0, 60)}`} onClick={() => { remove.reset(); setDeleting(blocker) }}><Trash2 size={15} />Delete</Button></div></li>)}</ul> : <EmptyState title="No blockers recorded" description="Add a blocker when something needs attention before this task can move forward." />}
    {resolve.error && <ErrorState error={resolve.error} />}
    <form noValidate onSubmit={submit} className="space-y-3 border-t border-slate-100 pt-5"><Field label="Add a blocker" htmlFor={`blocker-${taskId}`} error={errors.description?.message}><textarea id={`blocker-${taskId}`} rows={3} maxLength={2000} className="input" placeholder="What’s holding this task back?" {...register('description')} disabled={busy} aria-invalid={!!errors.description} aria-describedby={errors.description ? `blocker-${taskId}-error` : undefined} /></Field>
      {create.error && <ErrorState error={create.error} />}<Button type="submit" busy={create.isPending} disabled={busy}>Add blocker</Button></form>
    <ConfirmDialog open={!!deleting} title="Delete blocker?" description="This permanently removes the blocker. An activity entry will record its deletion." busy={remove.isPending} onClose={() => { setDeleting(null); remove.reset() }} onConfirm={() => { if (deleting) remove.mutate(deleting.id) }} error={remove.error ? <ErrorState error={remove.error} /> : undefined} /></div>
}
