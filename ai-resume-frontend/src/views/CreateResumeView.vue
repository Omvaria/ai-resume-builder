<template>
  <div class="create-resume-page">
    <div class="overlay">
      <div class="form-glass-card">
        <h1 class="form-title">
          Create New Resume
        </h1>

        <p class="form-subtitle">
          Fill in these details so the AI can initialise your resume properly.
        </p>

        <v-alert
          v-if="errorMessage"
          type="warning"
          variant="tonal"
          class="mb-4"
          closable
          @click:close="errorMessage = ''"
        >
          {{ errorMessage }}
        </v-alert>

        <v-text-field
          v-model="title"
          label="Resume Title (e.g. Full Stack Developer)"
          variant="outlined"
          color="cyan"
          theme="dark"
          class="mb-2"
          :disabled="loading"
          clearable
          @keyup.enter="createResume"
        />

        <v-select
          v-model="industry"
          label="Select Industry"
          :items="industries"
          variant="outlined"
          color="cyan"
          theme="dark"
          class="mb-2"
          :disabled="loading"
          :menu-props="{
            contentClass: 'select-glass-menu',
            offset: [4, 0]
          }"
        />

        <v-btn
          block
          class="action-btn"
          :loading="loading"
          :disabled="loading"
          @click="createResume"
        >
          Initialize Workspace
        </v-btn>

        <v-btn
          block
          variant="text"
          class="mt-2 text-grey-lighten-1"
          :disabled="loading"
          @click="goToDashboard"
        >
          Back to Dashboard
        </v-btn>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue"
import { useRouter } from "vue-router"

import api from "../api/axios"
import { useTemplateStore } from "../stores/templateStore"

const router = useRouter()
const templateStore = useTemplateStore()

const title = ref("")
const industry = ref("")
const loading = ref(false)
const errorMessage = ref("")

const industries = [
  "Software Engineering",
  "Data Science",
  "MBA",
  "Finance",
  "Banking",
  "Marketing",
  "Human Resources"
]

const normaliseTemplateType = (template: string | undefined): string => {
  const selectedTemplate = String(template || "")
    .trim()
    .toLowerCase()
    .replace(/\s+/g, "_")

  const allowedTemplates = [
    "simple_ats",
    "professional_ats",
    "executive_modern",
    "europass"
  ]

  if (allowedTemplates.includes(selectedTemplate)) {
    return selectedTemplate
  }

  return "professional_ats"
}

const extractResumeId = (responseData: any): number | null => {
  const possibleId =
    responseData?.id ??
    responseData?.resume_id ??
    responseData?.resume?.id

  const parsedId = Number(possibleId)

  if (!Number.isInteger(parsedId) || parsedId <= 0) {
    return null
  }

  return parsedId
}

const createResume = async (): Promise<void> => {
  errorMessage.value = ""

  const cleanTitle = title.value.trim()
  const cleanIndustry = industry.value.trim()

  if (!cleanTitle) {
    errorMessage.value = "Please enter a resume title."
    return
  }

  if (!cleanIndustry) {
    errorMessage.value = "Please select an industry."
    return
  }

  const token = localStorage.getItem("authToken")

  if (!token) {
    errorMessage.value = "Your login session is missing. Please log in again."
    await router.push("/login")
    return
  }

  loading.value = true

  try {
    let selectedTemplate = String(
      templateStore.selectedTemplate || "professional_ats"
    )
      .trim()
      .toLowerCase()
      .replace(/\s+/g, "_")

    const validTemplates = [
      "simple_ats",
      "professional_ats",
      "executive_modern",
      "europass"
    ]

    if (!validTemplates.includes(selectedTemplate)) {
      selectedTemplate = "professional_ats"
    }

    const payload = {
      title: cleanTitle,
      industry: cleanIndustry,
      template_type: selectedTemplate
    }

    console.log("Creating resume with payload:", payload)

    const response = await api.post(
      "/resumes/create",
      payload,
      {
        headers: {
          Authorization: `Bearer ${token}`,
          "Content-Type": "application/json"
        }
      }
    )

    console.log("Create resume response:", response.data)

    const possibleResumeId =
      response.data?.id ??
      response.data?.resume_id ??
      response.data?.resume?.id

    const resumeId = Number(possibleResumeId)

    if (!Number.isInteger(resumeId) || resumeId <= 0) {
      console.error(
        "Resume ID was not returned by the backend:",
        response.data
      )

      errorMessage.value =
        "The resume was created, but its ID was not returned by the server."

      return
    }

    await router.push({
      name: "resume-builder",
      params: {
        id: resumeId
      }
    })
  } catch (error: any) {
    console.error("Failed to initialize resume:", error)
    console.error("Status:", error?.response?.status)
    console.error("Backend response:", error?.response?.data)

    const status = error?.response?.status
    const backendDetail = error?.response?.data?.detail

    if (status === 401) {
      localStorage.removeItem("authToken")

      errorMessage.value =
        "Your login session has expired. Please log in again."

      return
    }

    if (Array.isArray(backendDetail)) {
      errorMessage.value = backendDetail
        .map((item: any) => {
          const field = Array.isArray(item?.loc)
            ? item.loc[item.loc.length - 1]
            : "field"

          return `${field}: ${item?.msg || "Invalid value"}`
        })
        .join(" | ")

      return
    }

    if (typeof backendDetail === "string") {
      errorMessage.value = backendDetail
      return
    }

    errorMessage.value =
      `Failed to initialize the resume${
        status ? ` — server returned ${status}` : ""
      }. Check the backend terminal.`
  } finally {
    loading.value = false
  }
}

const goToDashboard = async (): Promise<void> => {
  await router.push("/dashboard")
}
</script>

<style scoped>
.create-resume-page {
  height: 100vh;
  min-height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.overlay {
  width: 100%;
  height: 100%;
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 24px;
  background: rgba(10, 12, 22, 0.3);
}

.form-glass-card {
  width: 100%;
  max-width: 440px;
  padding: 40px;
  border-radius: 24px;
  background: rgba(255, 255, 255, 0.04);
  backdrop-filter: blur(20px) saturate(120%);
  -webkit-backdrop-filter: blur(20px) saturate(120%);
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: white;
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
}

.form-title {
  font-size: 1.85rem;
  font-weight: 700;
  text-align: center;
  margin-bottom: 4px;
}

.form-subtitle {
  text-align: center;
  color: rgba(255, 255, 255, 0.65);
  font-size: 0.85rem;
  margin-bottom: 32px;
}

.action-btn {
  height: 46px;
  background: linear-gradient(
    135deg,
    #00e5ff 0%,
    #7c4dff 100%
  ) !important;
  color: white !important;
  font-weight: bold !important;
  text-transform: none;
}

:deep(.select-glass-menu) {
  background: rgba(20, 24, 40, 0.9) !important;
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px !important;
}

@media (max-width: 600px) {
  .form-glass-card {
    padding: 28px 22px;
  }

  .form-title {
    font-size: 1.55rem;
  }
}
</style>