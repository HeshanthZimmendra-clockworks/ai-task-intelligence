# Complete foundation replacement files

These changes have already been applied to the workspace. No manual replacement is required.
Run all commands from D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend.
npm run check:react checks module identity; npm run build compiles strict TypeScript and bundles Vite; npm run lint checks code and Hooks rules. Expected: all exit 0.
package-lock.json is the complete npm-generated lockfile in the project root, updated by installation; it is provided as that file rather than duplicated here.

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\package.json

````
{
  "name": "frontend",
  "private": true,
  "version": "0.0.0",
  "type": "module",
  "scripts": {
    "dev": "vite",
    "build": "tsc -b && vite build",
    "lint": "eslint .",
    "check:react": "node scripts/verify-react.mjs",
    "preview": "vite preview"
  },
  "dependencies": {
    "@hookform/resolvers": "7.0.24",
    "@tailwindcss/vite": "4.3.5",
    "@tanstack/react-query": "5.108.9",
    "axios": "1.22.0",
    "lucide-react": "1.94.0",
    "react": "^19.3.1",
    "react-dom": "^19.3.1",
    "react-hook-form": "7.94.0",
    "react-router-dom": "7.18.8",
    "recharts": "3.11.3",
    "tailwindcss": "4.3.5",
    "zod": "4.6.7"
  },
  "devDependencies": {
    "@eslint/js": "^10.0.1",
    "@types/node": "^26.6.12",
    "@types/react": "^19.3.4",
    "@types/react-dom": "^19.3.0",
    "@vitejs/devtools": "^0.9.2",
    "@vitejs/devtools-rolldown": "^0.9.2",
    "@vitejs/devtools-vite": "^0.9.2",
    "@vitejs/plugin-react": "^6.3.1",
    "eslint": "^10.17.0",
    "eslint-plugin-react-hooks": "^7.1.1",
    "eslint-plugin-react-refresh": "^0.5.8",
    "globals": "^17.15.0",
    "typescript": "~6.0.3",
    "typescript-eslint": "^8.76.0",
    "vite": "^8.4.5"
  }
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\vite.config.ts

````
import react from '@vitejs/plugin-react'
import tailwindcss from '@tailwindcss/vite'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  devtools: {
    // Remove this `apply` property to enable devtools for build as well
    apply: 'serve',
  },
  plugins: [react(), tailwindcss()],
  resolve: { dedupe: ['react', 'react-dom'] },
  server: { host: 'localhost', port: 5173, strictPort: true },
})

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\eslint.config.js

````
import js from '@eslint/js'
import { defineConfig, globalIgnores } from 'eslint/config'
import globals from 'globals'
import tseslint from 'typescript-eslint'
import reactHooks from 'eslint-plugin-react-hooks'
import reactRefresh from 'eslint-plugin-react-refresh'

export default defineConfig([
  globalIgnores(['dist']),
  {
    files: ['**/*.{ts,tsx}'],
    extends: [js.configs.recommended, tseslint.configs.recommended],
    languageOptions: { ecmaVersion: 'latest', globals: globals.browser },
    plugins: { 'react-hooks': reactHooks, 'react-refresh': reactRefresh },
    rules: {
      ...reactHooks.configs.recommended.rules,
      'react-refresh/only-export-components': ['warn', { allowConstantExport: true }],
    },
  },
])

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tsconfig.app.json

````
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.app.tsbuildinfo",
    "target": "es2023",
    "lib": ["ES2023", "DOM"],
    "module": "esnext",
    "types": ["vite/client"],
    "allowArbitraryExtensions": true,
    "skipLibCheck": true,
    "strict": true,

    /* Bundler mode */
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,
    "jsx": "react-jsx",

    /* Linting */
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "erasableSyntaxOnly": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"]
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\tsconfig.node.json

````
{
  "compilerOptions": {
    "tsBuildInfoFile": "./node_modules/.tmp/tsconfig.node.tsbuildinfo",
    "target": "es2023",
    "lib": ["ES2023"],
    "types": ["node"],
    "skipLibCheck": true,
    "strict": true,

    /* Bundler mode */
    "module": "nodenext",
    "allowImportingTsExtensions": true,
    "verbatimModuleSyntax": true,
    "moduleDetection": "force",
    "noEmit": true,

    /* Linting */
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "erasableSyntaxOnly": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["vite.config.ts"]
}

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\.gitignore

````
# Logs
logs
*.log
npm-debug.log*
yarn-debug.log*
yarn-error.log*
pnpm-debug.log*
lerna-debug.log*

node_modules
dist
dist-ssr
*.local
.env
.env.*
!.env.example
test-results
playwright-report

# Editor directories and files
.vscode/*
!.vscode/extensions.json
.idea
.DS_Store
*.suo
*.ntvs*
*.njsproj
*.sln
*.sw?

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\.env.example

````
VITE_API_BASE_URL=http://127.0.0.1:8000/api/v1
# Public Google Web client ID only; must match backend GOOGLE_CLIENT_ID.
VITE_GOOGLE_CLIENT_ID=

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\main.tsx

````
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import "./index.css";
import App from "./App.tsx";
import { QueryClientProvider } from "@tanstack/react-query";
import { queryClient } from "./lib/query-client";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <QueryClientProvider client={queryClient}>
      <App />
    </QueryClientProvider>
  </StrictMode>,
);

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\api\axios.ts

````
import axios from 'axios'

// Authentication headers and session handling are added in the authentication phase.
// Never place Google client secrets, JWT signing keys, or database credentials here.
export const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api/v1',
  timeout: 15_000,
  headers: { Accept: 'application/json' },
})

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\src\lib\query-client.ts

````
import { QueryClient } from '@tanstack/react-query'
import { isAxiosError } from 'axios'

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 30_000,
      retry: (failureCount, error) => {
        if (isAxiosError(error) && error.response && error.response.status < 500) {
          return false
        }
        return failureCount < 2
      },
    },
    mutations: { retry: false },
  },
})

````

## D:\ai-task-intelligence\ai-task-intelligence\frontend\frontend\scripts\verify-react.mjs

````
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

````
