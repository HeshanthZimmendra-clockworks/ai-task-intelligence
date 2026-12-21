import { useState } from 'react'
import { Button } from '../components/ui/Button'
import { ConfirmDialog } from '../components/ui/Dialog'
import { Card, Field, PageHeading, Pagination, Progress } from '../components/ui/Surface'
import { EmptyState, ErrorState, Skeleton } from '../components/ui/States'
import { useToast } from '../components/ui/toast-context'

// Development-only component gallery. No backend data or simulated product metrics.
export default function UiPreviewPage() {
  const [confirm, setConfirm] = useState(false)
  const [page, setPage] = useState(1)
  const notify = useToast()
  return <div className="space-y-6"><PageHeading eyebrow="Development only" title="Interface preview" description="Shared controls, feedback states, and responsive layout checks." />
    <div className="grid gap-5 md:grid-cols-2"><Card><h2 className="section-title">Controls</h2><div className="mt-5 flex flex-wrap gap-3"><Button onClick={() => notify('Preview notification displayed.')}>Show notification</Button>
      <Button variant="secondary" onClick={() => setConfirm(true)}>Open confirmation</Button><Button disabled>Disabled</Button><Button busy>Saving</Button></div>
      <div className="mt-6"><Field label="Example input" htmlFor="example-input" hint="A reusable labeled input."><input id="example-input" className="input" placeholder="Enter a value" /></Field></div><div className="mt-6"><Progress value={50} /></div></Card>
      <Card><h2 className="section-title">Loading state</h2><div role="status" aria-label="Loading preview" className="mt-5 space-y-4"><Skeleton className="h-6 w-1/2" /><Skeleton className="h-20" /></div></Card>
      <Card><EmptyState title="Nothing here yet" description="Empty states explain the next available step." /></Card>
      <Card><ErrorState error={new Error('Example error state for interface verification.')} retry={() => notify('Retry action received.')} /></Card></div>
    <Card><Pagination page={page} totalPages={3} total={30} onChange={setPage} /></Card>
    <ConfirmDialog open={confirm} onClose={() => setConfirm(false)} title="Preview confirmation" description="This preview does not delete any records." onConfirm={() => { setConfirm(false); notify('Preview confirmed. No records were changed.') }} /></div>
}
