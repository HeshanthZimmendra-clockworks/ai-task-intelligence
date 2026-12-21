import { LogOut } from 'lucide-react'
import { Brand, Navigation } from './Navigation'
import { Button } from '../ui/Button'

export default function Sidebar({ onLogout }: { onLogout?: () => void }) {
  return <aside className="desktop-sidebar"><div className="px-6 py-7"><Brand /></div>
    <div className="flex-1 px-4 py-4"><p className="eyebrow mb-4 px-3">Your workspace</p><Navigation /></div>
    <div className="m-4 rounded-xl border border-indigo-100 bg-indigo-50/60 p-4"><p className="text-xs font-semibold text-indigo-900">Make room for focused work</p>
      <p className="mt-2 text-xs leading-5 text-slate-500">Keep your priorities clear and your next step in sight.</p></div>
    {onLogout && <div className="border-t border-slate-100 p-4"><Button variant="ghost" className="w-full justify-start" onClick={onLogout}><LogOut size={17} aria-hidden="true" />Sign out</Button></div>}</aside>
}
