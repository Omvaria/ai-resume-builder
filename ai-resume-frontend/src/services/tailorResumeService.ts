import api from "../api/axios"

export interface TailorResumeResponse {
  professional_summary: string
  tailored_description: string
  tailored_resume: string
  demonstrated_skills: string[]
  developing_skills: string[]
  matched_skills: string[]
  missing_skills: string[]
  recommended_keywords: string[]
  improvement_suggestions: string[]
}

export const tailorResumeApi = async (
  resumeText: string,
  jobDescription: string
): Promise<TailorResumeResponse> => {
  const cleanedResumeText =
    String(resumeText || "").trim()

  const cleanedJobDescription =
    String(jobDescription || "").trim()

  if (!cleanedResumeText) {
    throw new Error("Resume text is required.")
  }

  if (!cleanedJobDescription) {
    throw new Error("Job description is required.")
  }

  try {
    const response =
      await api.post<TailorResumeResponse>(
        "/resumes/tailor-resume",
        {
          resume_text: cleanedResumeText,
          job_description: cleanedJobDescription
        }
      )

    console.log(
      "Tailoring backend response:",
      response.data
    )

    return response.data

  } catch (error: any) {
    console.error(
      "Tailoring service error:",
      {
        status: error.response?.status,
        data: error.response?.data,
        message: error.message,
        url: error.config?.url
      }
    )

    const backendDetail =
      error.response?.data?.detail

    const backendMessage =
      error.response?.data?.message

    throw new Error(
      typeof backendDetail === "string"
        ? backendDetail
        : typeof backendMessage === "string"
          ? backendMessage
          : error.message ||
            "Failed to tailor resume."
    )
  }
}