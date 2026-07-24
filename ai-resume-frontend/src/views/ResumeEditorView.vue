```vue
<template>
  <div class="builder-page">
    <v-container fluid class="py-10 px-6">
      <div class="d-flex align-center mb-8">
        <h1 class="text-h4 font-weight-bold text-white tracking-wide">
          Resume Editor
        </h1>

        <v-spacer />

        <v-btn
          color="cyan-accent-2"
          variant="flat"
          class="font-weight-bold rounded-lg mr-4 text-grey-darken-4"
          :loading="loading"
          @click="saveResume"
        >
          Save Resume
        </v-btn>

        <v-btn
          to="/my-resumes"
          variant="outlined"
          color="cyan-accent-2"
          class="font-weight-bold rounded-lg"
        >
          Back to My Resumes
        </v-btn>
      </div>

      <v-row>
        <v-col cols="12" md="6">
          <v-card
            class="pa-6 glass-panel text-white rounded-xl"
            elevation="12"
          >
            <h2
              class="text-h5 font-weight-bold mb-4 text-cyan-accent-2"
            >
              Resume Metadata
            </h2>

            <v-select
              v-model="templateStore.selectedTemplate"
              :items="templateOptions"
              item-title="title"
              item-value="value"
              label="Select Resume Style"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mb-4"
              @update:model-value="templateStore.setTemplate"
            />

            <v-text-field
              v-model="resume.title"
              label="Resume Title / Target Job Title"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mb-2"
            />

            <v-text-field
              v-model="resume.industry"
              label="Industry"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mb-4"
            />

            <h2
              class="text-h5 font-weight-bold mb-4 text-cyan-accent-2"
            >
              Personal Information
            </h2>

            <v-text-field
              v-model="resume.name"
              label="Full Name"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mb-2"
            />

            <v-text-field
              v-model="resume.email"
              label="Email"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mb-2"
            />

            <v-text-field
              v-model="resume.phone"
              label="Phone"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mb-2"
            />

            <v-text-field
              v-model="resume.linkedin"
              label="LinkedIn Profile URL"
              placeholder="https://www.linkedin.com/in/your-profile"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mb-2"
            />

            <!-- AI SUMMARY AND SKILLS SECTION -->
            <v-card
              class="pa-5 mt-4 mb-5 ai-skills-card text-white rounded-xl"
              variant="outlined"
            >
              <div
                class="d-flex align-center flex-wrap ga-3 mb-4"
              >
                <div>
                  <h3
                    class="text-h6 font-weight-bold text-cyan-accent-2 mb-1"
                  >
                    AI Summary and Tailored Skills
                  </h3>

                  <p
                    class="text-body-2 text-grey-lighten-1 mb-0"
                  >
                    Generate a professional summary and must-have
                    skills for your target job.
                  </p>
                </div>

                <v-spacer />

              <v-btn
                color="cyan-accent-2"
                variant="flat"
                :loading="generatingSummarySkills"
                :disabled="generatingSummarySkills"
                @click="handleGenerateSummaryAndSkills"
              >
                Generate AI Suggestions
              </v-btn>
              </div>

              <v-alert
                v-if="summarySkillsError"
                type="error"
                variant="tonal"
                class="mb-4"
                closable
                @click:close="summarySkillsError = ''"
              >
                {{ summarySkillsError }}
              </v-alert>

              <v-alert
                v-if="summarySkillsSuccess"
                type="success"
                variant="tonal"
                class="mb-4"
                closable
                @click:close="summarySkillsSuccess = ''"
              >
                {{ summarySkillsSuccess }}
              </v-alert>

              <v-textarea
                v-model="resume.summary"
                label="Professional Summary"
                variant="outlined"
                theme="dark"
                color="cyan"
                rows="4"
                auto-grow
                counter
                maxlength="1500"
                hint="The AI-generated summary remains fully editable."
                persistent-hint
                class="mb-4"
              />

              <v-textarea
                v-model="resume.skills"
                label="Confirmed Resume Skills"
                variant="outlined"
                theme="dark"
                color="cyan"
                rows="3"
                auto-grow
                hint="Only include skills that you genuinely possess."
                persistent-hint
                class="mb-4"
              />

              <div
                v-if="confirmedSkills.length"
                class="mb-5"
              >
                <h4
                  class="text-subtitle-1 font-weight-bold mb-3"
                >
                  Skills Included in Resume
                </h4>

                <div class="d-flex flex-wrap ga-2">
                  <v-chip
                    v-for="skill in confirmedSkills"
                    :key="'confirmed-' + skill"
                    color="cyan-accent-2"
                    variant="tonal"
                    closable
                    @click:close="removeConfirmedSkill(skill)"
                  >
                    <v-icon start size="small">
                      mdi-check-circle-outline
                    </v-icon>

                    {{ skill }}
                  </v-chip>
                </div>
              </div>

              <template
                v-if="
                  suggestedTechnicalSkills.length ||
                  suggestedSoftSkills.length ||
                  suggestedKeywords.length
                "
              >
                <v-divider class="my-5 border-opacity-25" />

                <v-alert
                  type="info"
                  variant="tonal"
                  class="mb-5"
                >
                  These are AI recommendations. Select only the
                  skills that you genuinely possess before adding
                  them to your resume.
                </v-alert>

                <div
                  class="d-flex align-center flex-wrap ga-4 mb-5"
                >
                  <div>
                    <p
                      class="text-subtitle-2 font-weight-bold mb-1"
                    >
                      Suggested Skill Match
                    </p>

                    <p
                      class="text-caption text-grey-lighten-1 mb-0"
                    >
                      {{ matchedSuggestedSkills.length }} matched
                      out of {{ allSuggestedSkills.length }}
                      recommended skills
                    </p>
                  </div>

                  <v-spacer />

                  <div class="text-right">
                    <p
                      class="text-h6 font-weight-bold text-cyan-accent-2 mb-1"
                    >
                      {{ skillMatchPercentage }}%
                    </p>

                    <v-progress-linear
                      :model-value="skillMatchPercentage"
                      color="cyan-accent-2"
                      height="8"
                      rounded
                      style="width: 180px"
                    />
                  </div>
                </div>

                <v-text-field
                  v-model="skillSearch"
                  label="Search Recommended Skills"
                  prepend-inner-icon="mdi-magnify"
                  variant="outlined"
                  theme="dark"
                  color="cyan"
                  clearable
                  class="mb-5"
                />

                <div
                  v-if="filteredTechnicalSkills.length"
                  class="mb-5"
                >
                  <h4
                    class="text-subtitle-1 font-weight-bold text-cyan-accent-2 mb-3"
                  >
                    Must-Have Technical Skills
                  </h4>

                  <div class="skill-suggestion-grid">
                    <v-card
                      v-for="skill in filteredTechnicalSkills"
                      :key="'technical-' + skill"
                      class="skill-option-card pa-3 rounded-lg"
                      :class="{
                        'skill-option-selected':
                          isSuggestedSkillSelected(skill),
                      }"
                      variant="outlined"
                      @click="toggleSuggestedSkill(skill)"
                    >
                      <div class="d-flex align-center">
                        <v-checkbox-btn
                          :model-value="
                            isSuggestedSkillSelected(skill)
                          "
                          color="cyan-accent-2"
                          @click.stop="toggleSuggestedSkill(skill)"
                        />

                        <span class="text-body-2 font-weight-medium">
                          {{ skill }}
                        </span>
                      </div>
                    </v-card>
                  </div>
                </div>

                <div
                  v-if="filteredSoftSkills.length"
                  class="mb-5"
                >
                  <h4
                    class="text-subtitle-1 font-weight-bold text-green-accent-2 mb-3"
                  >
                    Recommended Soft Skills
                  </h4>

                  <div class="skill-suggestion-grid">
                    <v-card
                      v-for="skill in filteredSoftSkills"
                      :key="'soft-' + skill"
                      class="skill-option-card pa-3 rounded-lg"
                      :class="{
                        'skill-option-selected':
                          isSuggestedSkillSelected(skill),
                      }"
                      variant="outlined"
                      @click="toggleSuggestedSkill(skill)"
                    >
                      <div class="d-flex align-center">
                        <v-checkbox-btn
                          :model-value="
                            isSuggestedSkillSelected(skill)
                          "
                          color="green-accent-2"
                          @click.stop="toggleSuggestedSkill(skill)"
                        />

                        <span class="text-body-2 font-weight-medium">
                          {{ skill }}
                        </span>
                      </div>
                    </v-card>
                  </div>
                </div>

                <div
                  v-if="selectedSuggestedSkills.length"
                  class="mb-5"
                >
                  <h4
                    class="text-subtitle-1 font-weight-bold mb-3"
                  >
                    Selected Skills
                  </h4>

                  <div class="d-flex flex-wrap ga-2">
                    <v-chip
                      v-for="skill in selectedSuggestedSkills"
                      :key="'selected-' + skill"
                      color="deep-purple-accent-2"
                      variant="flat"
                      closable
                      @click:close="toggleSuggestedSkill(skill)"
                    >
                      {{ skill }}
                    </v-chip>
                  </div>
                </div>

                <div class="d-flex flex-wrap ga-3 mb-5">
                  <v-btn
                    color="cyan-accent-2"
                    variant="flat"
                    class="font-weight-bold rounded-lg text-grey-darken-4"
                    :disabled="
                      selectedSuggestedSkills.length === 0
                    "
                    @click="confirmSelectedSkills"
                  >
                    <v-icon start>
                      mdi-check
                    </v-icon>

                    Add Selected Skills
                  </v-btn>

                  <v-btn
                    color="green-accent-2"
                    variant="outlined"
                    class="font-weight-bold rounded-lg"
                    :disabled="allSuggestedSkills.length === 0"
                    @click="addAllSuggestedSkills"
                  >
                    <v-icon start>
                      mdi-check-all
                    </v-icon>

                    Add All Skills
                  </v-btn>

                  <v-btn
                    color="error"
                    variant="text"
                    class="font-weight-bold rounded-lg"
                    @click="clearSuggestedSkills"
                  >
                    <v-icon start>
                      mdi-delete-outline
                    </v-icon>

                    Clear Suggestions
                  </v-btn>
                </div>

                <div
                  v-if="matchedSuggestedSkills.length"
                  class="mb-5"
                >
                  <h4
                    class="text-subtitle-1 font-weight-bold text-green-accent-2 mb-3"
                  >
                    Matched Skills
                  </h4>

                  <div class="d-flex flex-wrap ga-2">
                    <v-chip
                      v-for="skill in matchedSuggestedSkills"
                      :key="'matched-' + skill"
                      color="green-accent-2"
                      variant="tonal"
                    >
                      <v-icon start size="small">
                        mdi-check-circle
                      </v-icon>

                      {{ skill }}
                    </v-chip>
                  </div>
                </div>

                <div
                  v-if="missingSuggestedSkills.length"
                  class="mb-5"
                >
                  <h4
                    class="text-subtitle-1 font-weight-bold text-amber-accent-2 mb-3"
                  >
                    Missing Recommended Skills
                  </h4>

                  <div class="d-flex flex-wrap ga-2">
                    <v-chip
                      v-for="skill in missingSuggestedSkills"
                      :key="'missing-' + skill"
                      color="amber-accent-2"
                      variant="tonal"
                      @click="toggleSuggestedSkill(skill)"
                    >
                      <v-icon start size="small">
                        mdi-lightbulb-outline
                      </v-icon>

                      {{ skill }}
                    </v-chip>
                  </div>
                </div>

                <div
                  v-if="suggestedKeywords.length"
                  class="mb-2"
                >
                  <h4
                    class="text-subtitle-1 font-weight-bold text-deep-purple-accent-1 mb-2"
                  >
                    Recommended ATS Keywords
                  </h4>

                  <p
                    class="text-caption text-grey-lighten-1 mb-3"
                  >
                    Click a keyword to add it to your resume skills.
                  </p>

                  <div class="d-flex flex-wrap ga-2">
                    <v-chip
                      v-for="keyword in suggestedKeywords"
                      :key="'keyword-' + keyword"
                      color="deep-purple-accent-1"
                      variant="tonal"
                      class="cursor-pointer"
                      @click="addSuggestedKeyword(keyword)"
                    >
                      <v-icon start size="small">
                        mdi-tag-outline
                      </v-icon>

                      {{ keyword }}
                    </v-chip>
                  </div>
                </div>
              </template>
            </v-card>
            <!-- END AI SUMMARY AND SKILLS SECTION -->

            <v-file-input
              v-if="isModernTemplate"
              label="Upload Profile Photo"
              accept="image/*"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mt-4"
              @change="handleImageUpload"
            />

            <v-divider class="my-6 border-opacity-20" />

            <h3 class="text-subtitle-1 font-weight-bold mb-3">
              Add Custom Sections
            </h3>

            <div class="d-flex flex-wrap mb-4">
              <v-btn
                class="mr-2 mb-2 font-weight-bold rounded-lg"
                color="primary"
                @click="addExperience"
              >
                + Experience
              </v-btn>

              <v-btn
                class="mr-2 mb-2 font-weight-bold rounded-lg"
                color="success"
                @click="addEducation"
              >
                + Education
              </v-btn>

              <v-btn
                class="mr-2 mb-2 font-weight-bold rounded-lg"
                color="warning"
                @click="addProject"
              >
                + Project
              </v-btn>

              <v-btn
                class="mb-2 font-weight-bold rounded-lg"
                color="info"
                @click="addCertification"
              >
                + Certification
              </v-btn>
            </div>

            <div
              v-for="(exp, i) in resume.experiences"
              :key="'exp-' + i"
              class="mb-4"
            >
              <v-card
                class="pa-4 glass-card-nested text-white rounded-lg"
                variant="outlined"
              >
                <div class="d-flex align-center mb-2">
                  <h4
                    class="text-subtitle-1 font-weight-bold text-cyan-accent-2"
                  >
                    Experience {{ i + 1 }}
                  </h4>

                  <v-spacer />

                  <v-btn
                    variant="text"
                    color="error"
                    size="small"
                    @click="resume.experiences.splice(i, 1)"
                  >
                    <v-icon>
                      mdi-close
                    </v-icon>
                  </v-btn>
                </div>

                <v-text-field
                  v-model="exp.company"
                  label="Company"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  class="mb-2"
                />

                <v-text-field
                  v-model="exp.role"
                  label="Role"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  class="mb-2"
                />

                <v-text-field
                  v-model="exp.location"
                  label="Location"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  class="mb-2"
                />

                <v-row>
                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model="exp.startDate"
                      label="Start Date"
                      type="month"
                      variant="outlined"
                      theme="dark"
                      density="compact"
                    />
                  </v-col>

                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model="exp.endDate"
                      label="End Date / Present"
                      placeholder="Present"
                      variant="outlined"
                      theme="dark"
                      density="compact"
                    />
                  </v-col>
                </v-row>

                <v-textarea
                  v-model="exp.description"
                  label="Description"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  rows="2"
                />
              </v-card>
            </div>

            <div
              v-for="(edu, i) in resume.education"
              :key="'edu-' + i"
              class="mb-4"
            >
              <v-card
                class="pa-4 glass-card-nested text-white rounded-lg"
                variant="outlined"
              >
                <div class="d-flex align-center mb-2">
                  <h4
                    class="text-subtitle-1 font-weight-bold text-green-accent-2"
                  >
                    Education {{ i + 1 }}
                  </h4>

                  <v-spacer />

                  <v-btn
                    variant="text"
                    color="error"
                    size="small"
                    @click="resume.education.splice(i, 1)"
                  >
                    <v-icon>
                      mdi-close
                    </v-icon>
                  </v-btn>
                </div>

                <v-text-field
                  v-model="edu.university"
                  label="University"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  class="mb-2"
                />

                <v-text-field
                  v-model="edu.degree"
                  label="Degree"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  class="mb-2"
                />

                <v-text-field
                  v-model="edu.location"
                  label="Location"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  class="mb-2"
                />

                <v-row>
                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model="edu.startDate"
                      label="Start Date"
                      type="month"
                      variant="outlined"
                      theme="dark"
                      density="compact"
                    />
                  </v-col>

                  <v-col cols="12" md="6">
                    <v-text-field
                      v-model="edu.endDate"
                      label="End Date / Present"
                      placeholder="Present"
                      variant="outlined"
                      theme="dark"
                      density="compact"
                    />
                  </v-col>
                </v-row>
              </v-card>
            </div>

            <div
              v-for="(project, i) in resume.projects"
              :key="'project-' + i"
              class="mb-4"
            >
              <v-card
                class="pa-4 glass-card-nested text-white rounded-lg"
                variant="outlined"
              >
                <div class="d-flex align-center mb-2">
                  <h4
                    class="text-subtitle-1 font-weight-bold text-amber-accent-2"
                  >
                    Project {{ i + 1 }}
                  </h4>

                  <v-spacer />

                  <v-btn
                    variant="text"
                    color="error"
                    size="small"
                    @click="resume.projects.splice(i, 1)"
                  >
                    <v-icon>
                      mdi-close
                    </v-icon>
                  </v-btn>
                </div>

                <v-text-field
                  v-model="project.title"
                  label="Project Title"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  class="mb-2"
                />

                <v-textarea
                  v-model="project.description"
                  label="Project Description"
                  variant="outlined"
                  theme="dark"
                  density="compact"
                  rows="2"
                />
              </v-card>
            </div>

            <div
              v-for="(cert, i) in resume.certifications"
              :key="'cert-' + i"
              class="mb-4"
            >
              <v-card
                class="pa-4 glass-card-nested text-white rounded-lg"
                variant="outlined"
              >
                <div class="d-flex align-center">
                  <v-text-field
                    v-model="cert.name"
                    label="Certification Name"
                    variant="outlined"
                    theme="dark"
                    density="compact"
                    hide-details
                  />

                  <v-btn
                    variant="text"
                    color="error"
                    size="small"
                    class="ml-2"
                    @click="resume.certifications.splice(i, 1)"
                  >
                    <v-icon>
                      mdi-close
                    </v-icon>
                  </v-btn>
                </div>
              </v-card>
            </div>
          </v-card>
        </v-col>

        <v-col cols="12" md="6">
          <v-card
            class="pa-4 preview-shell rounded-xl"
            elevation="12"
          >
            <div class="d-flex align-center mb-4">
              <v-chip
                color="deep-purple-accent-3"
                variant="flat"
                class="font-weight-bold rounded-lg"
              >
                Template: {{ templateStore.selectedTemplate }}
              </v-chip>

              <v-spacer />

              <div class="text-right">
                <p
                  class="text-subtitle-2 font-weight-bold mb-1 text-grey-darken-2"
                >
                  Resume Score: {{ resumeScore }}%
                </p>

                <v-progress-linear
                  :model-value="resumeScore"
                  color="green"
                  height="8"
                  rounded
                  style="width: 160px"
                />
              </div>
            </div>

            <component
              :is="selectedTemplateComponent"
              :resume="resume"
            />
          </v-card>
        </v-col>
      </v-row>
    </v-container>
  </div>
</template>
```


