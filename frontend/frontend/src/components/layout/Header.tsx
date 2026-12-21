import { ChevronRight, Menu, UserRound } from 'lucide-react'
import { Link, useLocation } from 'react-router-dom'
import { Button } from '../ui/Button'

export default function Header({ onOpenMenu, userName }: { onOpenMenu: () => void; userName?: string }) {
  const { pathname } = useLocation()
  const section = pathname.startsWith('/tasks') ? 'My tasks' : pathname.startsWith('/blockers') ? 'Blockers' : pathname.startsWith('/activities') ? 'Activity' : pathname.startsWith('/insights') ? 'AI insights' : pathname.startsWith('/account') ? 'Account' : pathname.startsWith('/overdue') ? 'Overdue tasks' : 'Overview'
  return <header className="app-header"><div className="flex min-w-0 items-center gap-3">
    <Button variant="ghost" className="icon-button lg:hidden" aria-label="Open navigation" aria-haspopup="dialog" onClick={onOpenMenu}><Menu size={21} /></Button>
    <span className="hidden text-sm text-slate-400 sm:inline">Workspace</span><ChevronRight className="hidden text-slate-300 sm:block" size={14} aria-hidden="true" />
    <span className="truncate text-sm font-medium text-slate-700">{section}</span></div>
    {userName ? <Link to="/account" className="account-link" aria-label={`Account for ${userName}`}><span className="hidden max-w-48 truncate text-sm text-slate-600 sm:inline">{userName}</span>
      <span className="avatar">{userName.trim().charAt(0).toUpperCase() || <UserRound size={18} />}</span></Link> : <span className="text-xs text-slate-500">Personal workspace</span>}</header>
}
