import { useSearchParams } from 'react-router-dom'
import { dashboardApi } from '../../api/dashboard.api'
import { useApiQuery } from '../../hooks/useApiQuery'
import { Card, PageHeading, Pagination } from '../../components/ui/Surface'
import { EmptyState, ErrorState, PageSkeleton } from '../../components/ui/States'
import { TaskTable } from '../tasks/TaskTable'

export default function OverduePage() {
  const [params, setParams] = useSearchParams()
  const rawPage = Number(params.get('page') ?? 1)
  const page = Number.isSafeInteger(rawPage) && rawPage > 0 ? rawPage : 1
  const query = useApiQuery(['overdue', page, 20], signal => dashboardApi.overdue(page, 20, signal))
  return <div className="space-y-6"><PageHeading title="Overdue tasks" description="Tasks past their deadlines, earliest first. Completed and cancelled tasks are excluded." />
    {query.isPending ? <PageSkeleton /> : query.isError ? <ErrorState error={query.error} retry={() => { void query.refetch() }} /> : <Card>{query.data.items.length ? <TaskTable tasks={query.data.items} /> : <EmptyState title="No overdue tasks on this page" description="Your tasks may have changed. Return to the first page or check your task list." />}<div className="mt-5 border-t border-slate-100 pt-5"><Pagination page={page} total={query.data.total} totalPages={query.data.total_pages} onChange={next => setParams({ page: String(next) })} /></div></Card>}</div>
}
