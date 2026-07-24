import api from './axios'

export const login = (data: any) => {
  return api.post('/auth/login', data)
}
export const signup = (data: any) => {
  return api.post('/auth/signup', data)
}
export const isAuthenticated = () => {
  const token = localStorage.getItem("authToken")
  
  return !!token && token !== "undefined"
}

export const analyzeATS = (data: any) => {
  return api.post("/resume/analyze", data)
}

export const tailorResume = (data: any) => {
  return api.post("/resume/tailor", data)
}

export const gapAnalysis = (data: any) => {
  return api.post("/resume/gap-analysis", data)
}