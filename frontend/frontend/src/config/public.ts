// Public browser configuration only. These values are intentionally bundled.
// Never put OAuth client secrets, JWT signing keys, or database credentials here.
export const googleClientId = import.meta.env.VITE_GOOGLE_CLIENT_ID?.trim()
  || '1099249932282-huml3rlq30t86kdbho742gr37maehu0e.apps.googleusercontent.com'

export const apiBaseUrl = import.meta.env.VITE_API_BASE_URL?.trim()
  || (import.meta.env.PROD
    ? 'https://ai-task-intelligence.onrender.com/api/v1'
    : 'http://127.0.0.1:8000/api/v1')