<script setup lang="ts">
import {
  ref,
  computed,
  reactive,
  onMounted,
} from "vue"

import {
  useRoute,
  useRouter,
} from "vue-router"

import api from "../api/axios"
import { getResume } from "../services/resumeLoader"
import { useTemplateStore } from "../stores/templateStore"

import SimpleATSResume from "../components/resumeTemplates/SimpleATSResume.vue"
import ProfessionalATSResume from "../components/resumeTemplates/ProfessionalATSResume.vue"
import ModernResume from "../components/resumeTemplates/ModernResume.vue"
import EuropassResume from "../components/resumeTemplates/EuropassResume.vue"
const experienceLevel = ref("Entry Level")
const jobDescription = ref("")

interface ExperienceItem {
  company: string
  role: string
  location: string
  startDate: string
  endDate: string
  description: string
}


interface EducationItem {
  university: string
  degree: string
  location: string
  startDate: string
  endDate: string
}


interface ProjectItem {
  title: string
  description: string
}


interface CertificationItem {
  name: string
}


interface GenerateSummarySkillsResponse {
  professional_summary: string
  technical_skills: string[]
  soft_skills: string[]
  keywords: string[]
}


const route = useRoute()
const router = useRouter()
const templateStore = useTemplateStore()


const loading = ref(false)
const generatingSummarySkills = ref(false)

