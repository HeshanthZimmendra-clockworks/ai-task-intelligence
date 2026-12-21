import { useState } from 'react'
import { RefreshCw } from 'lucide-react'
import { activitiesApi } from '../../api/activities.api'
import { useApiQuery } from '../../hooks/useApiQuery'
import { Card, Field, PageHeading } from '../../components/ui/Surface'
import { Button } from '../../components/ui/Button'
import { ErrorState, PageSkeleton } from '../../components/ui/States'
import { ActivityFeed } from './ActivityFeed'

export default function ActivitiesPage() {
  const [limit, setLimit] = useState(20)
  const query = useApiQuery(['activities', limit], signal => activitiesApi.recent(limit, signal))
  return <div className="space-y-6"><PageHeading eyebrow="A record of progress" title="Activity" description="Recent task changes and blocker updates across your workspace." action={<Button variant="secondary" onClick={() => { void query.refetch() }} busy={query.isFetching}><RefreshCw size={16} />Refresh</Button>} />
    <Card><div className="mb-5 flex flex-wrap items-end justify-between gap-4"><div><h2 className="section-title">Recent activity</h2><p className="mt-2 text-xs leading-5 text-slate-500">The latest updates, newest first. Open a task to see its own history.</p></div><Field label="Show latest" htmlFor="activity-limit"><select className="input" id="activity-limit" value={limit} onChange={e => setLimit(Number(e.target.value))}><option value={20}>20 updates</option><option value={50}>50 updates</option><option value={100}>100 updates</option></select></Field></div>
      {query.isPending ? <PageSkeleton /> : query.isError ? <ErrorState error={query.error} retry={() => { void query.refetch() }} /> : <ActivityFeed items={query.data} />}
      {query.data?.length === limit && <p className="mt-5 text-xs text-slate-500">Showing the latest {limit} updates. Older history is available within each task, up to 100 updates.</p>}</Card></div>
}
