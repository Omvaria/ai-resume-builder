import { defineStore } from "pinia"

export const useResumeStore = defineStore(
  "resume",
  {
    state: () => ({
      resume: {
        name: "",
        email: "",
        phone: "",
        summary: "",
        skills: "",
        experiences: [],
        education: [],
        projects: [],
        certifications: []
      }
    }),
  }
)