const summarySkillsError = ref("")
const summarySkillsSuccess = ref("")

const skillSearch = ref("")

const suggestedTechnicalSkills = ref<string[]>([])
const suggestedSoftSkills = ref<string[]>([])
const suggestedKeywords = ref<string[]>([])

const selectedSuggestedSkills = ref<string[]>([])


const templateOptions = [
  {
    title: "Simple ATS",
    value: "simple_ats",
  },
  {
    title: "Professional ATS",
    value: "professional_ats",
  },
  {
    title: "Executive Modern",
    value: "executive_modern",
  },
  {
    title: "Europass",
    value: "europass",
  },
]


const resume = reactive({
  title: "",
  industry: "",
  name: "",
  email: "",
  phone: "",
  linkedin: "",
  summary: "",
  skills: "",
  photo: "",

  experiences: [] as ExperienceItem[],
  education: [] as EducationItem[],
  projects: [] as ProjectItem[],
  certifications: [] as CertificationItem[],
})


const getAuthToken = (): string => {
  return (
    localStorage.getItem("authToken") ||
    localStorage.getItem("token") ||
    ""
  )
}


const getRouteResumeId = (): number => {
  const routeId = Array.isArray(route.params.id)
    ? route.params.id[0]
    : route.params.id

  return Number(routeId)
}


