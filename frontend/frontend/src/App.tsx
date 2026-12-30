import { lazy, Suspense, useEffect } from 'react'
import { BrowserRouter, Routes, Route, useLocation } from 'react-router-dom'
import { AuthProvider } from './features/auth/AuthProvider'
import ProtectedLayout from './features/auth/ProtectedLayout'
import LoginPage from './features/auth/LoginPage'
import { ToastProvider } from './components/ui/ToastProvider'
import { PageSkeleton } from './components/ui/States'
import { ErrorBoundary } from './components/common/ErrorBoundary'
import DashboardLayout from './components/layout/DashboardLayout'

const DashboardPage = lazy(() => import('./features/dashboard/DashboardPage'))
const AdminLoginPage = lazy(() => import('./features/admin/AdminLoginPage'))
const AdminDashboardPage = lazy(() => import('./features/admin/AdminDashboardPage'))
const TasksPage = lazy(() => import('./features/tasks/TasksPage'))
const TaskDetailPage = lazy(() => import('./features/tasks/TaskDetailPage'))
const BlockersPage = lazy(() => import('./features/blockers/BlockersPage'))
const ActivitiesPage = lazy(() => import('./features/activities/ActivitiesPage'))
const InsightsPage = lazy(() => import('./features/ai-insights/InsightsPage'))
const OverduePage = lazy(() => import('./features/dashboard/OverduePage'))
const AccountPage = lazy(() => import('./features/auth/AccountPage'))
const NotFoundPage = lazy(() => import('./pages/NotFoundPage'))
const UiPreviewPage = import.meta.env.DEV ? lazy(() => import('./pages/UiPreviewPage')) : null

function DocumentTitle() {
  const { pathname } = useLocation()
  useEffect(() => {
    const label = pathname.startsWith('/login') ? 'Sign in' : pathname.startsWith('/tasks/') ? 'Task details' : pathname.startsWith('/tasks') ? 'My tasks' : pathname.startsWith('/blockers') ? 'Blockers' : pathname.startsWith('/activities') ? 'Activity' : pathname.startsWith('/insights') ? 'AI insights' : pathname.startsWith('/account') ? 'Account' : pathname.startsWith('/overdue') ? 'Overdue tasks' : 'Overview'
    document.title = `${pathname.startsWith('/admin') ? 'Administration' : label} · Task Intelligence`
  }, [pathname])
  return null
}

export default function App() {
  return <ErrorBoundary><ToastProvider><AuthProvider><BrowserRouter><DocumentTitle /><Suspense fallback={<div className="p-6"><PageSkeleton /></div>}><Routes>
    <Route path="/login" element={<LoginPage />} />
    <Route path="/admin/login" element={<AdminLoginPage />} />
    <Route path="/admin" element={<AdminDashboardPage />} />
    <Route element={<ProtectedLayout />}>
      <Route index element={<DashboardPage />} /><Route path="tasks" element={<TasksPage />} /><Route path="tasks/:taskId" element={<TaskDetailPage />} />
      <Route path="blockers" element={<BlockersPage />} /><Route path="activities" element={<ActivitiesPage />} /><Route path="insights" element={<InsightsPage />} />
      <Route path="overdue" element={<OverduePage />} /><Route path="account" element={<AccountPage />} /><Route path="*" element={<NotFoundPage />} />
    </Route>
    {UiPreviewPage && <Route element={<DashboardLayout />}><Route path="ui-preview" element={<UiPreviewPage />} /></Route>}
  </Routes></Suspense></BrowserRouter></AuthProvider></ToastProvider></ErrorBoundary>
}
