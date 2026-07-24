<template>
  <div class="builder-page">
    <v-container fluid class="py-10 px-6">
      <div class="d-flex align-center mb-8">
        <h1 class="text-h4 font-weight-bold text-white tracking-wide">
          Resume Workspace
        </h1>

        <v-spacer />

        <v-btn
          color="cyan-accent-2"
          variant="flat"
          class="font-weight-bold rounded-lg mr-4 text-grey-darken-4"
          :loading="loading"
          :disabled="loading"
          @click="saveResume"
        >
          Save Resume
        </v-btn>

        <v-btn
          to="/dashboard"
          variant="outlined"
          color="cyan-accent-2"
          class="font-weight-bold rounded-lg"
        >
          Back to Dashboard
        </v-btn>
      </div>

      <v-row>
        <v-col cols="12" md="6">
          <v-card
            class="pa-6 glass-panel text-white rounded-xl"
            elevation="12"
          >
            <h2 class="text-h5 font-weight-bold mb-4 text-cyan-accent-2">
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
              @update:model-value="handleTemplateChange"
            />

            <v-text-field
            v-model="resume.title"
            label="Resume Title / Target Job Title"
            variant="outlined"
            theme="dark"
            color="cyan"
            class="mb-2 metadata-field"
            hint="Example: Full Stack Developer"
            persistent-hint
            clearable
          />

          <v-text-field
            v-model="resume.industry"
            label="Industry / Department"
            variant="outlined"
            theme="dark"
            color="cyan"
            class="mb-4 metadata-field"
            hint="Example: Software Development"
            persistent-hint
            clearable
          />

            <h2 class="text-h5 font-weight-bold mb-4 text-cyan-accent-2">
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
              type="email"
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
              <div class="d-flex align-center flex-wrap ga-3 mb-4">
                <div>
                  <h3 class="text-h6 font-weight-bold text-cyan-accent-2 mb-1">
                    AI Summary and Tailored Skills
                  </h3>

                  <p class="text-body-2 text-grey-lighten-1 mb-0">
                    Generate a professional summary and must-have skills
                    for your target job.
                  </p>
                </div>

                <v-spacer />

                <v-btn
                  color="cyan-accent-2"
                  variant="flat"
                  class="font-weight-bold rounded-lg text-grey-darken-4"
                  :loading="generatingSummarySkills"
                  :disabled="generatingSummarySkills"
                  @click="handleGenerateSummaryAndSkills"
                >
                  <v-icon start>
                    mdi-auto-fix
                  </v-icon>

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

              <v-select
                v-model="experienceLevel"
                :items="experienceLevelOptions"
                label="Experience Level"
                variant="outlined"
                theme="dark"
                color="cyan"
                class="mb-2"
              />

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
                <h4 class="text-subtitle-1 font-weight-bold mb-3">
                  Skills Included in Resume
                </h4>

                <div class="d-flex flex-wrap ga-2">
                  <v-chip
                    v-for="skill in confirmedSkills"
                    :key="`confirmed-${skill}`"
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
                  These are AI recommendations. Select only the skills
                  that you genuinely possess before adding them to your
                  resume.
                </v-alert>

                <div class="d-flex align-center flex-wrap ga-4 mb-5">
                  <div>
                    <p class="text-subtitle-2 font-weight-bold mb-1">
                      Suggested Skill Match
                    </p>

                    <p class="text-caption text-grey-lighten-1 mb-0">
                      {{ matchedSuggestedSkills.length }} matched out of
                      {{ allSuggestedSkills.length }} recommended skills
                    </p>
                  </div>

                  <v-spacer />

                  <div class="text-right">
                    <p class="text-h6 font-weight-bold text-cyan-accent-2 mb-1">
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
                  <h4 class="text-subtitle-1 font-weight-bold text-cyan-accent-2 mb-3">
                    Must-Have Technical Skills
                  </h4>

                  <div class="skill-suggestion-grid">
                    <v-card
                      v-for="skill in filteredTechnicalSkills"
                      :key="`technical-${skill}`"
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
                          :model-value="isSuggestedSkillSelected(skill)"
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
                  <h4 class="text-subtitle-1 font-weight-bold text-green-accent-2 mb-3">
                    Recommended Soft Skills
                  </h4>

                  <div class="skill-suggestion-grid">
                    <v-card
                      v-for="skill in filteredSoftSkills"
                      :key="`soft-${skill}`"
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
                          :model-value="isSuggestedSkillSelected(skill)"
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
                  <h4 class="text-subtitle-1 font-weight-bold mb-3">
                    Selected Skills
                  </h4>

                  <div class="d-flex flex-wrap ga-2">
                    <v-chip
                      v-for="skill in selectedSuggestedSkills"
                      :key="`selected-${skill}`"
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
                    :disabled="selectedSuggestedSkills.length === 0"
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
                  <h4 class="text-subtitle-1 font-weight-bold text-green-accent-2 mb-3">
                    Matched Skills
                  </h4>

                  <div class="d-flex flex-wrap ga-2">
                    <v-chip
                      v-for="skill in matchedSuggestedSkills"
                      :key="`matched-${skill}`"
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
                  <h4 class="text-subtitle-1 font-weight-bold text-amber-accent-2 mb-3">
                    Missing Recommended Skills
                  </h4>

                  <div class="d-flex flex-wrap ga-2">
                    <v-chip
                      v-for="skill in missingSuggestedSkills"
                      :key="`missing-${skill}`"
                      color="amber-accent-2"
                      variant="tonal"
                      class="cursor-pointer"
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
                  <h4 class="text-subtitle-1 font-weight-bold text-deep-purple-accent-1 mb-2">
                    Recommended ATS Keywords
                  </h4>

                  <p class="text-caption text-grey-lighten-1 mb-3">
                    Click a keyword to add it to your confirmed resume
                    skills.
                  </p>

                  <div class="d-flex flex-wrap ga-2">
                    <v-chip
                      v-for="keyword in suggestedKeywords"
                      :key="`keyword-${keyword}`"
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
              accept="image/jpeg,image/png,image/webp"
              variant="outlined"
              theme="dark"
              color="cyan"
              class="mt-4"
              @change="handleImageUpload"
            />

            <div
              v-if="isModernTemplate && resume.photo"
              class="d-flex align-center mb-4"
            >
              <v-avatar
                size="80"
                class="mr-3"
              >
                <v-img
                  :src="resume.photo"
                  alt="Profile photo preview"
                  cover
                />
              </v-avatar>

              <v-btn
                color="error"
                variant="text"
                @click="removePhoto"
              >
                Remove Photo
              </v-btn>
            </div>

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
              :key="`exp-${i}`"
              class="mb-4"
            >
              <v-card
                class="pa-4 glass-card-nested text-white rounded-lg"
                variant="outlined"
              >
                <div class="d-flex align-center mb-2">
                  <h4 class="text-subtitle-1 font-weight-bold text-cyan-accent-2">
                    Experience {{ i + 1 }}
                  </h4>

                  <v-spacer />

                  <v-btn
                    variant="text"
                    color="error"
                    size="small"
                    @click="removeExperience(i)"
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
                      type="text"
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
                  auto-grow
                />
              </v-card>
            </div>

            <div
              v-for="(edu, i) in resume.education"
              :key="`edu-${i}`"
              class="mb-4"
            >
              <v-card
                class="pa-4 glass-card-nested text-white rounded-lg"
                variant="outlined"
              >
                <div class="d-flex align-center mb-2">
                  <h4 class="text-subtitle-1 font-weight-bold text-green-accent-2">
                    Education {{ i + 1 }}
                  </h4>

                  <v-spacer />

                  <v-btn
                    variant="text"
                    color="error"
                    size="small"
                    @click="removeEducation(i)"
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
                      type="text"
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
              :key="`project-${i}`"
              class="mb-4"
            >
              <v-card
                class="pa-4 glass-card-nested text-white rounded-lg"
                variant="outlined"
              >
                <div class="d-flex align-center mb-2">
                  <h4 class="text-subtitle-1 font-weight-bold text-amber-accent-2">
                    Project {{ i + 1 }}
                  </h4>

                  <v-spacer />

                  <v-btn
                    variant="text"
                    color="error"
                    size="small"
                    @click="removeProject(i)"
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
                  auto-grow
                />
              </v-card>
            </div>

            <div
              v-for="(cert, i) in resume.certifications"
              :key="`cert-${i}`"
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
                    @click="removeCertification(i)"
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
                Template:
                {{ selectedTemplateTitle }}
              </v-chip>

              <v-spacer />

              <div class="text-right">
                <p class="text-subtitle-2 font-weight-bold mb-1 text-grey-darken-2">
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