const normalizeLinkedInUrl = (
  value: string
): string => {
  const cleanedValue = String(
    value || ""
  ).trim()

  if (!cleanedValue) {
    return ""
  }

  if (
    cleanedValue.startsWith("http://") ||
    cleanedValue.startsWith("https://")
  ) {
    return cleanedValue
  }

  return `https://${cleanedValue}`
}


const safeParse = (
  value: unknown
): unknown => {
  try {
    if (typeof value !== "string") {
      return value
    }

    const cleanedValue = value.trim()

    if (!cleanedValue) {
      return []
    }

    return JSON.parse(cleanedValue)
  } catch {
    return value
  }
}


const normalizeTemplateValue = (
  templateValue: unknown
): string => {
  const value = String(
    templateValue || ""
  )
    .trim()
    .toLowerCase()
    .replace(/\s+/g, "_")
    .replace(/-/g, "_")

  switch (value) {
    case "professional_ats":
    case "professionalats":
      return "professional_ats"

    case "executive_modern":
    case "executivemodern":
    case "modern":
    case "modern_resume":
      return "executive_modern"

    case "europass":
    case "europass_resume":
      return "europass"

    case "simple_ats":
    case "simpleats":
    default:
      return "simple_ats"
  }
}


const normalizeSkill = (
  skill: string
): string => {
  return String(
    skill || ""
  )
    .trim()
    .toLowerCase()
}


