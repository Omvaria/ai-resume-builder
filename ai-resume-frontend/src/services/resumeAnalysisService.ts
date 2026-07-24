import api from "../api/axios"

export const getResumeAnalysis = async (resumeId: number) => {
  const response = await api.get(`/resumes/analysis/${resumeId}`)

  return response.data
}