<script setup lang="ts">
import {
  computed,
  onMounted,
  reactive,
  ref,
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


interface ResumeData {
  title: string
  industry: string
  name: string
  email: string
  phone: string
  linkedin: string
  summary: string
  skills: string
  photo: string
  experiences: ExperienceItem[]
  education: EducationItem[]
  projects: ProjectItem[]
  certifications: CertificationItem[]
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

const jobDescription = ref("")
const experienceLevel = ref("Entry Level")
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


const experienceLevelOptions = [
  "Student",
  "Entry Level",
  "Junior",
  "Mid Level",
  "Senior",
  "Lead",
  "Manager",
]


const resume = reactive<ResumeData>({
  title: "",
  industry: "",
  name: "",
  email: "",
  phone: "",
  linkedin: "",
  summary: "",
  skills: "",
  photo: "",
  experiences: [],
  education: [],
  projects: [],
  certifications: [],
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


const normalizeTemplateValue = (
  templateValue: unknown
): string => {
  const normalizedValue = String(
    templateValue || ""
  )
    .trim()
    .toLowerCase()
    .replace(/\s+/g, "_")
    .replace(/-/g, "_")

  switch (normalizedValue) {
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


const safeParseArray = <T>(
  value: unknown
): T[] => {
  if (Array.isArray(value)) {
    return value as T[]
  }

  if (
    value === null ||
    value === undefined ||
    value === ""
  ) {
    return []
  }

  if (typeof value === "string") {
    try {
      const parsedValue = JSON.parse(value)

      return Array.isArray(parsedValue)
        ? parsedValue as T[]
        : []
    } catch {
      return []
    }
  }

  return []
}


const normalizeSkill = (
  value: string
): string => {
  return String(
    value || ""
  )
    .trim()
    .toLowerCase()
}


const parseSkills = (
  value: unknown
): string[] => {
  if (Array.isArray(value)) {
    return value
      .map((skill) => String(skill || "").trim())
      .filter(Boolean)
  }

  const stringValue = String(
    value || ""
  ).trim()

  if (!stringValue) {
    return []
  }

  return stringValue
    .split(/[,;\n|•]+/)
    .map((skill) => skill.trim())
    .filter(Boolean)
}


const removeDuplicateSkills = (
  skills: string[]
): string[] => {
  const cleanedSkills: string[] = []
  const seenSkills = new Set<string>()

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

    if (seenSkills.has(normalizedSkill)) {
      continue
    }

    seenSkills.add(normalizedSkill)
    cleanedSkills.push(cleanedSkill)
  }

  return cleanedSkills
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
  currentSkills: string[],
  newSkills: string[]
): string[] => {
  return removeDuplicateSkills([
    ...currentSkills,
    ...newSkills,
  ])
}


const handleTemplateChange = (
  value: unknown
): void => {
  templateStore.setTemplate(
    normalizeTemplateValue(value)
  )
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


const selectedTemplateTitle = computed(() => {
  const selectedTemplate = normalizeTemplateValue(
    templateStore.selectedTemplate
  )

  const matchedTemplate = templateOptions.find(
    (template) =>
      template.value === selectedTemplate
  )

  return matchedTemplate?.title || "Simple ATS"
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
  const selectedFile = input.files?.[0]

  if (!selectedFile) {
    return
  }

  const allowedFileTypes = [
    "image/jpeg",
    "image/png",
    "image/webp",
  ]

  if (!allowedFileTypes.includes(selectedFile.type)) {
    alert(
      "Please upload a JPG, PNG or WebP image."
    )

    input.value = ""
    return
  }

  const maximumFileSize = 5 * 1024 * 1024

  if (selectedFile.size > maximumFileSize) {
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

  reader.readAsDataURL(
    selectedFile
  )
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

      const dateRange = [
        experience.startDate,
        experience.endDate,
      ]
        .filter(Boolean)
        .join(" to ")

      return [
        heading,
        dateRange,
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

      const dateRange = [
        educationItem.startDate,
        educationItem.endDate,
      ]
        .filter(Boolean)
        .join(" to ")

      return [
        heading,
        dateRange,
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

    const token = getAuthToken()

    if (!token) {
      router.push("/login")
      return
    }

    const targetJobTitle = resume.title.trim()
    const targetIndustry = resume.industry.trim()

    if (!targetJobTitle) {
      summarySkillsError.value =
        "Please enter a target job title before generating AI suggestions."

      return
    }

    generatingSummarySkills.value = true

    try {
      const response =
        await api.post<GenerateSummarySkillsResponse>(
          "/resumes/generate-summary-skills",
          {
            job_title: targetJobTitle,

            department:
              targetIndustry ||
              "General",

            industry:
              targetIndustry ||
              "General",

            experience_level:
              experienceLevel.value,

            job_description:
              jobDescription.value.trim(),

            current_skills:
              getConfirmedSkills(),

            education:
              buildEducationContext(),

            experience:
              buildExperienceContext(),
          },
          {
            headers: {
              Authorization: `Bearer ${token}`,
            },
          }
        )

      const result = response.data

      resume.summary = String(
        result.professional_summary || ""
      ).trim()

      suggestedTechnicalSkills.value =
        removeDuplicateSkills(
          Array.isArray(result.technical_skills)
            ? result.technical_skills
            : []
        )

      suggestedSoftSkills.value =
        removeDuplicateSkills(
          Array.isArray(result.soft_skills)
            ? result.soft_skills
            : []
        )

      suggestedKeywords.value =
        removeDuplicateSkills(
          Array.isArray(result.keywords)
            ? result.keywords
            : []
        )

      selectedSuggestedSkills.value = []

      summarySkillsSuccess.value =
        "The AI summary and tailored skill recommendations were generated successfully."
    } catch (error: any) {
      console.error(
        "AI summary and skills generation failed:",
        error?.response?.data || error
      )

      summarySkillsError.value =
        error?.response?.data?.detail ||
        error?.message ||
        "Unable to generate the professional summary and skill recommendations."
    } finally {
      generatingSummarySkills.value = false
    }
  }


const toggleSuggestedSkill = (
  skill: string
): void => {
  const cleanedSkill = String(
    skill || ""
  ).trim()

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

  resume.skills = skillsToString(
    addUniqueSkills(
      getConfirmedSkills(),
      selectedSuggestedSkills.value
    )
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

  resume.skills = skillsToString(
    addUniqueSkills(
      getConfirmedSkills(),
      allSuggestedSkills.value
    )
  )

  selectedSuggestedSkills.value = []
  summarySkillsError.value = ""

  summarySkillsSuccess.value =
    "All suggested skills were added to your resume."
}


const addSuggestedKeyword = (
  keyword: string
): void => {
  const cleanedKeyword = String(
    keyword || ""
  ).trim()

  if (!cleanedKeyword) {
    return
  }

  resume.skills = skillsToString(
    addUniqueSkills(
      getConfirmedSkills(),
      [cleanedKeyword]
    )
  )

  summarySkillsError.value = ""

  summarySkillsSuccess.value =
    `"${cleanedKeyword}" was added to your resume skills.`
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

    resume.experiences =
      safeParseArray<ExperienceItem>(
        data.experiences
      )

    resume.education =
      safeParseArray<EducationItem>(
        data.education
      )

    resume.projects =
      safeParseArray<ProjectItem>(
        data.projects
      )

    resume.certifications =
      safeParseArray<CertificationItem>(
        data.certifications
      )

    jobDescription.value = String(
      data.job_description || ""
    )

    experienceLevel.value = String(
      data.experience_level ||
      "Entry Level"
    )

    suggestedTechnicalSkills.value =
      removeDuplicateSkills(
        safeParseArray<string>(
          data.suggested_technical_skills
        )
      )

    suggestedSoftSkills.value =
      removeDuplicateSkills(
        safeParseArray<string>(
          data.suggested_soft_skills
        )
      )

    suggestedKeywords.value =
      removeDuplicateSkills(
        safeParseArray<string>(
          data.suggested_keywords
        )
      )

    const loadedTemplate =
      normalizeTemplateValue(
        data.template_type ||
        data.template_name ||
        route.query.template ||
        templateStore.selectedTemplate ||
        "simple_ats"
      )

    templateStore.setTemplate(
      loadedTemplate
    )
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


const configureNewResumeTemplate = (): void => {
  const queryTemplate = Array.isArray(
    route.query.template
  )
    ? route.query.template[0]
    : route.query.template

  if (queryTemplate) {
    templateStore.setTemplate(
      normalizeTemplateValue(
        queryTemplate
      )
    )

    return
  }

  const templateId = Number(
    route.query.templateId
  )

  switch (templateId) {
    case 1:
      templateStore.setTemplate(
        "professional_ats"
      )
      break

    case 2:
      templateStore.setTemplate(
        "executive_modern"
      )
      break

    case 3:
      templateStore.setTemplate(
        "simple_ats"
      )
      break

    case 4:
      templateStore.setTemplate(
        "europass"
      )
      break

    default:
      templateStore.setTemplate(
        normalizeTemplateValue(
          templateStore.selectedTemplate ||
          "simple_ats"
        )
      )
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

  if (!token) {
    router.push("/login")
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
      "BUILDER SAVE PAYLOAD:",
      payload
    )

    const routeResumeId =
      getRouteResumeId()

    let savedResumeId:
      number

    if (
      routeResumeId &&
      !Number.isNaN(routeResumeId)
    ) {
      await api.put(
        `/resumes/save/${routeResumeId}`,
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

      savedResumeId =
        routeResumeId
    } else {
      const createResponse =
        await api.post(
          "/resumes/create",
          {
            title:
              payload.title,

            industry:
              payload.industry,

            name:
              payload.name,

            email:
              payload.email,

            phone:
              payload.phone,

            linkedin:
              payload.linkedin,

            summary:
              payload.summary,

            skills:
              payload.skills,

            template_type:
              payload.template_type,
          },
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
        "CREATE RESPONSE:",
        createResponse.data
      )

      savedResumeId = Number(
        createResponse.data?.resume?.id ||
        createResponse.data?.resume_id ||
        createResponse.data?.id
      )

      if (
        !savedResumeId ||
        Number.isNaN(savedResumeId)
      ) {
        throw new Error(
          "Resume was created, but the backend did not return a valid resume ID."
        )
      }

      await api.put(
        `/resumes/save/${savedResumeId}`,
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
    }

    resume.linkedin =
      normalizedLinkedIn

    alert(
      "Resume saved successfully."
    )

    router.push(
      `/resume-editor/${savedResumeId}`
    )
  } catch (error: any) {
    console.error(
      "BUILDER SAVE ERROR:",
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


onMounted(async () => {
  const currentResumeId =
    getRouteResumeId()

  if (
    currentResumeId &&
    !Number.isNaN(currentResumeId)
  ) {
    await loadResume()
    return
  }

  configureNewResumeTemplate()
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