<template>
  <div class="start-page">
    <v-btn
      class="dashboard-btn"
      variant="outlined"
      color="cyan-accent-2"
      @click="goToDashboard"
    >
      Dashboard
    </v-btn>

    <div class="overlay">
      <v-card class="start-card" elevation="12">
        <h1 class="title">
          Start Your Resume Building with AI
        </h1>

        <p class="subtitle">
          Choose how you want to continue.
        </p>

        <v-row class="mt-6">
          <!-- Create New Resume -->
          <v-col cols="12" md="6">
            <v-card
              class="option-card"
              @click="createFromBeginning"
            >
              <h2>Create New Resume</h2>

              <p>
                Start with a blank resume and build it step by step using AI assistance.
              </p>

              <v-btn
                class="action-btn"
                block
                @click.stop="createFromBeginning"
              >
                Create Resume
              </v-btn>
            </v-card>
          </v-col>

          <!-- Edit Existing Resume -->
          <v-col cols="12" md="6">
            <v-card
              class="option-card"
              @click="editExistingResume"
            >
              <h2>Edit Existing Resume</h2>

              <p>
                Open one of your saved resumes and continue editing it.
              </p>

              <v-btn
                class="action-btn"
                block
                @click.stop="editExistingResume"
              >
                My Resumes
              </v-btn>
            </v-card>
          </v-col>
        </v-row>
      </v-card>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from "vue-router"

const router = useRouter()

const goToDashboard = () => {
  router.push("/dashboard")
}

const createFromBeginning = () => {
  router.push("/create-resume")
}

const editExistingResume = () => {
  router.push("/my-resumes")
}
</script>

<style scoped>
.start-page {
  min-height: 100vh;
  position: relative;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.dashboard-btn {
  position: absolute;
  top: 28px;
  right: 32px;
  z-index: 10;
  font-weight: 700;
  border-radius: 12px;
  backdrop-filter: blur(10px);
  background: rgba(255, 255, 255, 0.06) !important;
}

.overlay {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: rgba(10, 12, 22, 0.5);
}

.start-card {
  width: 900px;
  padding: 50px;
  border-radius: 28px;
  background: rgba(255, 255, 255, 0.08) !important;
  backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: white;
}

.title {
  text-align: center;
  font-size: 2.8rem;
  font-weight: 800;
}

.subtitle {
  text-align: center;
  color: #cfd8dc;
  margin-top: 12px;
  font-size: 1.2rem;
}

.option-card {
  height: 250px;
  padding: 35px;
  border-radius: 24px;
  cursor: pointer;
  background: rgba(40, 44, 52, 0.8) !important;
  color: white;
  transition: 0.3s;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

.option-card:hover {
  transform: translateY(-8px);
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.3);
}

.option-card h2 {
  margin-bottom: 15px;
}

.option-card p {
  color: #d6d6d6;
  margin-bottom: auto;
}

.action-btn {
  margin-top: 15px;
  background: linear-gradient(135deg, #00e5ff, #7c4dff) !important;
  color: white !important;
  font-weight: bold;
  height: 45px;
}
</style>