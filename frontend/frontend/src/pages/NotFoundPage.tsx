import { Link } from 'react-router-dom'
import { EmptyState } from '../components/ui/States'
import { Card, PageHeading } from '../components/ui/Surface'

export default function NotFoundPage() {
  return <div><PageHeading title="Page not found" description="This page may have moved, or the address may be incorrect." /><Card><EmptyState title="Let’s get you back on track" description="Your tasks and workspace are still available from the overview." action={<Link to="/" className="btn btn-primary">Back to overview</Link>} /></Card></div>
}
