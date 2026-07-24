import api from "axios"


export interface ATSScoreResponse {
  ats_score: number
  match_score: number
  matched_keywords: string[]
  missing_keywords: string[]
  resume_keyword_count: number
  job_keyword_count: number
  message: string
}


export const getATSScore = async (
  resumeText: string,
  jobDescription: string
): Promise<ATSScoreResponse> => {
  const cleanedResumeText =
    String(resumeText || "").trim()

  const cleanedJobDescription =
    String(jobDescription || "").trim()

  if (!cleanedResumeText) {
    throw new Error(
      "Resume text is required."
    )
  }

  if (!cleanedJobDescription) {
    throw new Error(
      "Job description is required."
    )
  }

  try {
    const response =
      await api.post<ATSScoreResponse>(
        "/resumes/ats-score",
        {
          resume_text: cleanedResumeText,
          job_description:
            cleanedJobDescription
        }
      )

    return response.data

  } catch (error: any) {
    console.error(
      "ATS score request failed:",
      error.response?.data ||
      error.message
    )

    throw new Error(
      error.response?.data?.detail ||
      "Unable to calculate ATS score."
    )
  }
}