const parseSkills = (
  skillsValue: unknown
): string[] => {
  if (Array.isArray(skillsValue)) {
    return skillsValue
      .map((skill) => String(skill || "").trim())
      .filter(Boolean)
  }

  const skillsString = String(
    skillsValue || ""
  ).trim()

  if (!skillsString) {
    return []
  }

  return skillsString
    .split(/[,;\n|•]+/)
    .map((skill) => skill.trim())
    .filter(Boolean)
}


const removeDuplicateSkills = (
  skills: string[]
): string[] => {
  const uniqueSkills: string[] = []
  const foundSkills = new Set<string>()

  for (const skill of skills) {
    const cleanedSkill = String(
      skill || ""
    ).trim()

    if (!cleanedSkill) {
      continue
    }

    const normalizedSkill = normalizeSkill(
      cleanedSkill
    )

    if (foundSkills.has(normalizedSkill)) {
      continue
    }

    foundSkills.add(normalizedSkill)
    uniqueSkills.push(cleanedSkill)
  }

  return uniqueSkills
}


const skillsToString = (
  skills: string[]
): string => {
  return removeDuplicateSkills(
    skills
  ).join(", ")
}


const getConfirmedSkills = (): string[] => {
  return removeDuplicateSkills(
    parseSkills(resume.skills)
  )
}


const addUniqueSkills = (
  existingSkills: string[],
  newSkills: string[]
): string[] => {
  return removeDuplicateSkills([
    ...existingSkills,
    ...newSkills,
  ])
}


const selectedTemplateComponent = computed(() => {
  const selectedTemplate = normalizeTemplateValue(
    templateStore.selectedTemplate
  )

  switch (selectedTemplate) {
    case "professional_ats":
      return ProfessionalATSResume

    case "executive_modern":
      return ModernResume

    case "europass":
      return EuropassResume

    case "simple_ats":
    default:
      return SimpleATSResume
  }
})


const isModernTemplate = computed(() => {
  const selectedTemplate = normalizeTemplateValue(
    templateStore.selectedTemplate
  )

  return (
    selectedTemplate === "executive_modern" ||
    selectedTemplate === "europass"
  )
})


const confirmedSkills = computed(() => {
  return getConfirmedSkills()
})


const filteredTechnicalSkills = computed(() => {
  const searchValue = skillSearch.value
    .trim()
    .toLowerCase()

  if (!searchValue) {
    return suggestedTechnicalSkills.value
  }

  return suggestedTechnicalSkills.value.filter(
    (skill) =>
      skill.toLowerCase().includes(searchValue)
  )
})


const filteredSoftSkills = computed(() => {
  const searchValue = skillSearch.value
    .trim()
    .toLowerCase()

  if (!searchValue) {
    return suggestedSoftSkills.value
  }

  return suggestedSoftSkills.value.filter(
    (skill) =>
      skill.toLowerCase().includes(searchValue)
  )
})


const allSuggestedSkills = computed(() => {
  return removeDuplicateSkills([
    ...suggestedTechnicalSkills.value,
    ...suggestedSoftSkills.value,
  ])
})


const missingSuggestedSkills = computed(() => {
  const confirmedSkillSet = new Set(
    confirmedSkills.value.map(
      normalizeSkill
    )
  )

  return allSuggestedSkills.value.filter(
    (skill) =>
      !confirmedSkillSet.has(
        normalizeSkill(skill)
      )
  )
})


const matchedSuggestedSkills = computed(() => {
  const confirmedSkillSet = new Set(
    confirmedSkills.value.map(
      normalizeSkill
    )
  )

  return allSuggestedSkills.value.filter(
    (skill) =>
      confirmedSkillSet.has(
        normalizeSkill(skill)
      )
  )
})


const skillMatchPercentage = computed(() => {
  if (!allSuggestedSkills.value.length) {
    return 0
  }

  return Math.round(
    (
      matchedSuggestedSkills.value.length /
      allSuggestedSkills.value.length
    ) * 100
  )
})


const resumeScore = computed(() => {
  let score = 20

  if (resume.title.trim()) {
    score += 8
  }

  if (resume.industry.trim()) {
    score += 8
  }

  if (resume.name.trim()) {
    score += 10
  }

  if (resume.email.trim()) {
    score += 8
  }

  if (resume.phone.trim()) {
    score += 8
  }

  if (resume.linkedin.trim()) {
    score += 4
  }

  if (resume.summary.trim()) {
    score += 12
  }

  if (resume.skills.trim()) {
    score += 10
  }

  if (resume.experiences.length) {
    score += 12
  }

  if (resume.education.length) {
    score += 8
  }

  if (resume.projects.length) {
    score += 4
  }

  if (resume.certifications.length) {
    score += 4
  }

  return Math.min(
    score,
    100
  )
})


const addExperience = (): void => {
  resume.experiences.push({
    company: "",
    role: "",
    location: "",
    startDate: "",
    endDate: "",
    description: "",
  })
}


const removeExperience = (
  index: number
): void => {
  if (
    index < 0 ||
    index >= resume.experiences.length
  ) {
    return
  }

  resume.experiences.splice(
    index,
    1
  )
}


const addEducation = (): void => {
  resume.education.push({
    university: "",
    degree: "",
    location: "",
    startDate: "",
    endDate: "",
  })
}


const removeEducation = (
  index: number
): void => {
  if (
    index < 0 ||
    index >= resume.education.length
  ) {
    return
  }

  resume.education.splice(
    index,
    1
  )
}


const addProject = (): void => {
  resume.projects.push({
    title: "",
    description: "",
  })
}


const removeProject = (
  index: number
): void => {
  if (
    index < 0 ||
    index >= resume.projects.length
  ) {
    return
  }

  resume.projects.splice(
    index,
    1
  )
}


const addCertification = (): void => {
  resume.certifications.push({
    name: "",
  })
}


const removeCertification = (
  index: number
): void => {
  if (
    index < 0 ||
    index >= resume.certifications.length
  ) {
    return
  }

  resume.certifications.splice(
    index,
    1
  )
}


