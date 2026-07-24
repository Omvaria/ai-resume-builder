import api from "../api/axios"

export const getDashboard = async () => {
  const token = localStorage.getItem("authToken")

  const response = await api.get("/resumes/dashboard", {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  })

  return response.data
}