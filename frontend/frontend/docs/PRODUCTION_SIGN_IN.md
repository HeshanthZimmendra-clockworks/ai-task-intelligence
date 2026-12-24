# Production Google sign-in recovery

Frontend: https://ai-task-intelligence-alpha.vercel.app
API: https://ai-task-intelligence.onrender.com/api/v1

## Confirmed diagnosis

On 2026-12-21, the live /login page served /assets/index-CRR0gmUN.js.
That public bundle contains the missing-Google-client-ID error message and the
Render API URL, but does not contain the configured public Google Web client ID.
The current local src/config/public.ts and .env.production already include the
public client ID, so the deployed bundle needs replacement with a fresh build.

An OPTIONS request to Render /api/v1/auth/google with Origin set to
https://ai-task-intelligence-alpha.vercel.app returned HTTP 400,
`Disallowed CORS origin`, with no Access-Control-Allow-Origin header. Correcting
the frontend client ID alone does not resolve this separate backend setting.

## Vercel project settings

Use the project serving ai-task-intelligence-alpha.vercel.app.
Repository root directory: frontend/frontend. Framework: Vite. Build command:
npm run build. Output: dist. Node version: 26.x.

Set these variables for Production (and Preview if you test preview domains):

```dotenv
VITE_API_BASE_URL=https://ai-task-intelligence.onrender.com/api/v1
VITE_GOOGLE_CLIENT_ID=1099249932282-huml3rlq30t86kdbho742gr37maehu0e.apps.googleusercontent.com
```

This is a public OAuth client ID, not a client secret. It must match
GOOGLE_CLIENT_ID on Render. Remove any blank/stale override in Vercel.
Redeploy the latest source after saving. Existing browser bundles do not change
when project environment settings are edited. If redeploying an old deployment,
confirm its source includes src/config/public.ts and the current .env.production;
otherwise deploy the latest commit instead. Use a fresh build without the prior
build cache for the recovery deployment.

The tracked .env.production contains only public values. The ignored local .env
is not a reliable source of cloud build variables.

## Render environment

Append https://ai-task-intelligence-alpha.vercel.app to the existing CORS_ORIGINS
JSON array. Preserve any existing allowed origins. For example:

```json
["http://localhost:5173","http://localhost:3000","https://ai-task-intelligence.vercel.app","https://ai-task-intelligence-alpha.vercel.app"]
```

Save the environment change and allow Render to restart/redeploy the service.
Do not reset the database or run a migration. Do not use a wildcard origin.

The backend source defaults, .env.example, and the existing local .env CORS line
were inspected and corrected to include the alpha domain, preserving existing
origins. Direct ASGI preflight tests pass for all four allowed origins and reject
an untrusted origin. The backend and frontend public Google client IDs match.
The live Render preflight still returned 400 after this local correction: deploy
the backend change and update Render's CORS_ORIGINS override if it is configured.
See BACKEND_CORS_REVIEW.md for the complete changed source/example files and checks.

## Google OAuth Web client

For the same Google Web client, add this Authorized JavaScript origin:

```text
https://ai-task-intelligence-alpha.vercel.app
```

Do not add /login or /api/v1 to the origin. Preserve localhost origins for local
development. This implementation uses the Google JavaScript credential callback,
so /login is not a Google OAuth redirect endpoint.

## Verify

From the frontend root:

```powershell
npm run lint
npm run build
npm run check:react
```

Expected: all pass and the built JavaScript contains the configured public Google
client ID and Render API URL. The missing-configuration error should no longer
appear in the newly deployed app.

After Render updates, this read-only check should return HTTP 200 and the exact
Vercel origin in Access-Control-Allow-Origin:

```powershell
Invoke-WebRequest 'https://ai-task-intelligence.onrender.com/api/v1/auth/google' `
  -Method Options `
  -Headers @{
    Origin = 'https://ai-task-intelligence-alpha.vercel.app'
    'Access-Control-Request-Method' = 'POST'
    'Access-Control-Request-Headers' = 'content-type'
  }
```

Then reload the production /login page and complete Google sign-in. A real
credential exchange remains user-assisted verification. No backend secrets are
required in the frontend or in chat.

References: [Vercel environment variables](https://vercel.com/docs/environment-variables),
[Google authorized JavaScript origins](https://developers.google.com/identity/gsi/web/guides/get-google-api-clientid).
