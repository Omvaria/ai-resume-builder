<template>
  <div class="page-background d-flex align-center justify-center">
    <v-container class="py-10 text-center">
      <h1 class="text-h3 font-weight-bold text-white mb-6">
        {{ template.name || "Template Preview" }}
      </h1>

      <v-card
        class="mx-auto elevation-12 rounded-xl overflow-hidden mb-8"
        max-width="800"
      >
        <v-img
          :src="template.image"
          width="100%"
          class="bg-grey-lighten-4"
        />
      </v-card>

      <div class="d-flex justify-center mt-6" style="gap: 20px;">
        <v-btn
          color="white"
          variant="outlined"
          size="x-large"
          class="rounded-lg font-weight-bold"
          @click="goBack"
        >
          Back
        </v-btn>

        <v-btn
          color="success"
          size="x-large"
          class="rounded-lg font-weight-bold"
          @click="useTemplate"
        >
          Use Template
        </v-btn>
      </div>
    </v-container>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue"
import { useRouter } from "vue-router"
import { useTemplateStore } from "../stores/templateStore"
import atsImage from "../assets/Templets/ats-preview.png"
import executiveImage from "../assets/Templets/executive-preview.png"
import simpleImage from "../assets/Templets/classic-preview.png"
import europassImage from "../assets/Templets/Europass.png"

const router = useRouter()
const templateStore = useTemplateStore()

const template = ref<any>({})

const templates = [
  {
    id: 1,
    key: "professional_ats",
    name: "Professional ATS",
    description: "Optimized for ATS systems and recruiter screening",
    image: atsImage,
  },
  {
    id: 2,
    key: "executive_modern",
    name: "Executive Modern",
    description: "Perfect for managers and senior professionals",
    image: executiveImage,
  },
  {
    id: 3,
    key: "simple_ats",
    name: "Simple ATS",
    description: "Clean traditional resume layout",
    image: simpleImage,
  },
  {
    id: 4,
    key: "europass",
    name: "Europass",
    description: "European Union standard CV format",
    image: europassImage,
  },
]

onMounted(() => {
  const data = localStorage.getItem("previewTemplate")

  if (data) {
    const parsed = JSON.parse(data)

    const matchedTemplate = templates.find(
      (item) =>
        item.id === parsed.id ||
        item.key === parsed.key ||
        item.name === parsed.name
    )

    template.value = matchedTemplate || parsed
  }
})

const goBack = () => {
  router.back()
}

const useTemplate = () => {
  if (!template.value?.key) {
    alert("Template not selected.")
    return
  }

  templateStore.setTemplate(template.value.key)

  router.push(
    `/resume-builder/new?templateId=${template.value.id}&template=${template.value.key}`
  )
}
</script>

<style scoped>
.page-background {
  min-height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  background-repeat: no-repeat;
}
</style>