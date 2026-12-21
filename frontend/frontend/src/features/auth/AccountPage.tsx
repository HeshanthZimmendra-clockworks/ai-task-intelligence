import { useAuth } from './useAuth'
import { session } from './session'
import { Card, PageHeading } from '../../components/ui/Surface'
import { Button } from '../../components/ui/Button'

export default function AccountPage() {
  const { user } = useAuth()
  if (!user) return null
  return <div className="space-y-6"><PageHeading title="Your account" description="Your personal workspace and sign-in details." /><Card><dl className="grid gap-6 sm:grid-cols-2"><div><dt className="text-xs text-slate-400">Name</dt><dd className="mt-2 break-words text-sm font-medium">{user.full_name}</dd></div><div><dt className="text-xs text-slate-400">Email</dt><dd className="mt-2 break-all text-sm font-medium">{user.email}</dd></div><div><dt className="text-xs text-slate-400">Sign-in method</dt><dd className="mt-2 text-sm font-medium">Google</dd></div><div><dt className="text-xs text-slate-400">Account status</dt><dd className="mt-2 text-sm font-medium">{user.is_active ? 'Active' : 'Inactive'}</dd></div></dl><div className="mt-8 border-t border-slate-100 pt-6"><p className="mb-4 text-xs leading-6 text-slate-500">Signing out clears this workspace’s session and cached data from the application.</p><Button variant="secondary" onClick={() => { window.google?.accounts.id.disableAutoSelect(); session.clear() }}>Sign out</Button></div></Card></div>
}
