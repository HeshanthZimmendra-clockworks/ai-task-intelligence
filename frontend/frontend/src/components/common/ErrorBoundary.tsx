import { Component } from 'react'
import type { ReactNode } from 'react'
import { Button } from '../ui/Button'

export class ErrorBoundary extends Component<{ children: ReactNode }, { failed: boolean }> {
  state = { failed: false }
  static getDerivedStateFromError() { return { failed: true } }
  render() {
    if (this.state.failed) return <main className="mx-auto max-w-xl p-8"><h1 className="text-2xl font-semibold">We couldn’t display this page</h1>
      <p className="my-4 text-slate-600">Reload the application to recover.</p><Button onClick={() => window.location.reload()}>Reload application</Button></main>
    return this.props.children
  }
}
