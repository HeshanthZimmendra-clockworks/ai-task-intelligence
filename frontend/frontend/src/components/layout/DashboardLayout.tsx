import { useEffect, useRef, useState } from 'react'
import { Outlet, useLocation } from 'react-router-dom'
import { LogOut } from 'lucide-react'
import Sidebar from './Sidebar'
import Header from './Header'
import { Brand, Navigation } from './Navigation'
import { Dialog } from '../ui/Dialog'
import { Button } from '../ui/Button'

export default function DashboardLayout({ userName, onLogout }: { userName?: string; onLogout?: () => void }) {
  const [menuOpen, setMenuOpen] = useState(false)
  const main = useRef<HTMLElement>(null)
  const { pathname } = useLocation()
  useEffect(() => { main.current?.focus(); window.scrollTo(0, 0) }, [pathname])
  useEffect(() => {
    const media = window.matchMedia('(min-width: 1024px)')
    const change = () => { if (media.matches) setMenuOpen(false) }
    media.addEventListener('change', change)
    return () => media.removeEventListener('change', change)
  }, [])
  return <div className="app-shell"><a href="#main-content" className="skip-link">Skip to content</a><Sidebar onLogout={onLogout} />
    <div className="app-body"><Header onOpenMenu={() => setMenuOpen(true)} userName={userName} />
      <main id="main-content" tabIndex={-1} ref={main} className="main-content"><div className="mx-auto w-full max-w-[1480px]"><Outlet /></div></main>
      <footer className="app-footer"><span>Task Intelligence</span><span>A little clarity. A lot of progress.</span></footer></div>
    <Dialog open={menuOpen} onClose={() => setMenuOpen(false)} title="Workspace" drawer>
      <div className="mb-7"><Brand /></div><Navigation onNavigate={() => setMenuOpen(false)} />
      {onLogout && <Button variant="ghost" className="mt-8 w-full justify-start" onClick={() => { setMenuOpen(false); onLogout() }}><LogOut size={17} />Sign out</Button>}</Dialog></div>
}
