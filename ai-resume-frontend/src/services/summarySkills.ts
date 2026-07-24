import api from "axios"

export interface GenerateSummarySkillsPayload {
  job_title: string
  department?: string
  experience_level?: string
  job_description?: string
  current_skills: string[]
  education?: string
  experience?: string
}

export interface GenerateSummarySkillsResponse {
  professional_summary: string
  technical_skills: string[]
  soft_skills: string[]
  keywords: string[]
}

function getAuthToken(): string {
  return (
    localStorage.getItem("authToken") ||
    localStorage.getItem("token") ||
    ""
  )
}

export async function generateSummaryAndSkills(
  payload: GenerateSummarySkillsPayload
): Promise<GenerateSummarySkillsResponse> {
  const token = getAuthToken()

  if (!token) {
    throw new Error(
      "Authentication token is missing. Please log in again."
    )
  }

  const response = await api.post<GenerateSummarySkillsResponse>(
    "/resumes/generate-summary-skills",
    payload,
    {
      headers: {
        Authorization: `Bearer ${token}`
      }
    }
  )

  return response.data
}