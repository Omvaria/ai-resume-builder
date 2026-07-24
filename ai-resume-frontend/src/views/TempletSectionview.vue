<template>
  <div class="template-page">
    <v-container class="py-10">
      <v-row justify="center">
        <v-col
        v-for="template in templates"
        :key="template.id"
        cols="12"
        sm="6"
        md="6"
        lg="3"
      >
          <v-card class="mx-auto rounded-xl elevation-8 overflow-hidden bg-white" max-width="360">
            <v-img
              :src="template.image"
              height="500"
              position="top"
              class="align-end text-white"
              gradient="to bottom, rgba(0,0,0,0) 50%, rgba(0,0,0,0.9) 100%"
            >
              <div class="px-4 pb-2">
                <v-card-title class="text-h6 font-weight-bold px-0">
                  {{ template.name }}
                </v-card-title>

                <v-card-subtitle class="text-white px-0 mb-3" style="opacity: 0.85; white-space: normal;">
                  {{ template.description }}
                </v-card-subtitle>

                <v-card-actions class="px-0 pb-3">
                  <v-btn color="white" variant="outlined" size="small" class="rounded-lg font-weight-bold" @click="previewTemplate(template)">
                    Preview
                  </v-btn>

                  <v-spacer />

                  <v-btn color="success" variant="flat" size="small" class="rounded-lg font-weight-bold px-4" @click="useTemplate(template)">
                    Use Template
                  </v-btn>
                </v-card-actions>
              </div>
            </v-img>
          </v-card>
        </v-col>
      </v-row>
    </v-container>

    <v-dialog v-model="previewDialog" fullscreen transition="dialog-bottom-transition">
      <v-card class="preview-dialog-bg">
        <v-toolbar color="transparent" elevation="0">
          <v-btn icon color="white" @click="previewDialog = false">
            <v-icon>mdi-arrow-left</v-icon>
          </v-btn>

          <v-toolbar-title class="text-white font-weight-bold">
            Preview: {{ activeTemplate?.name }}
          </v-toolbar-title>
        </v-toolbar>

        <v-container class="d-flex justify-center align-center fill-height">
          <img :src="activeTemplate?.image" class="enlarged-preview-img" alt="Enlarged Template" />
        </v-container>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { ref } from "vue"
import { useRouter } from "vue-router"
import { useTemplateStore } from "../stores/templateStore"
import atsImage from "../assets/Templets/ats-preview.png"
import executiveImage from "../assets/Templets/executive-preview.png"
import simpleImage from "../assets/Templets/classic-preview.png"
import europassImage from "../assets/Templets/Europass.png"

const router = useRouter()
const templateStore = useTemplateStore()

const templates = ref([
  {
    id: 1,
    key: "professional_ats",
    name: "Professional ATS",
    description: "Optimized for ATS systems and recruiter screening",
    image: atsImage
  },
  {
    id: 2,
    key: "executive_modern",
    name: "Executive Modern",
    description: "Perfect for managers and senior professionals",
    image: executiveImage
  },
  {
    id: 3,
    key: "simple_ats",
    name: "Simple ATS",
    description: "Clean traditional resume layout",
    image: simpleImage
  },
  {
    id: 4,
    key: "europass",
    name: "Europass",
    description: "European-style structured CV layout",
    image: europassImage
  }
])

const previewDialog = ref(false)
const activeTemplate = ref<any>(null)

const useTemplate = (template: any) => {
  templateStore.setTemplate(template.key)
  router.push(`/resume-builder/new?template=${template.key}`)
}

const previewTemplate = (template: any) => {
  activeTemplate.value = template
  previewDialog.value = true
}
</script>

<style scoped>
.template-page {
  min-height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  background-repeat: no-repeat;
}

.enlarged-preview-img {
  max-width: 90%;
  max-height: 85vh;
  object-fit: contain;
  box-shadow: 0 0 30px rgba(0, 0, 0, 0.8);
  border-radius: 12px;
}

.preview-dialog-bg {
  min-height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  background-repeat: no-repeat;
  border-radius: 0 !important;
}
</style>