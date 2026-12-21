import { useEffect, useId, useRef } from 'react'
import type { ReactNode } from 'react'
import { X } from 'lucide-react'
import { Button } from './Button'

export function Dialog({ open, onClose, title, description, children, busy = false, drawer = false }: {
  open: boolean; onClose: () => void; title: string; description?: string; children: ReactNode; busy?: boolean; drawer?: boolean
}) {
  const ref = useRef<HTMLDialogElement>(null)
  const titleId = useId()
  const descriptionId = useId()
  useEffect(() => {
    const element = ref.current
    if (!element) return
    if (open && !element.open) element.showModal()
    if (!open && element.open) element.close()
    if (!open) return
    const previousOverflow = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    return () => { document.body.style.overflow = previousOverflow; element.close() }
  }, [open])
  return <dialog ref={ref} aria-labelledby={titleId} aria-describedby={description ? descriptionId : undefined}
    className={`dialog ${drawer ? 'dialog-drawer' : ''}`} onCancel={e => { e.preventDefault(); if (!busy) onClose() }}
    onClick={e => { if (e.target === e.currentTarget && !busy) onClose() }}>
    <div className="dialog-inner"><div className="flex items-start justify-between gap-4"><div><h2 id={titleId} className="text-lg font-semibold text-slate-900">{title}</h2>
      {description && <p id={descriptionId} className="mt-1 text-sm leading-6 text-slate-500">{description}</p>}</div>
      <Button variant="ghost" className="icon-button shrink-0" onClick={onClose} disabled={busy} aria-label="Close dialog"><X size={19} /></Button></div>
      <div className="mt-5">{children}</div></div></dialog>
}

export function ConfirmDialog({ open, onClose, onConfirm, title, description, busy, error }: {
  open: boolean; onClose: () => void; onConfirm: () => void; title: string; description: string; busy?: boolean; error?: ReactNode
}) {
  return <Dialog open={open} onClose={onClose} title={title} description={description} busy={busy}>
    {error}<div className="mt-6 flex flex-wrap justify-end gap-3"><Button variant="secondary" onClick={onClose} disabled={busy} autoFocus>Cancel</Button>
      <Button variant="danger" onClick={onConfirm} busy={busy}>Delete permanently</Button></div></Dialog>
}
