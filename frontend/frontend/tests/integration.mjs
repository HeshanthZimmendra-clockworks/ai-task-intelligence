import assert from 'node:assert/strict'
import { spawn } from 'node:child_process'
import { once } from 'node:events'
import { fileURLToPath } from 'node:url'
import { resolve } from 'node:path'
import { createServer } from 'vite'

const root = fileURLToPath(new URL('../', import.meta.url))
const port = 18761
const base = `http://127.0.0.1:${port}`
const python = process.env.BACKEND_PYTHON || resolve(root, '../../.venv/Scripts/python.exe')
const child = spawn(python, ['-B', resolve(root, 'tests/isolated_api.py'), String(port)], {
  cwd: resolve(root, 'tests'), stdio: ['ignore', 'ignore', 'pipe'], windowsHide: true,
  env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' },
})
let backendError = ''
let spawnError
child.stderr.on('data', data => { backendError += data.toString().slice(-2000) })
child.on('error', error => { spawnError = error })
let vite
let count = 0
const check = (name, run) => async () => { await run(); console.log(`PASS ${++count}: ${name}`) }

try {
  let ready = false
  for (let attempt = 0; attempt < 80; attempt++) {
    if (spawnError) throw new Error(`Could not start backend Python: ${spawnError.message}`)
    if (child.exitCode !== null) throw new Error(`Isolated backend failed: ${backendError}`)
    try {
      const response = await fetch(`${base}/__isolated_test_marker`)
      const marker = await response.json()
      assert.equal(marker.isolated, true)
      assert.equal(marker.storage, 'sqlite-temporary')
      ready = true
      break
    } catch { await new Promise(resolve => setTimeout(resolve, 100)) }
  }
  assert.ok(ready, 'Isolated backend did not start; check BACKEND_PYTHON.')
  vite = await createServer({ root, cacheDir: 'node_modules/.vite-integration', server: { middlewareMode: true }, appType: 'custom' })
  const load = path => vite.ssrLoadModule(`/src/${path}`)
  const { api } = await load('api/axios.ts')
  api.defaults.baseURL = `${base}/api/v1`
  const { authApi } = await load('api/auth.api.ts')
  const { tasksApi } = await load('api/tasks.api.ts')
  const { blockersApi } = await load('api/blockers.api.ts')
  const { activitiesApi } = await load('api/activities.api.ts')
  const { dashboardApi } = await load('api/dashboard.api.ts')
  const { session, tokenExpiresAt } = await load('features/auth/session.ts')
  const { taskFormSchema, taskPayload, taskPatch } = await load('features/tasks/task-form.ts')
  const { blockerFormSchema } = await load('features/blockers/blocker-form.ts')
  const { errorMessage, validationErrors } = await load('lib/errors.ts')
  const { localDateInput } = await load('lib/format.ts')
  const { queryClient } = await load('lib/query-client.ts')
  const signIn = async credential => {
    const response = await authApi.login(credential)
    const generation = session.begin()
    session.setToken(response.access_token, generation)
    const user = await authApi.me()
    session.complete(user, generation)
    return response
  }
  const expectStatus = async (request, status) => {
    try { await request; assert.fail(`Expected HTTP ${status}`) }
    catch (error) { assert.equal(error.response?.status, status) }
  }
  await check('unauthenticated requests return 401', async () => { await expectStatus(authApi.me(), 401) })()
  let firstLogin
  await check('credential exchange, JWT header, current-user retrieval', async () => {
    firstLogin = await signIn('isolated-user-one')
    assert.equal(session.getSnapshot().user.email, 'isolated-user-one@example.invalid')
    assert.ok(tokenExpiresAt(firstLogin.access_token) > Date.now())
  })()
  const input = { title: 'Integration task Alpha', description: 'A literal 100% search', status: 'IN_PROGRESS', priority: 'HIGH', progress_percentage: 30, due_date: '2020-01-01T12:00:00.000Z' }
  let task
  await check('task creation and detail response decoding', async () => {
    task = await tasksApi.create(input)
    assert.equal(task.progress_percentage, 30)
    assert.equal((await tasksApi.detail(task.id)).title, input.title)
  })()
  await check('search, status, priority, sorting, pagination', async () => {
    await tasksApi.create({ ...input, title: 'Beta', status: 'TODO', due_date: null })
    const filtered = await tasksApi.list({ search: 'Alpha', task_status: 'IN_PROGRESS', priority: 'HIGH' })
    assert.equal(filtered.total, 1)
    assert.equal((await tasksApi.list({ search: '%' })).total, 2)
    const page = await tasksApi.list({ page: 2, page_size: 1, sort_by: 'title', sort_order: 'asc' })
    assert.equal(page.total_pages, 2)
    assert.equal(page.items[0].title, input.title)
  })()
  await check('task updates, nullable clearing, backend progress normalization', async () => {
    const done = await tasksApi.update(task.id, { status: 'COMPLETED', progress_percentage: 20 })
    assert.equal(done.progress_percentage, 100)
    assert.ok(done.completed_at)
    const reopened = await tasksApi.update(task.id, { progress_percentage: 35, description: null, due_date: null })
    assert.equal(reopened.status, 'IN_PROGRESS')
    assert.equal(reopened.description, null)
    assert.equal(reopened.due_date, null)
    await tasksApi.update(task.id, { due_date: input.due_date })
  })()
  let blocker
  await check('blocker create/list/resolve/reopen', async () => {
    blocker = await blockersApi.create(task.id, 'Waiting for an answer')
    assert.equal((await blockersApi.list(task.id)).length, 1)
    assert.equal((await blockersApi.resolve(task.id, blocker.id, true)).is_resolved, true)
    assert.equal((await blockersApi.resolve(task.id, blocker.id, false)).resolved_at, null)
  })()
  await check('dashboard aggregates and status/priority distributions', async () => {
    const summary = await dashboardApi.summary()
    assert.equal(summary.total_tasks, 2)
    assert.equal(summary.overdue_tasks, 1)
    assert.equal(summary.unresolved_blockers, 1)
    assert.equal((await dashboardApi.statuses()).reduce((sum, row) => sum + row.count, 0), 2)
    assert.equal((await dashboardApi.priorities()).reduce((sum, row) => sum + row.count, 0), 2)
    assert.equal((await dashboardApi.overdue()).items[0].id, task.id)
  })()
  await check('task and workspace activity metadata', async () => {
    const activity = await activitiesApi.task(task.id, 100)
    assert.ok(activity.some(item => item.activity_type === 'BLOCKER_REOPENED'))
    assert.ok(activity.some(item => item.activity_type === 'TASK_CREATED'))
    assert.ok((await activitiesApi.recent(100)).length >= activity.length)
  })()
  await check('server validation maps to form fields and preserves session', async () => {
    try { await tasksApi.update(task.id, { title: '' }); assert.fail('Expected 422') }
    catch (error) { assert.equal(error.response?.status, 422); assert.equal(validationErrors(error)[0].field, 'title'); assert.equal(errorMessage(error), 'Request validation failed') }
    assert.ok(session.getSnapshot().user)
  })()
  await check('cross-user ownership prevents task/blocker access', async () => {
    session.clear()
    await signIn('isolated-user-two')
    assert.equal((await tasksApi.list()).total, 0)
    await expectStatus(tasksApi.detail(task.id), 404)
    await expectStatus(blockersApi.list(task.id), 404)
    session.clear()
    await signIn('isolated-user-one')
  })()
  await check('blocker/task delete returns 204 and cascades history', async () => {
    await blockersApi.remove(task.id, blocker.id)
    assert.equal((await blockersApi.list(task.id)).length, 0)
    await tasksApi.remove(task.id)
    await expectStatus(tasksApi.detail(task.id), 404)
    await expectStatus(activitiesApi.task(task.id), 404)
    assert.equal((await dashboardApi.summary()).total_tasks, 1)
  })()
  await check('Zod form boundaries and timezone-aware request conversion', async () => {
    const valid = { ...input, due_date: '2027-01-01T12:30', description: '' }
    assert.ok(taskFormSchema.safeParse(valid).success)
    for (const bad of [{ ...valid, title: '   ' }, { ...valid, progress_percentage: 101 }, { ...valid, progress_percentage: 1.5 }, { ...valid, due_date: 'invalid' }, { ...valid, description: 'x'.repeat(20001) }]) assert.equal(taskFormSchema.safeParse(bad).success, false)
    assert.equal(taskPayload({ ...valid, due_date: '' }).due_date, null)
    assert.match(taskPayload(valid).due_date, /Z$/)
    const timestamp = '2027-01-01T07:00:00'
    assert.equal(taskPayload({ ...valid, due_date: localDateInput(timestamp) }).due_date, `${timestamp}.000Z`)
    assert.equal(taskPayload({ ...valid, due_date: localDateInput(`${timestamp}Z`) }).due_date, `${timestamp}.000Z`)
    assert.deepEqual(taskPatch(valid, { progress_percentage: true }), { progress_percentage: 30 })
    assert.deepEqual(taskPatch({ ...valid, due_date: '', description: '' }, { due_date: true, description: true }), { due_date: null, description: null })
    assert.equal(blockerFormSchema.safeParse({ description: '   ' }).success, false)
    assert.equal(blockerFormSchema.safeParse({ description: 'x'.repeat(2001) }).success, false)
  })()
  await check('concurrent dashboard reads and task writes keep committed data', async () => {
    const before = (await dashboardApi.summary()).total_tasks
    await Promise.all([
      ...Array.from({ length: 5 }, (_, index) => tasksApi.create({ ...input, title: `Concurrent ${index}`, due_date: null })),
      ...Array.from({ length: 10 }, () => dashboardApi.summary()),
      ...Array.from({ length: 5 }, () => activitiesApi.recent()),
    ])
    assert.equal((await dashboardApi.summary()).total_tasks, before + 5)
  })()
  await check('401 clears token, authenticated user, and private Query cache', async () => {
    queryClient.setQueryData(['workspace', 1, 'private'], { title: 'Disposable test data' })
    const generation = session.begin()
    session.setToken('invalid-isolated-token', generation)
    await expectStatus(authApi.me(), 401)
    assert.equal(session.getToken(), null)
    assert.equal(session.getSnapshot().user, null)
    assert.equal(queryClient.getQueryCache().getAll().length, 0)
  })()
  session.clear()
  console.log(`\n${count} integration groups passed against the real FastAPI routes and SQLite. Google verification was stubbed only in the disposable test process.`)
} catch (error) {
  console.error(error instanceof Error ? error.message : 'Integration test failed.')
  process.exitCode = 1
} finally {
  if (vite) await vite.close()
  child.kill()
  if (child.exitCode === null) await Promise.race([once(child, 'exit'), new Promise(resolve => setTimeout(resolve, 3000))])
}
