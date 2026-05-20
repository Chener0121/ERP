import api from './index'
import type { LoginRequest, TokenResponse, UserInfo } from '@/types'

export function login(data: LoginRequest) {
  return api.post<TokenResponse>('/auth/login', data)
}

export function refreshToken(refresh_token: string) {
  return api.post<TokenResponse>('/auth/refresh', { refresh_token })
}

export function getMe() {
  return api.get<UserInfo>('/auth/me')
}

export function changePassword(data: { old_password: string; new_password: string }) {
  return api.put('/auth/me/password', data)
}
