import { useId, useState } from 'react'
import { useMutation } from '@tanstack/react-query'
import { Sparkles } from 'lucide-react'
import { aiApi, AIRequestError } from '../../api/ai.api'
import type { AIProvider } from '../../api/ai.api'
import { Button } from '../../components/ui/Button'
import { Field } from '../../components/ui/Surface'
import { ErrorState } from '../../components/ui/States'

const categoryLabels = {
  feature: 'Feature', bug: 'Bug', maintenance: 'Maintenance',
  documentation: 'Documentation', other: 'Other',
}
const priorityLabels = { low: 'Low', medium: 'Medium', high: 'High' }

export function TaskClassificationPanel({ taskId }: { taskId: number }) {
  const providerId = useId()
  const [provider, setProvider] = useState<AIProvider>('groq')
  const classification = useMutation({
    mutationFn: () => aiApi.classify(taskId, provider),
    retry: false,
  })
  const response = classification.data
  const failure = classification.error instanceof AIRequestError ? classification.error : null

  return <div className="space-y-5">
    <p className="text-sm leading-6 text-slate-500">Suggest a category and priority based on this task’s title and description. Your task stays unchanged.</p>
    <form className="flex flex-wrap items-end gap-3" onSubmit={event => {
      event.preventDefault()
      if (!classification.isPending) classification.mutate()
    }}>
      <Field label="AI provider" htmlFor={providerId}>
        <select id={providerId} className="input" value={provider} disabled={classification.isPending} onChange={event => {
          setProvider(event.target.value as AIProvider)
          classification.reset()
        }}>
          <option value="groq">Groq</option>
          <option value="openai">OpenAI (paid)</option>
        </select>
      </Field>
      <Button type="submit" busy={classification.isPending}>
        <Sparkles size={16} aria-hidden="true" />
        {classification.isPending ? 'Classifying…' : response ? 'Classify again' : 'Classify task'}
      </Button>
    </form>
    {classification.isPending && <p role="status" className="text-sm text-slate-500">Analyzing your task. This may take a minute if another model is needed.</p>}
    {classification.isError && <div className="space-y-2">
      <ErrorState error={classification.error} />
      {failure?.runId && <p className="break-all text-xs text-slate-500">Run ID: {failure.runId}</p>}
      {failure?.retryAfterSeconds != null && <p className="text-sm text-slate-500">Wait at least {Math.ceil(failure.retryAfterSeconds)} seconds before trying again.</p>}
    </div>}
    {response && !classification.isPending && <div className="space-y-4 border-t border-slate-100 pt-5" role="status">
      <dl className="grid grid-cols-2 gap-4">
        <div><dt className="text-xs text-slate-500">Suggested category</dt><dd className="mt-1 font-medium text-slate-800">{categoryLabels[response.result.category]}</dd></div>
        <div><dt className="text-xs text-slate-500">Suggested priority</dt><dd className="mt-1 font-medium text-slate-800">{response.result.suggested_priority ? priorityLabels[response.result.suggested_priority] : 'Needs more information'}</dd></div>
      </dl>
      <p className="whitespace-pre-wrap break-words text-sm leading-6 text-slate-600">{response.result.explanation}</p>
      {(response.result.clarification_required || response.result.clarification_questions.length > 0) && <div className="rounded-xl bg-amber-50 p-4">
        <h3 className="text-sm font-medium text-amber-900">More information needed</h3>
        {response.result.clarification_questions.length > 0
          ? <ul className="mt-2 list-disc space-y-2 pl-5 text-sm text-amber-900">{response.result.clarification_questions.map((question, index) => <li key={index}>{question}</li>)}</ul>
          : <p className="mt-2 text-sm text-amber-900">Add more detail to the task, then classify it again.</p>}
      </div>}
      <details className="rounded-xl border border-slate-100 p-3 text-xs text-slate-500">
        <summary className="cursor-pointer font-medium text-slate-600">Execution details</summary>
        <dl className="mt-3 space-y-2 break-words">
          <div><dt className="inline font-medium">Provider: </dt><dd className="inline">{response.metadata.provider === 'groq' ? 'Groq' : 'OpenAI'}</dd></div>
          <div><dt className="inline font-medium">Model: </dt><dd className="inline">{response.metadata.model}</dd></div>
          <div><dt className="inline font-medium">Input / output tokens: </dt><dd className="inline">{response.metadata.input_tokens ?? 'Unknown'} / {response.metadata.output_tokens ?? 'Unknown'}</dd></div>
          <div><dt className="inline font-medium">Attempt duration: </dt><dd className="inline">{(response.metadata.latency_ms / 1000).toFixed(2)} seconds</dd></div>
          <div><dt className="inline font-medium">Additional attempts: </dt><dd className="inline">{response.metadata.retry_count}</dd></div>
          <div><dt className="inline font-medium">Prompt: </dt><dd className="inline">{response.metadata.prompt_version}</dd></div>
          <div><dt className="inline font-medium">Validation: </dt><dd className="inline">{response.metadata.validation_status}</dd></div>
          <div className="break-all"><dt className="inline font-medium">Run ID: </dt><dd className="inline">{response.metadata.run_id}</dd></div>
        </dl>
      </details>
    </div>}
  </div>
}
