import { Navigate, useLocation } from 'react-router-dom'
import DashboardLayout from '../../components/layout/DashboardLayout'
import { useAuth } from './useAuth'
import { session } from './session'
import { PageSkeleton } from '../../components/ui/States'

export default function ProtectedLayout() {
  const { user, checking } = useAuth()
  const location = useLocation()
  if (checking) return <main className="mx-auto max-w-6xl p-6"><PageSkeleton /></main>
  if (!user) return <Navigate to="/login" replace state={{ from: location.pathname + location.search }} />
  return <DashboardLayout userName={user.full_name} onLogout={() => { window.google?.accounts.id.disableAutoSelect(); session.clear() }} />
}
