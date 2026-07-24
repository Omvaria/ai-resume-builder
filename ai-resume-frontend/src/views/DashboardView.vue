<template>
  <div class="dashboard-page">
    <v-app-bar class="nav-glass-bar" elevation="0">
      <v-app-bar-title class="text-white font-weight-bold tracking-wide pl-4">
        Skilled-gap resume building with AI
      </v-app-bar-title>
      <v-spacer></v-spacer>
      <v-btn to="/my-resumes" variant="text" class="text-white font-weight-bold mr-2 nav-link-btn">My Resumes</v-btn>
      <v-btn to="/create-resume" variant="text" class="text-white font-weight-bold mr-4 nav-link-btn">Create Resume</v-btn>
    </v-app-bar>

    <v-main>
      <v-container class="py-10 content-wrapper">
        <h1 class="text-h3 font-weight-bold text-white mb-6">
          Welcome, <span class="text-cyan-accent-2">{{ username }}</span>
        </h1>
        <v-row class="mb-6">
          <v-col cols="12" sm="6" md="4">
            <div class="stat-glass-card">
              <div class="text-caption text-grey-lighten-1 uppercase tracking-wider mb-1">Total Resumes</div>
              <div class="text-h4 font-weight-bold text-white">{{ totalResumes }}</div>
            </div>
          </v-col>
          <v-col cols="12" sm="6" md="4">
            <div class="stat-glass-card">
              <div class="text-caption text-grey-lighten-1 uppercase tracking-wider mb-1">Total Sections</div>
              <div class="text-h4 font-weight-bold text-white">{{ totalSections }}</div>
            </div>
          </v-col>
        </v-row>

        <h1 class="text-h4 font-weight-bold text-white mt-10 mb-6">Choose Your Resume Template</h1>
        <TemplateSectionView />

        <v-row class="mt-12 mb-6" justify="center">
          <v-col cols="auto">
            <v-btn color="error" variant="flat" size="large" @click="logout">Logout</v-btn>
          </v-col>
        </v-row>
      </v-container>
    </v-main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue"
import { useRouter } from "vue-router"
import { getDashboard } from "../services/dashboardServices"
import TemplateSectionView from "./TempletSectionview.vue"

const router = useRouter()

const username = ref("User")
const totalResumes = ref(0)
const totalSections = ref(0)

const fetchData = async () => {
  const token = localStorage.getItem("authToken")

  if (!token) {
    router.push("/login")
    return
  }

  try {
    const data = await getDashboard()

    console.log("Dashboard Response:", data)

    username.value = data.user || "User"
    totalResumes.value = data.total_resumes || 0
    totalSections.value = data.total_sections || 0
  } catch (error: any) {
    console.error("Dashboard fetch failed:", error)

    if (error.response?.status === 401) {
      localStorage.removeItem("authToken")
      router.push("/login")
    }
  }
}

onMounted(fetchData)

const logout = () => {
  localStorage.removeItem("authToken")
  router.push("/login")
}
</script>

<style scoped>
.dashboard-page {
  min-height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-attachment: fixed;
}
.nav-glass-bar { background: rgba(255, 255, 255, 0.05) !important; backdrop-filter: blur(10px); }
.stat-glass-card {
  padding: 24px;
  border-radius: 20px;
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.1);
}
</style>