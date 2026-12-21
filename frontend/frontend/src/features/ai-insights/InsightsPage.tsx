import { Sparkles } from 'lucide-react'
import { Card, PageHeading } from '../../components/ui/Surface'
import { EmptyState } from '../../components/ui/States'

export function InsightsUnavailable() {
  return <EmptyState title="Insights are not available yet" description="AI recommendations will appear here when insight generation and retrieval are available for your workspace." icon={<Sparkles size={24} />} />
}
export default function InsightsPage() {
  return <div className="space-y-6"><PageHeading eyebrow="A smarter perspective" title="AI insights" description="A place for recommendations, risks, and opportunities to improve your work." /><Card><InsightsUnavailable /></Card></div>
}
