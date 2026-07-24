<template>
  <div class="login-page">
    <div class="overlay">
      <div class="login-card">
        <h1 class="login-title">Create Account</h1>
        <p class="login-subtitle">Start building AI-powered resumes</p>

        <v-text-field
          label="Username"
          v-model="username"
          variant="outlined"
          color="cyan"
          theme="dark"
        />

        <v-text-field
          label="Full Name"
          v-model="fullName"
          variant="outlined"
          color="cyan"
          theme="dark"
        />

        <v-text-field
          label="Email"
          v-model="email"
          variant="outlined"
          color="cyan"
          theme="dark"
        />

        <v-text-field
          label="Password"
          v-model="password"
          type="password"
          variant="outlined"
          color="cyan"
          theme="dark"
        />

        <v-btn
          block
          class="login-btn"
          :loading="loading"
          :disabled="loading"
          @click="handleSignup"
        >
          Create Account
        </v-btn>

        <p
          v-if="errorMessage"
          class="error-message"
        >
          {{ errorMessage }}
        </p>

        <div class="mt-4 text-center login-footer-text">
          Already have an account?
          <RouterLink to="/login" class="signup-link">
            Login
          </RouterLink>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue"
import { useRouter } from "vue-router"
import api from "../api/axios"

const router = useRouter()

const username = ref("")
const fullName = ref("")
const email = ref("")
const password = ref("")
const loading = ref(false)
const errorMessage = ref("")

const handleSignup = async () => {
  errorMessage.value = ""
  loading.value = true

  try {
    await api.post("/auth/signup", {
      username: username.value,
      full_name: fullName.value,
      email: email.value,
      password: password.value
    })

    alert("Account created successfully! Please login.")

  router.push("/start-resume")
  } catch (error: any) {
    console.error("Signup error:", error)

    errorMessage.value =
      error.response?.data?.detail ||
      "Signup failed. Please try again."
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page {
  height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
}

.overlay {
  width: 100%;
  height: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
  background: rgba(10, 12, 22, 0.3);
}

.login-card {
  width: 420px;
  padding: 40px;
  border-radius: 24px;
  background: rgba(255, 255, 255, 0.04);
  backdrop-filter: blur(20px) saturate(120%);
  -webkit-backdrop-filter: blur(20px) saturate(120%);
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: white;
  box-shadow: 0 15px 35px rgba(0, 0, 0, 0.4);
}

.login-title {
  font-size: 2rem;
  font-weight: 700;
  text-align: center;
  margin-bottom: 4px;
  letter-spacing: 1px;
}

.login-subtitle {
  text-align: center;
  color: rgba(255, 255, 255, 0.7);
  font-size: 0.9rem;
  margin-bottom: 28px;
}

.login-btn {
  background: linear-gradient(135deg, #00e5ff 0%, #7c4dff 100%) !important;
  color: white !important;
  font-weight: bold !important;
  letter-spacing: 0.5px;
  height: 44px;
  box-shadow: 0px 4px 15px rgba(0, 229, 255, 0.3);
}

.error-message {
  color: #ff5252;
  text-align: center;
  margin-top: 14px;
  font-size: 0.9rem;
}

.login-footer-text {
  color: rgba(255, 255, 255, 0.8);
  font-size: 0.9rem;
}

.signup-link {
  color: #00e5ff;
  text-decoration: none;
  font-weight: 600;
  margin-left: 4px;
}

.signup-link:hover {
  text-decoration: underline;
}
</style>