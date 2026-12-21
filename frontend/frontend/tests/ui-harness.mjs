// Browser verification harness, never included in the Vite production build.
// Uses the real application with the isolated FastAPI process on port 18762.
import { createElement, StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { QueryClientProvider } from '@tanstack/react-query'
import App from '../src/App.tsx'
import { api } from '../src/api/axios.ts'
import { authApi } from '../src/api/auth.api.ts'
import { session } from '../src/features/auth/session.ts'
import { queryClient } from '../src/lib/query-client.ts'
import '../src/index.css'

async function start() {
  if (!import.meta.env.DEV) throw new Error('Test harness is available only in development.')
  const base = 'http://127.0.0.1:18762'
  const marker = await (await fetch(`${base}/__isolated_test_marker`)).json()
  if (marker.isolated !== true || marker.storage !== 'sqlite-temporary') throw new Error('Refusing to test against a non-isolated backend.')
  api.defaults.baseURL = `${base}/api/v1`
  const response = await authApi.login('isolated-user-one')
  const generation = session.begin()
  session.setToken(response.access_token, generation)
  session.complete(await authApi.me(), generation)
  const requested = new URLSearchParams(window.location.search).get('path')
  const initialPath = requested?.startsWith('/') && !requested.startsWith('//') ? requested : '/'
  window.history.replaceState({}, '', initialPath)
  createRoot(document.getElementById('root')).render(createElement(StrictMode, null,
    createElement(QueryClientProvider, { client: queryClient }, createElement(App))))
}
start().catch(() => {
  document.getElementById('root').textContent = 'Isolated test server is unavailable. Start tests/isolated_api.py on port 18762. No production data was accessed.'
})
