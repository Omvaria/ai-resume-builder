import api from "../api/axios"

export const getResumeSuggestions = async (resumeId: number) => {
  const response = await api.get(`/resumes/suggestions/${resumeId}`)

  return response.data
}