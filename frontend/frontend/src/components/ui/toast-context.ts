import { createContext, useContext } from 'react'

export type Notice = { id: number; message: string; tone: 'success' | 'error' }
export const ToastContext = createContext<(message: string, tone?: Notice['tone']) => void>(() => {})
export function useToast() { return useContext(ToastContext) }