const handleImageUpload = (
  event: Event
): void => {
  const input = event.target as HTMLInputElement
  const file = input.files?.[0]

  if (!file) {
    return
  }

  const allowedFileTypes = [
    "image/jpeg",
    "image/png",
    "image/webp",
  ]

  if (!allowedFileTypes.includes(file.type)) {
    alert(
      "Please select a JPG, PNG or WebP image."
    )

    input.value = ""
    return
  }

  const maximumFileSize = 5 * 1024 * 1024

  if (file.size > maximumFileSize) {
    alert(
      "The selected image must be smaller than 5 MB."
    )

    input.value = ""
    return
  }

  const reader = new FileReader()

  reader.onload = () => {
    resume.photo = String(
      reader.result || ""
    )
  }

  reader.onerror = () => {
    alert(
      "Unable to read the selected image."
    )
  }

  reader.readAsDataURL(file)
}


const removePhoto = (): void => {
  resume.photo = ""
}


const buildExperienceContext = (): string => {
  return resume.experiences
    .map((experience) => {
      const heading = [
        experience.role,
        experience.company,
        experience.location,
      ]
        .filter(Boolean)
        .join(", ")

      const dates = [
        experience.startDate,
        experience.endDate,
      ]
        .filter(Boolean)
        .join(" to ")

      return [
        heading,
        dates,
        experience.description,
      ]
        .filter(Boolean)
        .join(" - ")
    })
    .filter(Boolean)
    .join("\n")
}


const buildEducationContext = (): string => {
  return resume.education
    .map((educationItem) => {
      const heading = [
        educationItem.degree,
        educationItem.university,
        educationItem.location,
      ]
        .filter(Boolean)
        .join(", ")

      const dates = [
        educationItem.startDate,
        educationItem.endDate,
      ]
        .filter(Boolean)
        .join(" to ")

      return [
        heading,
        dates,
      ]
        .filter(Boolean)
        .join(" - ")
    })
    .filter(Boolean)
    .join("\n")
}


const buildProjectContext = (): string => {
  return resume.projects
    .map((project) => {
      return [
        project.title,
        project.description,
      ]
        .filter(Boolean)
        .join(" - ")
    })
    .filter(Boolean)
    .join("\n")
}

const handleGenerateSummaryAndSkills =
  async (): Promise<void> => {
    summarySkillsError.value = ""
    summarySkillsSuccess.value = ""

    suggestedTechnicalSkills.value = []
    suggestedSoftSkills.value = []
    suggestedKeywords.value = []
    selectedSuggestedSkills.value = []

    const token = getAuthToken()

    if (!token) {
      router.push("/login")
      return
    }

    const targetJobTitle = resume.title.trim()
    const targetIndustry = resume.industry.trim()
    const experienceLevel = ref("Entry Level")
    const jobDescription = ref("")
    if (!targetJobTitle) {
      summarySkillsError.value =
        "Please enter the target job title."

      return
    }

    if (!targetIndustry) {
      summarySkillsError.value =
        "Please enter the industry or department."

      return
    }

    generatingSummarySkills.value = true

    try {
      const response = await api.post(
        "/resumes/generate-summary-skills",
        {
          job_title: targetJobTitle,
          department: targetIndustry,
          industry: targetIndustry,
          experience_level: experienceLevel.value,
          job_description: jobDescription.value.trim(),
          current_skills: getConfirmedSkills(),
          education: buildEducationContext(),
          experience: buildExperienceContext(),
        },
        {
          headers: {
            Authorization: `Bearer ${token}`,
          },
        }
      )

      console.log(
        "FULL AI RESPONSE:",
        response
      )

      console.log(
        "AI RESPONSE DATA:",
        response.data
      )

      const result = response.data || {}

      resume.summary = String(
        result.professional_summary ||
        result.summary ||
        result.data?.professional_summary ||
        result.data?.summary ||
        ""
      ).trim()

      const technicalSkills =
        result.technical_skills ||
        result.must_have_skills ||
        result.skills ||
        result.data?.technical_skills ||
        result.data?.must_have_skills ||
        result.data?.skills ||
        []

      const softSkills =
        result.soft_skills ||
        result.interpersonal_skills ||
        result.data?.soft_skills ||
        result.data?.interpersonal_skills ||
        []

      const keywords =
        result.keywords ||
        result.ats_keywords ||
        result.data?.keywords ||
        result.data?.ats_keywords ||
        []

      suggestedTechnicalSkills.value =
        removeDuplicateSkills(
          Array.isArray(technicalSkills)
            ? technicalSkills.map(
                (skill: unknown) =>
                  String(skill || "").trim()
              )
            : parseSkills(technicalSkills)
        )

      suggestedSoftSkills.value =
        removeDuplicateSkills(
          Array.isArray(softSkills)
            ? softSkills.map(
                (skill: unknown) =>
                  String(skill || "").trim()
              )
            : parseSkills(softSkills)
        )

      suggestedKeywords.value =
        removeDuplicateSkills(
          Array.isArray(keywords)
            ? keywords.map(
                (keyword: unknown) =>
                  String(keyword || "").trim()
              )
            : parseSkills(keywords)
        )

      console.log(
        "TECHNICAL SKILLS:",
        suggestedTechnicalSkills.value
      )

      console.log(
        "SOFT SKILLS:",
        suggestedSoftSkills.value
      )

      console.log(
        "KEYWORDS:",
        suggestedKeywords.value
      )

      if (!resume.summary) {
        summarySkillsError.value =
          "The backend returned no professional summary."

        return
      }

      if (
        suggestedTechnicalSkills.value.length === 0 &&
        suggestedSoftSkills.value.length === 0 &&
        suggestedKeywords.value.length === 0
      ) {
        summarySkillsError.value =
          "The summary was generated, but no skill suggestions were found in the frontend response."

        return
      }

      summarySkillsSuccess.value =
        `Generated ${suggestedTechnicalSkills.value.length} technical skills, ` +
        `${suggestedSoftSkills.value.length} soft skills and ` +
        `${suggestedKeywords.value.length} ATS keywords.`
    } catch (error: any) {
      console.error(
        "AI generation failed:",
        error?.response?.data || error
      )

      summarySkillsError.value =
        error?.response?.data?.detail ||
        error?.message ||
        "Failed to generate AI suggestions."
    } finally {
      generatingSummarySkills.value = false
    }
  }

