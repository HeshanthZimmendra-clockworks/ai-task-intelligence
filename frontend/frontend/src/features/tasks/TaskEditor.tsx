import { useEffect } from 'react'
import { useForm } from 'react-hook-form'
import { zodResolver } from '@hookform/resolvers/zod'
import { Dialog } from '../../components/ui/Dialog'
import { Button } from '../../components/ui/Button'
import { Field } from '../../components/ui/Surface'
import { ErrorState } from '../../components/ui/States'
import { statuses, priorities } from '../../types/api'
import type { Task } from '../../types/api'
import { localDateInput, priorityLabels, statusLabels } from '../../lib/format'
import { validationErrors } from '../../lib/errors'
import { useTaskActions } from './queries'
import { taskFormSchema, taskPayload, taskPatch } from './task-form'
import type { TaskFormValues } from './task-form'

export function TaskEditor({ open, onClose, task }: { open: boolean; onClose: () => void; task?: Task }) {
  const { create, update } = useTaskActions()
  const mutation = task ? update : create
  const { register, handleSubmit, reset, formState: { errors, isDirty, dirtyFields }, setError } = useForm<TaskFormValues>({ resolver: zodResolver(taskFormSchema) })
  useEffect(() => {
    if (open) reset({ title: task?.title ?? '', description: task?.description ?? '', status: task?.status ?? 'TODO', priority: task?.priority ?? 'MEDIUM', progress_percentage: task?.progress_percentage ?? 0, due_date: localDateInput(task?.due_date ?? null) })
  }, [open, task, reset])
  const submit = handleSubmit(async values => {
    try {
      const body = taskPayload(values)
      if (task) await update.mutateAsync({ id: task.id, body: taskPatch(values, dirtyFields) })
      else await create.mutateAsync(body)
      onClose()
    } catch (error) {
      for (const detail of validationErrors(error)) {
        if (detail.field in values) setError(detail.field as keyof TaskFormValues, { type: 'server', message: detail.message })
      }
    }
  })
  const close = () => { if (!mutation.isPending) { create.reset(); update.reset(); onClose() } }
  return <Dialog open={open} onClose={close} title={task ? 'Edit task' : 'Create a task'} description="A clear next step makes all the difference." busy={mutation.isPending}>
    <form onSubmit={submit} noValidate className="space-y-5"><fieldset disabled={mutation.isPending} className="min-w-0 space-y-5">
      <Field label="Title" htmlFor="task-title" error={errors.title?.message}><input id="task-title" className="input" autoComplete="off" maxLength={150} {...register('title')} aria-invalid={!!errors.title} aria-describedby={errors.title ? 'task-title-error' : undefined} placeholder="What needs to get done?" /></Field>
      <Field label="Description" htmlFor="task-description" error={errors.description?.message}><textarea id="task-description" className="input" rows={4} maxLength={20000} {...register('description')} aria-invalid={!!errors.description} aria-describedby={errors.description ? 'task-description-error' : undefined} placeholder="Add context, details, or a definition of done…" /></Field>
      <div className="grid gap-4 sm:grid-cols-2"><Field label="Status" htmlFor="task-status" error={errors.status?.message}><select id="task-status" className="input" {...register('status')}>{statuses.map(value => <option key={value} value={value}>{statusLabels[value]}</option>)}</select></Field>
        <Field label="Priority" htmlFor="task-priority" error={errors.priority?.message}><select id="task-priority" className="input" {...register('priority')}>{priorities.map(value => <option key={value} value={value}>{priorityLabels[value]}</option>)}</select></Field></div>
      <div className="grid gap-4 sm:grid-cols-2"><Field label="Progress (%)" htmlFor="task-progress" error={errors.progress_percentage?.message}><input id="task-progress" type="number" min={0} max={100} step={1} className="input" {...register('progress_percentage', { valueAsNumber: true })} aria-invalid={!!errors.progress_percentage} aria-describedby={errors.progress_percentage ? 'task-progress-error' : undefined} /></Field>
        <Field label="Due date" htmlFor="task-due" error={errors.due_date?.message} hint="Your local timezone; optional."><input id="task-due" type="datetime-local" className="input" {...register('due_date')} aria-describedby="task-due-hint" /></Field></div>
      <p className="text-xs leading-5 text-slate-500">Changing status to Completed sets progress to 100%; To do resets it to 0%. Editing progress alone can start, complete, or reopen a task.</p>
    </fieldset>{mutation.error && <ErrorState error={mutation.error} />}
      <div className="flex flex-wrap justify-end gap-3 border-t border-slate-100 pt-5"><Button variant="secondary" onClick={close} disabled={mutation.isPending}>Cancel</Button><Button type="submit" busy={mutation.isPending} disabled={!!task && !isDirty}>{task ? 'Save changes' : 'Create task'}</Button></div></form>
  </Dialog>
}
