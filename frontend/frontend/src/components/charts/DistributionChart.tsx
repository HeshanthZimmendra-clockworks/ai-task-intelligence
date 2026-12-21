import { Bar, BarChart, CartesianGrid, Cell, Pie, PieChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from 'recharts'
import { EmptyState } from '../ui/States'

type Item = { name: string; count: number; color: string }
export default function DistributionChart({ items, kind = 'donut', label }: { items: Item[]; kind?: 'donut' | 'bar'; label: string }) {
  if (!items.some(item => item.count > 0)) return <EmptyState title="Ready when you are" description="Create tasks to see how your work is distributed." />
  return <div><div className="h-56 min-w-0" role="img" aria-label={label}>
    <ResponsiveContainer width="100%" height="100%" minWidth={0}>{kind === 'donut' ? <PieChart><Pie data={items} dataKey="count" nameKey="name" innerRadius={63} outerRadius={87} paddingAngle={3} stroke="none" isAnimationActive={false}>{items.map(item => <Cell key={item.name} fill={item.color} />)}</Pie><Tooltip /></PieChart> :
      <BarChart data={items} margin={{ top: 12, left: -28, right: 0, bottom: 0 }}><CartesianGrid vertical={false} stroke="#f1f5f9" /><XAxis dataKey="name" axisLine={false} tickLine={false} fontSize={11} tick={{ fill: '#64748b' }} /><YAxis allowDecimals={false} axisLine={false} tickLine={false} fontSize={11} tick={{ fill: '#94a3b8' }} /><Tooltip cursor={{ fill: '#f8fafc' }} /><Bar dataKey="count" name="Tasks" radius={[5, 5, 0, 0]} maxBarSize={38} isAnimationActive={false}>{items.map(item => <Cell key={item.name} fill={item.color} />)}</Bar></BarChart>}</ResponsiveContainer></div>
    <ul className="mt-3 flex flex-wrap justify-center gap-x-5 gap-y-2">{items.map(item => <li key={item.name} className="flex items-center gap-2 text-[11px] text-slate-500"><span className="h-2 w-2 rounded-full" style={{ backgroundColor: item.color }} aria-hidden="true" />{item.name}<strong className="font-semibold text-slate-800">{item.count}</strong></li>)}</ul></div>
}