const toggleSuggestedSkill = (
  skill: string
): void => {
  const cleanedSkill = skill.trim()

  if (!cleanedSkill) {
    return
  }

  const existingIndex =
    selectedSuggestedSkills.value.findIndex(
      (selectedSkill) =>
        normalizeSkill(selectedSkill) ===
        normalizeSkill(cleanedSkill)
    )

  if (existingIndex >= 0) {
    selectedSuggestedSkills.value.splice(
      existingIndex,
      1
    )

    return
  }

  selectedSuggestedSkills.value.push(
    cleanedSkill
  )
}


const isSuggestedSkillSelected = (
  skill: string
): boolean => {
  return selectedSuggestedSkills.value.some(
    (selectedSkill) =>
      normalizeSkill(selectedSkill) ===
      normalizeSkill(skill)
  )
}


const confirmSelectedSkills = (): void => {
  if (!selectedSuggestedSkills.value.length) {
    summarySkillsError.value =
      "Please select at least one recommended skill."

    return
  }

  const updatedSkills = addUniqueSkills(
    getConfirmedSkills(),
    selectedSuggestedSkills.value
  )

  resume.skills = skillsToString(
    updatedSkills
  )

  selectedSuggestedSkills.value = []

  summarySkillsError.value = ""
  summarySkillsSuccess.value =
    "The selected skills were added to your resume."
}


const addAllSuggestedSkills = (): void => {
  if (!allSuggestedSkills.value.length) {
    summarySkillsError.value =
      "There are no suggested skills to add."

    return
  }

  const updatedSkills = addUniqueSkills(
    getConfirmedSkills(),
    allSuggestedSkills.value
  )

  resume.skills = skillsToString(
    updatedSkills
  )

  selectedSuggestedSkills.value = []

  summarySkillsError.value = ""
  summarySkillsSuccess.value =
    "All suggested skills were added to your resume."
}


const addSuggestedKeyword = (
  keyword: string
): void => {
  const cleanedKeyword = keyword.trim()

  if (!cleanedKeyword) {
    return
  }

  const updatedSkills = addUniqueSkills(
    getConfirmedSkills(),
    [cleanedKeyword]
  )

  resume.skills = skillsToString(
    updatedSkills
  )

  summarySkillsSuccess.value =
    `"${cleanedKeyword}" was added to your skills.`
}


const removeConfirmedSkill = (
  skillToRemove: string
): void => {
  const updatedSkills = getConfirmedSkills().filter(
    (skill) =>
      normalizeSkill(skill) !==
      normalizeSkill(skillToRemove)
  )

  resume.skills = skillsToString(
    updatedSkills
  )
}


const clearSuggestedSkills = (): void => {
  suggestedTechnicalSkills.value = []
  suggestedSoftSkills.value = []
  suggestedKeywords.value = []
  selectedSuggestedSkills.value = []
  skillSearch.value = ""
  summarySkillsError.value = ""
  summarySkillsSuccess.value = ""
}


const loadResume = async (): Promise<void> => {
  const resumeId = getRouteResumeId()

  if (
    !resumeId ||
    Number.isNaN(resumeId)
  ) {
    alert(
      "Invalid resume ID. Please open the resume from My Resumes."
    )

    router.push("/my-resumes")
    return
  }

  try {
    loading.value = true

    const data = await getResume(
      resumeId
    )

    resume.title = String(
      data.title || ""
    )

    resume.industry = String(
      data.industry || ""
    )

    resume.name = String(
      data.name || ""
    )

    resume.email = String(
      data.email || ""
    )

    resume.phone = String(
      data.phone || ""
    )

    resume.linkedin = String(
      data.linkedin || ""
    )

    resume.summary = String(
      data.summary || ""
    )

    resume.skills = skillsToString(
      parseSkills(data.skills)
    )

    resume.photo = String(
      data.photo || ""
    )

    const loadedTemplate =
      normalizeTemplateValue(
        data.template_type ||
        data.template_name ||
        templateStore.selectedTemplate ||
        "simple_ats"
      )

    templateStore.setTemplate(
      loadedTemplate
    )

    const parsedExperiences =
      safeParse(
        data.experiences || []
      )

    const parsedEducation =
      safeParse(
        data.education || []
      )

    const parsedProjects =
      safeParse(
        data.projects || []
      )

    const parsedCertifications =
      safeParse(
        data.certifications || []
      )

    resume.experiences =
      Array.isArray(parsedExperiences)
        ? parsedExperiences
        : []

    resume.education =
      Array.isArray(parsedEducation)
        ? parsedEducation
        : []

    resume.projects =
      Array.isArray(parsedProjects)
        ? parsedProjects
        : []

    resume.certifications =
      Array.isArray(parsedCertifications)
        ? parsedCertifications
        : []

    const loadedTechnicalSkills =
      safeParse(
        data.suggested_technical_skills || []
      )

    const loadedSoftSkills =
      safeParse(
        data.suggested_soft_skills || []
      )

    const loadedKeywords =
      safeParse(
        data.suggested_keywords || []
      )

    suggestedTechnicalSkills.value =
      Array.isArray(loadedTechnicalSkills)
        ? removeDuplicateSkills(
            loadedTechnicalSkills.map(
              (skill) => String(skill || "")
            )
          )
        : []

    suggestedSoftSkills.value =
      Array.isArray(loadedSoftSkills)
        ? removeDuplicateSkills(
            loadedSoftSkills.map(
              (skill) => String(skill || "")
            )
          )
        : []

    suggestedKeywords.value =
      Array.isArray(loadedKeywords)
        ? removeDuplicateSkills(
            loadedKeywords.map(
              (keyword) => String(keyword || "")
            )
          )
        : []
  } catch (error: any) {
    console.error(
      "Failed to load resume:",
      error?.response?.data || error
    )

    alert(
      error?.response?.data?.detail ||
      "Failed to load resume."
    )
  } finally {
    loading.value = false
  }
}
const getApiErrorMessage = (
  error: any,
  fallbackMessage = "Something went wrong."
): string => {
  const detail = error?.response?.data?.detail

  if (typeof detail === "string") {
    return detail
  }

  if (Array.isArray(detail)) {
    return detail
      .map((item: any) => {
        const location = Array.isArray(item?.loc)
          ? item.loc
              .filter((part: unknown) => part !== "body")
              .join(".")
          : ""

        const message =
          item?.msg ||
          item?.message ||
          "Invalid value"

        return location
          ? `${location}: ${message}`
          : message
      })
      .join("\n")
  }

  if (
    detail &&
    typeof detail === "object"
  ) {
    return (
      detail.message ||
      detail.error ||
      detail.detail ||
      JSON.stringify(detail, null, 2)
    )
  }

  const responseData =
    error?.response?.data

  if (typeof responseData === "string") {
    return responseData
  }

  if (
    responseData &&
    typeof responseData === "object"
  ) {
    return (
      responseData.message ||
      responseData.error ||
      JSON.stringify(responseData, null, 2)
    )
  }

  return (
    error?.message ||
    fallbackMessage
  )
}

