import api from "../api/axios"

export const getResume = async (id: number) => {
  const token = localStorage.getItem("authToken")
  // Make sure this endpoint returns the object containing 
  // title, experiences, education, etc., all in one response
  const response = await api.get(`/resumes/${id}`, {
    headers: { Authorization: `Bearer ${token}` }
  })
  
  // LOG THIS TO DEBUG:
  console.log("Full Resume Data Loaded:", response.data)
  return response.data
}