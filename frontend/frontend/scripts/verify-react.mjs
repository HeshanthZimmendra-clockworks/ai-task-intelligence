import assert from 'node:assert/strict'
import { createRequire } from 'node:module'
import { dirname, isAbsolute, relative } from 'node:path'
import { fileURLToPath } from 'node:url'

const projectRoot = dirname(fileURLToPath(new URL('../package.json', import.meta.url)))
const requireFromProject = createRequire(new URL('../package.json', import.meta.url))
const appReact = requireFromProject('react')

for (const name of [
  'react-dom', 'react-router-dom', 'lucide-react',
  '@tanstack/react-query', 'react-hook-form', 'recharts',
]) {
  const dependencyPath = requireFromProject.resolve(name)
  const relativePath = relative(projectRoot, dependencyPath)
  assert.ok(!relativePath.startsWith('..') && !isAbsolute(relativePath),
    `${name} resolves outside the actual Vite project: ${dependencyPath}`)
  const requireFromDependency = createRequire(dependencyPath)
  assert.equal(requireFromDependency('react'), appReact,
    `${name} uses a different React instance from the app renderer`)
  console.log(`${name}: local dependency, shared React instance`)
}

assert.equal(requireFromProject('react/package.json').version,
  requireFromProject('react-dom/package.json').version,
  'React and React DOM versions must match')
console.log('React dependency checks passed.')