const saveResume = async (): Promise<void> => {
  const token =
    localStorage.getItem("authToken") ||
    localStorage.getItem("token")

  const resumeId =
    getRouteResumeId()

  if (!token) {
    router.push("/login")
    return
  }

  if (
    !resumeId ||
    Number.isNaN(resumeId)
  ) {
    alert(
      "Invalid resume ID. Please open the resume from My Resumes."
    )

    return
  }

  loading.value = true

  try {
    const normalizedLinkedIn =
      normalizeLinkedInUrl(
        resume.linkedin
      )

    const payload = {
      title:
        resume.title.trim() ||
        "Untitled",

      industry:
        resume.industry.trim() ||
        "General",

      name:
        resume.name.trim(),

      email:
        resume.email.trim(),

      phone:
        resume.phone.trim(),

      linkedin:
        normalizedLinkedIn,

      summary:
        resume.summary.trim(),

      skills:
        resume.skills.trim(),

      photo:
        resume.photo || "",

      template_type:
        String(
          templateStore.selectedTemplate ||
          "simple_ats"
        ),

      experiences:
        resume.experiences,

      education:
        resume.education,

      projects:
        resume.projects,

      certifications:
        resume.certifications,

      experience_level:
        experienceLevel.value,

      job_description:
        jobDescription.value.trim(),

      suggested_technical_skills:
        suggestedTechnicalSkills.value,

      suggested_soft_skills:
        suggestedSoftSkills.value,

      suggested_keywords:
        suggestedKeywords.value,
    }

    console.log(
      "EDITOR SAVE PAYLOAD:",
      payload
    )

    const response = await api.put(
      `/resumes/save/${resumeId}`,
      payload,
      {
        headers: {
          Authorization:
            `Bearer ${token}`,
          "Content-Type":
            "application/json",
        },
      }
    )

    console.log(
      "EDITOR SAVE RESPONSE:",
      response.data
    )

    resume.linkedin =
      normalizedLinkedIn

    alert(
      "Resume saved successfully."
    )

    router.push(
      "/my-resumes"
    )
  } catch (error: any) {
    console.error(
      "EDITOR SAVE ERROR:",
      error?.response?.status,
      error?.response?.data,
      error
    )

    alert(
      getApiErrorMessage(
        error,
        "Failed to save resume."
      )
    )
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  loadResume()
})
</script>
<style scoped>
.builder-page {
  min-height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-attachment: fixed;
}

.glass-panel {
  background: rgba(255, 255, 255, 0.04) !important;
  backdrop-filter: blur(20px);
  -webkit-backdrop-filter: blur(20px);
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
}

.glass-card-nested {
  background: rgba(255, 255, 255, 0.03) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.preview-shell {
  background: rgba(255, 255, 255, 0.96) !important;
  color: #222;
}

.ai-skills-card {
  border-color: rgba(0, 229, 255, 0.3) !important;
  background: rgba(10, 25, 35, 0.6) !important;
}

.skill-suggestion-grid {
  display: grid;
  grid-template-columns: repeat(
    auto-fit,
    minmax(210px, 1fr)
  );
  gap: 12px;
}

.skill-option-card {
  cursor: pointer;
  border-color: rgba(255, 255, 255, 0.16) !important;
  background: rgba(255, 255, 255, 0.035) !important;
  transition:
    transform 0.2s ease,
    border-color 0.2s ease,
    background 0.2s ease;
}

.skill-option-card:hover {
  transform: translateY(-2px);
  border-color: rgba(0, 229, 255, 0.55) !important;
  background: rgba(0, 229, 255, 0.08) !important;
}

.skill-option-selected {
  border-color: rgb(0, 229, 255) !important;
  background: rgba(0, 229, 255, 0.14) !important;
}

.cursor-pointer {
  cursor: pointer;
}

.summary-box {
  width: 100%;
}

:deep(.v-field__input),
:deep(.v-label) {
  color: white !important;
}

:deep(.v-field__input::placeholder) {
  color: rgba(255, 255, 255, 0.55) !important;
  opacity: 1;
}

:deep(.v-messages__message) {
  color: rgba(255, 255, 255, 0.72) !important;
}

@media (max-width: 960px) {
  .builder-page :deep(.v-container) {
    padding-left: 16px !important;
    padding-right: 16px !important;
  }

  .skill-suggestion-grid {
    grid-template-columns: 1fr;
  }
}
</style>