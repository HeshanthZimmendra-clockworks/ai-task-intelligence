import { LoaderCircle } from 'lucide-react'
import type { ButtonHTMLAttributes } from 'react'

type Props = ButtonHTMLAttributes<HTMLButtonElement> & {
  variant?: 'primary' | 'secondary' | 'danger' | 'ghost'
  busy?: boolean
}

export function Button({ variant = 'primary', busy = false, disabled, children, className = '', type = 'button', ...props }: Props) {
  return <button {...props} type={type} disabled={disabled || busy} aria-busy={busy || undefined}
    className={`btn btn-${variant} ${className}`}>
    {busy && <LoaderCircle size={16} className="animate-spin" aria-hidden="true" />}{children}
  </button>
}
