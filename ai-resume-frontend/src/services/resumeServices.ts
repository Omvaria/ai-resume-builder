import api from "../api/axios"

const getAuthHeader = () => {
  const token = localStorage.getItem("authToken")

  return {
    Authorization: `Bearer ${token}`,
  }
}

export const updateResumeMetadata = async (id: number, data: any) => {
  const response = await api.put(`/resumes/${id}`, data, {
    headers: getAuthHeader(),
  })

  return response.data
}

export const addSectionApi = async (
  resumeId: number,
  sectionType: string,
  content: string
) => {
  const response = await api.post(
    "/resumes/add-section",
    {
      resume_id: resumeId,
      section_type: sectionType,
      content,
    },
    {
      headers: getAuthHeader(),
    }
  )

  return response.data
}

export const updateSectionApi = async (
  sectionId: number,
  content: string
) => {
  const response = await api.put(
    `/resumes/update-section/${sectionId}`,
    {
      content,
    },
    {
      headers: getAuthHeader(),
    }
  )

  return response.data
}