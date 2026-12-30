import { useEffect, useState, useSyncExternalStore } from 'react'
import { Navigate } from 'react-router-dom'
import { useMutation, useQuery } from '@tanstack/react-query'
import { adminApi, approvalStatuses } from '../../api/admin.api'
import type { AccessRequest, ApprovalStatus } from '../../api/admin.api'
import { Brand } from '../../components/layout/Navigation'
import { Button } from '../../components/ui/Button'
import { Card, PageHeading, Pagination } from '../../components/ui/Surface'
import { EmptyState, ErrorState, PageSkeleton } from '../../components/ui/States'
import { Dialog } from '../../components/ui/Dialog'
import { queryClient } from '../../lib/query-client'
import { tokenExpiresAt } from '../auth/session'
import { adminSession } from './admin-session'

export default function AdminDashboardPage() {
  const admin = useSyncExternalStore(adminSession.subscribe, adminSession.getSnapshot)
  const [status, setStatus] = useState<ApprovalStatus>('pending')
  const [page, setPage] = useState(1)
  const [decision, setDecision] = useState<{ user: AccessRequest; status: 'approved' | 'rejected' } | null>(null)
  const [notice, setNotice] = useState('')
  const requests = useQuery({ queryKey: ['admin', admin?.id, 'requests', status, page], enabled: !!admin,
    queryFn: ({ signal }) => adminApi.users(status, page, signal), refetchInterval: 20_000, retry: false })
  const mutation = useMutation({
    mutationFn: (value: NonNullable<typeof decision>) => adminApi.decide(value.user.id, value.status),
    onSuccess: user => {
      setNotice(`${user.email} ${user.approval_status === 'approved' ? 'approved' : 'rejected'}. The decision is final.`)
      setDecision(null)
    },
    onSettled: () => { void queryClient.invalidateQueries({ queryKey: ['admin'] }) },
    retry: false,
  })
  useEffect(() => {
    if (!admin) return
    const expires = tokenExpiresAt(admin.token)
    const check = () => { if (!expires || Date.now() >= expires) adminSession.clear() }
    const timer = setTimeout(check, Math.max(0, (expires ?? 0) - Date.now()))
    document.addEventListener('visibilitychange', check)
    return () => { clearTimeout(timer); document.removeEventListener('visibilitychange', check) }
  }, [admin])
  if (!admin) return <Navigate to="/admin/login" replace />
  function choose(user: AccessRequest, next: 'approved' | 'rejected') { mutation.reset(); setDecision({ user, status: next }) }
  return <main className="min-h-screen bg-slate-50"><div className="mx-auto max-w-6xl space-y-6 p-4 sm:p-8">
    <header className="flex flex-wrap items-center justify-between gap-4"><Brand /><div className="flex flex-wrap items-center gap-4"><span className="text-sm text-slate-500">{admin.email}</span><Button variant="secondary" onClick={() => adminSession.clear()}>Sign out</Button></div></header>
    <PageHeading eyebrow="Administration" title="Access requests" description="Review each user once. Approval allows future sign-ins. Rejection permanently denies access. Decisions cannot be changed." action={<Button variant="secondary" busy={requests.isFetching} onClick={() => { void requests.refetch() }}>Refresh</Button>} />
    {notice && <p className="info-banner" role="status">{notice}</p>}
    <div role="group" aria-label="Filter access requests" className="flex flex-wrap gap-2">{approvalStatuses.map(value => <Button key={value} variant={status === value ? 'primary' : 'secondary'} aria-pressed={status === value} onClick={() => { setStatus(value); setPage(1) }}>{value[0].toUpperCase() + value.slice(1)}</Button>)}</div>
    {requests.isPending ? <PageSkeleton /> : requests.isError ? <ErrorState error={requests.error} retry={() => { void requests.refetch() }} /> : <Card>
      {requests.data.items.length ? <div className="overflow-x-auto"><table className="w-full text-left text-sm"><caption className="sr-only">{status} user access requests</caption><thead><tr className="border-b border-slate-100 text-xs text-slate-500"><th className="p-3">User</th><th className="p-3">Requested</th><th className="p-3">Status</th><th className="p-3">Decision</th></tr></thead><tbody>{requests.data.items.map(user => <tr key={user.id} className="border-b border-slate-100">
        <td className="p-3"><p className="font-semibold">{user.full_name}</p><p className="mt-1 break-all text-slate-500">{user.email}</p>{!user.is_active && <p className="mt-1 text-xs text-red-700">Inactive account</p>}</td>
        <td className="whitespace-nowrap p-3 text-slate-500">{new Date(user.created_at).toLocaleString()}</td><td className="p-3 capitalize">{user.approval_status}</td>
        <td className="p-3">{user.approval_status === 'pending' ? <div className="flex gap-2"><Button onClick={() => choose(user, 'approved')}>Approve</Button><Button variant="danger" onClick={() => choose(user, 'rejected')}>Reject</Button></div> : <div className="text-xs leading-5 text-slate-500">Final decision{user.reviewed_at && <p>{new Date(user.reviewed_at).toLocaleString()} · Admin #{user.reviewed_by}</p>}</div>}</td>
      </tr>)}</tbody></table></div> : <EmptyState title={`No ${status} requests on this page`} description="New user requests appear after their first Google sign-in. Use Refresh to check for updates." />}
      <div className="mt-5 border-t border-slate-100 pt-5"><Pagination page={page} total={requests.data.total} totalPages={Math.ceil(requests.data.total / requests.data.page_size)} busy={requests.isFetching} onChange={setPage} /></div>
    </Card>}
    {decision && <Dialog open busy={mutation.isPending} title={decision.status === 'approved' ? 'Approve this user?' : 'Permanently reject this user?'} onClose={() => { if (!mutation.isPending) setDecision(null) }}>
      <p className="text-sm leading-6 text-slate-600">{decision.user.email} will {decision.status === 'approved' ? 'be able to sign in to the application' : 'be denied access to the application'}. This is a one-time, final decision.</p>
      {mutation.isError && <div className="mt-4"><ErrorState error={mutation.error} /></div>}
      <div className="mt-6 flex justify-end gap-3"><Button variant="secondary" disabled={mutation.isPending} onClick={() => setDecision(null)}>Cancel</Button><Button variant={decision.status === 'rejected' ? 'danger' : 'primary'} busy={mutation.isPending} onClick={() => mutation.mutate(decision)}>Confirm {decision.status === 'approved' ? 'approval' : 'rejection'}</Button></div>
    </Dialog>}
  </div></main>
}
