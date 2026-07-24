<template>
  <div class="page-background">
    <v-container class="py-10">
      <div class="d-flex align-center mb-8">
        <h1 class="text-h4 font-weight-bold text-white">My Resumes</h1>
        <v-spacer />
        <v-btn color="cyan-accent-2" variant="outlined" to="/dashboard">
          Dashboard
        </v-btn>
      </div>

      <v-row>
        <v-col
          v-for="resume in resumes"
          :key="resume.id"
          cols="12"
          md="6"
          lg="4"
        >
          <v-card class="glass-card pa-5" elevation="10">
            <div class="card-header">
              <div class="resume-title">
                {{ resume.title }}
              </div>

              <v-btn
                variant="text"
                color="error"
                size="small"
                @click="deleteResume(resume.id)"
                title="Delete Resume"
                class="delete-btn"
              >
                <v-icon>mdi-close-circle</v-icon>
              </v-btn>
            </div>

            <div class="resume-info mt-4">
              <p class="resume-id">
                Resume ID: {{ resume.id }}
              </p>

              <p class="industry">
                Industry: {{ resume.industry }}
              </p>
            </div>

            <div class="analyze-wrapper">
              <v-btn
                color="warning"
                size="small"
                class="analyze-btn"
                @click="analyzeResume(resume.id)"
              >
                Analyze
              </v-btn>
            </div>

            <v-card-actions class="card-actions px-0 pt-4">
              <v-btn
                color="cyan-accent-2"
                variant="outlined"
                @click="editResume(resume.id)"
              >
                Open
              </v-btn>

              <v-btn
                color="success"
                variant="outlined"
                @click="downloadResume(resume.id)"
              >
                Download PDF
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-col>
      </v-row>

      <v-alert
        v-if="resumes.length === 0"
        type="info"
        class="mt-5"
        variant="tonal"
      >
        No resumes found.
      </v-alert>
    </v-container>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue"
import { useRouter } from "vue-router"
import api from "../api/axios"

const router = useRouter()
const resumes = ref<any[]>([])

const loadResumes = async () => {
  try {
    const token = localStorage.getItem("authToken")

    console.log("Token:", token)

    if (!token) {
      router.push("/login")
      return
    }

    const response = await api.get("/resumes/all", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })

    console.log("Resumes API Response:", response.data)

    resumes.value = Array.isArray(response.data) ? response.data : []
  } catch (error: any) {
    console.error("Failed to load resumes:", error.response?.data || error)

    if (error.response?.status === 401) {
    localStorage.removeItem("authToken")
    router.push("/login")
  }
  }
}

const analyzeResume = (id: number) => {
  router.push(`/resume-analysis/${id}`)
}

const editResume = (id: number) => {
  router.push(`/resume-editor/${id}`)
}

const deleteResume = async (id: number) => {
  if (!confirm("Are you sure you want to delete this resume?")) return

  try {
    const token = localStorage.getItem("authToken")

    await api.delete(`/resumes/delete/${id}`, {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })

    await loadResumes()
  } catch (error) {
    console.error("Delete failed:", error)
    alert("Failed to delete resume.")
  }
}

const downloadResume = async (id: number) => {
  try {
    const token = localStorage.getItem("authToken")

    if (!token) {
      router.push("/login")
      return
    }

    const response = await api.get(`/resumes/download/${id}`, {
  headers: { Authorization: `Bearer ${token}` },
  responseType: "blob",
})

    const blob = new Blob([response.data], {
      type: "application/pdf",
    })

    const url = window.URL.createObjectURL(blob)
    const link = document.createElement("a")

    link.href = url
    link.download = `resume_${id}.pdf`
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    window.URL.revokeObjectURL(url)
  } catch (error: any) {
    console.error("Download failed:", error.response || error)

    if (error.response?.status === 500) {
      alert("Backend PDF generator error. Check FastAPI terminal.")
    } else {
      alert("Failed to download PDF.")
    }
  }
}

onMounted(loadResumes)
</script>

<style scoped>
.page-background {
  min-height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
}

.glass-card {
  min-height: 280px;
  background: rgba(255, 255, 255, 0.08) !important;
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: white;
  border-radius: 16px;
}

.card-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
}

.resume-title {
  flex: 1;
  font-size: 1.25rem;
  font-weight: 700;
  line-height: 1.35;
  color: white;
  white-space: normal;
  word-break: normal;
  overflow-wrap: break-word;
  max-width: 100%;
}

.delete-btn {
  min-width: 36px;
  flex-shrink: 0;
}

.resume-info {
  display: block;
}

.resume-id {
  margin: 0 0 12px 0;
  color: #b0bec5;
  font-size: 0.95rem;
}

.industry {
  margin: 0;
  color: white;
  font-size: 0.98rem;
  line-height: 1.4;
  white-space: normal;
  word-break: normal;
  overflow-wrap: break-word;
}

.analyze-wrapper {
  display: flex;
  justify-content: center;
  margin-top: 18px;
}

.analyze-btn {
  min-width: 120px;
  font-weight: 700;
}

.card-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
</style>