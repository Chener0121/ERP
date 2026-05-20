import { defineStore } from 'pinia'
import { ref } from 'vue'
import { getMe, login as loginApi } from '@/api/auth'
import type { UserInfo, LoginRequest } from '@/types'
import router from '@/router'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<UserInfo | null>(null)
  const token = ref<string | null>(localStorage.getItem('access_token'))

  async function fetchUser() {
    try {
      const res = await getMe()
      user.value = res.data
    } catch {
      logout()
    }
  }

  async function login(data: LoginRequest) {
    const res = await loginApi(data)
    token.value = res.data.access_token
    localStorage.setItem('access_token', res.data.access_token)
    localStorage.setItem('refresh_token', res.data.refresh_token)
    await fetchUser()
    router.push('/')
  }

  function logout() {
    user.value = null
    token.value = null
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    router.push('/login')
  }

  function hasRole(...roles: string[]) {
    if (!user.value) return false
    if (user.value.role === 'admin') return true
    return roles.includes(user.value.role)
  }

  return { user, token, fetchUser, login, logout, hasRole }
})
