<template>
  <div class="login-page">
    <div class="overlay">
      <div class="login-card">
        <div class="login-header text-center mb-8">
          <h1 class="text-h2 font-weight-bold text-white mb-2">Build your resume with AI assistance</h1>
        </div>
        <h1 class="login-title">Login</h1>

        <!-- Input Fields -->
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

        <!-- Login Button -->
        <v-btn
          block
          class="login-btn"
          @click="handleLogin"
          :loading="loading"
          :disabled="loading"
        >
          Login
        </v-btn>

        <!-- Error Message Display -->
        <div v-if="errorMessage" class="error-msg">
          {{ errorMessage }}
        </div>

        <div class="mt-4 text-center">
          <a
            href="#"
            class="signup-link"
            @click.prevent="goToSignup"
          >
            Create Account
          </a>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue"
import axios from "axios"
import { useRouter } from "vue-router"

const email = ref("")
const password = ref("")
const loading = ref(false)
const errorMessage = ref("")
const router = useRouter()

const handleLogin = async () => {
  errorMessage.value = "";
  loading.value = true;

  try {
    const response = await axios.post("http://127.0.0.1:8000/auth/login", {
      email: email.value,
      password: password.value
    });

    // Check if the backend returned the expected access_token
    if (response.data && response.data.access_token) {
      // Standardizing to one single key to match your router guard
      localStorage.setItem("authToken", response.data.access_token);
      router.push("/start-resume");
    } else {
      throw new Error("Token missing in response");
    }
  } catch (err: any) {
    console.error("Login error details:", err.response?.data || err.message);
    errorMessage.value = "Login failed. Please check your credentials.";
  } finally {
    loading.value = false;
  }
};

const goToSignup = () => {
  router.push("/signup")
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
  margin-bottom: 28px;
  letter-spacing: 1px;
}

.login-btn {
  background: linear-gradient(135deg, #00e5ff 0%, #7c4dff 100%) !important;
  color: white !important;
  font-weight: bold !important;
  letter-spacing: 0.5px;
  height: 44px;
  box-shadow: 0px 4px 15px rgba(0, 229, 255, 0.3);
}

.error-msg {
  color: #ff5252;
  text-align: center;
  margin-top: 15px;
  font-size: 0.9rem;
}

.signup-link {
  color: #00e5ff;
  text-decoration: none;
  font-weight: 600;
}

.signup-link:hover {
  text-decoration: underline;
}
</style>