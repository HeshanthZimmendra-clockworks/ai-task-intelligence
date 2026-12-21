import { Activity, BrainCircuit, CheckSquare, CircleAlert, LayoutDashboard, Sparkles } from 'lucide-react'
import { NavLink } from 'react-router-dom'

const items = [
  { label: 'Overview', to: '/', icon: LayoutDashboard },
  { label: 'My tasks', to: '/tasks', icon: CheckSquare },
  { label: 'Blockers', to: '/blockers', icon: CircleAlert },
  { label: 'Activity', to: '/activities', icon: Activity },
  { label: 'AI insights', to: '/insights', icon: Sparkles },
]

export function Brand() {
  return <div className="flex items-center gap-3"><div className="brand-icon"><BrainCircuit size={23} aria-hidden="true" /></div>
    <div><p className="text-sm font-bold tracking-tight text-slate-900">Task Intelligence</p><p className="mt-0.5 text-[11px] font-medium text-slate-400">A clearer way to work</p></div></div>
}

export function Navigation({ onNavigate }: { onNavigate?: () => void }) {
  return <nav aria-label="Workspace navigation" className="space-y-1">{items.map(({ label, to, icon: Icon }) =>
    <NavLink key={to} to={to} end={to === '/'} onClick={onNavigate} className={({ isActive }) => `nav-link ${isActive ? 'nav-link-active' : ''}`}>
      <Icon size={19} aria-hidden="true" /><span>{label}</span></NavLink>)}</nav>
}
