import api from "../api/axios"

export const analyzeGap = async (
  resumeText: string,
  jobDescription: string
) => {
  const response = await api.post("/resumes/gap-analysis", {
    resume_text: resumeText,
    job_description: jobDescription,
  })

  return response.data
}