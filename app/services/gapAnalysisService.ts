import api from "axios"


export interface GapAnalysisResponse {
  ats_score: number
  matched_skills: string[]
  missing_skills: string[]
  strengths: string[]
  recommendations: string[]
  recommendation: string
  gap_analysis: string
}


export const getGapAnalysis = async (
  resumeText: string,
  jobDescription: string
): Promise<GapAnalysisResponse> => {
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
      await api.post<GapAnalysisResponse>(
        "/resumes/gap-analysis",
        {
          resume_text: cleanedResumeText,
          job_description:
            cleanedJobDescription
        }
      )

    return {
      ats_score:
        Number(
          response.data.ats_score || 0
        ),

      matched_skills:
        Array.isArray(
          response.data.matched_skills
        )
          ? response.data.matched_skills
          : [],

      missing_skills:
        Array.isArray(
          response.data.missing_skills
        )
          ? response.data.missing_skills
          : [],

      strengths:
        Array.isArray(
          response.data.strengths
        )
          ? response.data.strengths
          : [],

      recommendations:
        Array.isArray(
          response.data.recommendations
        )
          ? response.data.recommendations
          : [],

      recommendation:
        String(
          response.data.recommendation ||
          ""
        ),

      gap_analysis:
        String(
          response.data.gap_analysis ||
          ""
        )
    }

  } catch (error: any) {
    console.error(
      "Gap-analysis request failed:",
      error.response?.data ||
      error.message
    )

    throw new Error(
      error.response?.data?.detail ||
      error.message ||
      "Unable to analyse the skill gap."
    )
  }
}