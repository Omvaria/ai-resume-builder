import api from "../api/axios"

export const getATSScore = async (
  resumeText: string,
  jobDescription: string
) => {
  const response = await api.post("/resumes/ats-score", {
    resume_text: resumeText,
    job_description: jobDescription,
  })

  return response.data
}