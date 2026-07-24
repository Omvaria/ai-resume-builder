<template>
  <div class="analysis-page">
    <v-app-bar class="nav-glass-bar" elevation="0">
      <v-app-bar-title class="text-white font-weight-bold">
       Skilled-gap resume building with AI
      </v-app-bar-title>

      <v-spacer />

      <v-btn to="/my-resumes" variant="text" class="text-white">
        My Resumes
      </v-btn>

      <v-btn to="/dashboard" variant="text" class="text-white">
        Dashboard
      </v-btn>
    </v-app-bar>

    <div class="overlay">
      <v-container class="analysis-container">
        <h1 class="page-title">Resume Analysis</h1>

        <v-card class="glass-card pa-8 mb-6" elevation="10">
          <h2 class="section-title">Resume Score</h2>

          <div class="score-wrapper">
            <div class="score-circle">
              {{ score }}
            </div>
          </div>

          <div class="button-row center-row mt-6">
            <v-btn class="action-btn" @click="downloadAnalysisReport">
              Download Analysis Report
            </v-btn>
          </div>
        </v-card>

        <v-card class="glass-card pa-8 mb-6" elevation="10">
          <h2 class="section-title">AI Improvement Suggestions</h2>

          <div v-if="loadingSuggestions" class="loader-wrapper">
            <v-progress-circular indeterminate color="cyan" size="40" />
          </div>

          <div v-else>
            <v-row class="mb-6">
              <v-col cols="12" md="6">
                <v-card class="stat-card" elevation="0">
                  <div class="stat-title">Word Count</div>
                  <div class="stat-value">
                    {{ suggestionData.word_count }}
                  </div>
                </v-card>
              </v-col>

              <v-col cols="12" md="6">
                <v-card class="stat-card" elevation="0">
                  <div class="stat-title">Character Count</div>
                  <div class="stat-value">
                    {{ suggestionData.character_count }}
                  </div>
                </v-card>
              </v-col>
            </v-row>

            <div class="recommendation-box">
              <div class="recommendation-title">
                AI Recommendation
              </div>

              <div class="recommendation-text">
                {{ suggestionData.recommendation }}
              </div>
            </div>
          </div>
        </v-card>

        <v-card class="glass-card pa-8 mb-6" elevation="10">
          <h2 class="section-title">Job Description</h2>

          <v-textarea
            v-model="jobDescription"
            label="Paste job description here"
            variant="outlined"
            color="cyan"
            theme="dark"
            rows="6"
          />

          <div class="button-row">
            <v-btn
              class="action-btn"
              :loading="loadingATS"
              :disabled="loadingATS"
              @click="calculateATS"
            >
              Calculate ATS Score
            </v-btn>

            <v-btn
              class="action-btn"
              :loading="loadingTailor"
              :disabled="loadingTailor"
              @click="tailorResumeContent"
            >
              Tailor Resume
            </v-btn>

            <v-btn
              class="action-btn"
              :loading="loadingGap"
              :disabled="loadingGap"
              @click="runGapAnalysis"
            >
              Gap Analysis
            </v-btn>
          </div>
        </v-card>

        <v-card class="glass-card pa-8 mb-6" elevation="10">
          <h2 class="section-title">ATS Score & Skill Gap Analysis</h2>

          <div class="analysis-grid">
            <div class="score-panel">
              <h3 class="sub-title">ATS Score</h3>

              <div class="score-wrapper">
                <div class="score-circle">
                  {{ Number.isFinite(atsScore) ? atsScore : 0 }}
                </div>
              </div>
            </div>

            <div class="gap-panel">
              <h3 class="sub-title">Matched Skills</h3>

              <div class="chip-area">
                <v-chip
                  v-if="!matchedSkills.length"
                  color="grey"
                  class="ma-1"
                >
                  No matched skills found
                </v-chip>

                <v-chip
                  v-for="skill in matchedSkills"
                  :key="skill"
                  color="success"
                  class="ma-1"
                >
                  {{ skill }}
                </v-chip>
              </div>

              <h3 class="sub-title mt-6">Missing Skills</h3>

              <div class="chip-area">
                <v-chip
                  v-if="!missingSkills.length"
                  color="grey"
                  class="ma-1"
                >
                  No missing skills found
                </v-chip>

                <v-chip
                  v-for="skill in missingSkills"
                  :key="skill"
                  color="error"
                  class="ma-1"
                >
                  {{ skill }}
                </v-chip>
              </div>
            </div>
          </div>

          <div class="recommendation-box mt-6">
            <div class="recommendation-title">
              Gap Recommendation
            </div>

            <div class="recommendation-text">
              {{ gapResult || "Paste a job description and click Gap Analysis to see recommendations." }}
            </div>
          </div>
        </v-card>

        <!-- Tailored Professional Summary -->
<v-card
  v-if="tailoredSummary"
  class="glass-card pa-8 mb-6"
  elevation="10"
>
  <h2 class="section-title">
    Tailored Professional Summary
  </h2>

  <div class="recommendation-box">
    <div class="recommendation-text">
      {{ tailoredSummary }}
    </div>
  </div>
</v-card>


<!-- Filled-Gap Resume Description -->
<v-card
  v-if="tailoredDescription"
  class="glass-card pa-8 mb-6"
  elevation="10"
>
  <div class="d-flex align-center justify-space-between mb-5">
    <h2 class="section-title mb-0">
      Filled-Gap Resume Description
    </h2>

    <v-btn
      color="cyan"
      prepend-icon="mdi-content-copy"
      variant="elevated"
      @click="copyDescription"
    >
      Copy Description
    </v-btn>
  </div>

  <div class="recommendation-box">
    <div class="recommendation-title">
      Job-Targeted Description
    </div>

    <div class="recommendation-text">
      {{ tailoredDescription }}
    </div>
  </div>
</v-card>


<!-- Demonstrated and Developing Skills -->
<v-card
  v-if="
    demonstratedSkills.length ||
    developingSkills.length
  "
  class="glass-card pa-8 mb-6"
  elevation="10"
>
  <h2 class="section-title">
    Tailored Skills
  </h2>

  <v-row>
    <v-col cols="12" md="6">
      <h3 class="sub-title">
        Demonstrated Skills
      </h3>

      <div class="chip-area">
        <v-chip
          v-if="!demonstratedSkills.length"
          color="grey"
          class="ma-1"
        >
          No demonstrated skills identified
        </v-chip>

        <v-chip
          v-for="skill in demonstratedSkills"
          :key="`demonstrated-${skill}`"
          color="success"
          class="ma-1"
        >
          {{ skill }}
        </v-chip>
      </div>
    </v-col>

    <v-col cols="12" md="6">
      <h3 class="sub-title">
        Skills Added as Development Areas
      </h3>

      <div class="chip-area">
        <v-chip
          v-if="!developingSkills.length"
          color="grey"
          class="ma-1"
        >
          No development skills identified
        </v-chip>

        <v-chip
          v-for="skill in developingSkills"
          :key="`developing-${skill}`"
          color="warning"
          class="ma-1"
        >
          {{ skill }}
        </v-chip>
      </div>
    </v-col>
  </v-row>
</v-card>


<!-- Complete Tailored Resume -->
<v-card
  v-if="tailoredResume"
  class="glass-card pa-8"
  elevation="10"
>
  <h2 class="section-title">
    Complete Tailored Resume
  </h2>

  <div class="recommendation-box">
    <div class="recommendation-title">
      Tailored Resume Output
    </div>

    <div class="suggestion-text tailored-output">
      {{ tailoredResume }}
    </div>
  </div>
</v-card>
      </v-container>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from "vue"
import { useRoute } from "vue-router"
import { getResumeSuggestions } from "../services/resumeSuggestionService"
import { getATSScore } from "../services/atsService"
import { tailorResumeApi } from "../services/tailorResumeService"
import { analyzeGap } from "../services/gapAnalysisService"
const tailoredDescription = ref("")
const tailoredSummary = ref("")
const demonstratedSkills = ref<string[]>([])
const developingSkills = ref<string[]>([])
const route = useRoute()
const score = ref<number>(85)
const atsScore = ref<number>(0)
const suggestions = ref("")
const resumeText = ref("")
const jobDescription = ref("")
const tailoredResume = ref("")
const gapResult = ref("")
const matchedSkills = ref<string[]>([])
const missingSkills = ref<string[]>([])
const loadingSuggestions = ref(false)
const loadingATS = ref(false)
const loadingTailor = ref(false)
const loadingGap = ref(false)
const suggestionData = ref({word_count: 0,character_count: 0,recommendation: "No recommendation available.",})
const commonWords = [
  "a",
  "an",
  "the",
  "and",
  "or",
  "but",
  "with",
  "to",
  "for",
  "of",
  "in",
  "on",
  "at",
  "by",
  "from",
  "is",
  "are",
  "was",
  "were",
  "be",
  "been",
  "being",
  "this",
  "that",
  "these",
  "those",
  "you",
  "your",
  "we",
  "our",
  "they",
  "their",
  "role",
  "job",
  "candidate",
  "company",
  "business",
]

const safeJsonParse = (value: any) => {
  if (typeof value !== "string") {
    return value
  }

  try {
    return JSON.parse(value)
  } catch {
    return value
  }
}

const copyDescription = async () => {
  try {
    await navigator.clipboard.writeText(
      tailoredDescription.value
    )

    alert("Resume description copied successfully!")
  } catch (error) {
    console.error(error)
    alert("Unable to copy the description.")
  }
}


const normaliseArray = (value: any): string[] => {
  if (!value) {
    return []
  }

  if (Array.isArray(value)) {
    return value
      .map((item) => String(item).trim())
      .filter((item) => item.length > 0)
  }

  if (typeof value === "string") {
    return value
      .split(/,|\n|-/)
      .map((item) => item.trim())
      .filter((item) => item.length > 0)
  }

  return []
}

const extractKeywords = (text: string): string[] => {
  return Array.from(
    new Set(
      text
        .toLowerCase()
        .replace(/[^a-zA-Z0-9+#. ]/g, " ")
        .split(/\s+/)
        .map((word) => word.trim())
        .filter((word) => word.length > 2)
        .filter((word) => !commonWords.includes(word))
    )
  ).slice(0, 30)
}
const runTailoring = async () => {
  if (!jobDescription.value.trim()) {
    alert("Please paste a job description.")
    return
  }

  if (!resumeText.value.trim()) {
    alert("Resume content is not available.")
    return
  }

  try {
    loadingTailor.value = true

    const data = await tailorResumeApi(
      resumeText.value,
      jobDescription.value
    )

    tailoredSummary.value =
      data.professional_summary || ""

    tailoredDescription.value =
      data.tailored_description || ""

    tailoredResume.value =
      data.tailored_resume || ""

    demonstratedSkills.value =
      data.demonstrated_skills || []

    developingSkills.value =
      data.developing_skills || []

    if (!tailoredResume.value) {
      throw new Error(
        "The backend returned an empty tailored resume."
      )
    }

  } catch (error: any) {
    console.error(
      "Tailoring error:",
      error.response?.data ||
      error.message
    )

    tailoredSummary.value = ""
    tailoredDescription.value = ""
    tailoredResume.value = ""
    demonstratedSkills.value = []
    developingSkills.value = []

    alert(
      error.response?.data?.detail ||
      error.message ||
      "Resume tailoring failed."
    )

  } finally {
    loadingTailor.value = false
  }
}
const calculateLocalAnalysis = () => {
  const resumeKeywords = extractKeywords(resumeText.value)
  const jobKeywords = extractKeywords(jobDescription.value)

  const matched = jobKeywords.filter((keyword) =>
    resumeKeywords.includes(keyword)
  )

  const missing = jobKeywords.filter((keyword) =>
    !resumeKeywords.includes(keyword)
  )

  const total = matched.length + missing.length

  const scoreValue =
    total > 0 ? Math.round((matched.length / total) * 100) : 0

  return {
    matched,
    missing,
    score: scoreValue,
  }
}

const parseSuggestionData = (data: any) => {
  const rawSuggestions = safeJsonParse(data?.suggestions)
  const rawAnalysis = safeJsonParse(data?.analysis)

  let parsedData: any = {}

  if (typeof rawSuggestions === "object" && rawSuggestions !== null) {
    parsedData = rawSuggestions
  } else if (typeof rawAnalysis === "object" && rawAnalysis !== null) {
    parsedData = rawAnalysis
  } else if (typeof data === "object" && data !== null) {
    parsedData = data
  } else {
    parsedData = {
      recommendation: String(data),
    }
  }

  const recommendationText =
    parsedData.recommendation ??
    parsedData.suggestion ??
    parsedData.message ??
    rawSuggestions ??
    data?.recommendation ??
    data?.suggestion ??
    data?.message ??
    "No recommendation available."

  suggestionData.value = {
    word_count: Number(
      parsedData.word_count ??
        parsedData.words ??
        data?.word_count ??
        data?.words ??
        0
    ),
    character_count: Number(
      parsedData.character_count ??
        parsedData.characters ??
        data?.character_count ??
        data?.characters ??
        0
    ),
    recommendation: String(recommendationText),
  }

  suggestions.value = suggestionData.value.recommendation
}

const loadSuggestions = async () => {
  try {
    loadingSuggestions.value = true

    const data = await getResumeSuggestions(Number(route.params.id))

    parseSuggestionData(data)

    resumeText.value =
      data?.resume_text ||
      data?.full_text ||
      data?.content ||
      data?.resume_content ||
      data?.text ||
      ""

    if (!suggestionData.value.word_count && resumeText.value) {
      suggestionData.value.word_count = resumeText.value
        .trim()
        .split(/\s+/)
        .filter(Boolean).length
    }

    if (!suggestionData.value.character_count && resumeText.value) {
      suggestionData.value.character_count = resumeText.value.length
    }
  } catch (error) {
    console.error(error)

    suggestionData.value = {
      word_count: 0,
      character_count: 0,
      recommendation: "Unable to generate suggestions.",
    }

    suggestions.value = "Unable to generate suggestions."
  } finally {
    loadingSuggestions.value = false
  }
}

const calculateATS = async () => {
  if (!jobDescription.value.trim()) {
    alert("Please paste a job description.")
    return
  }

  if (!resumeText.value.trim()) {
    alert("Resume content is not available.")
    return
  }

  try {
    loadingATS.value = true

    const data = await getATSScore(
      resumeText.value,
      jobDescription.value
    )

    const parsedData = safeJsonParse(data)
    const parsedResult = safeJsonParse(parsedData?.result)
    const parsedAnalysis = safeJsonParse(parsedData?.analysis)

    const backendMatched =
      normaliseArray(parsedData?.matched_skills).length
        ? normaliseArray(parsedData?.matched_skills)
        : normaliseArray(parsedData?.matched_keywords).length
          ? normaliseArray(parsedData?.matched_keywords)
          : normaliseArray(parsedResult?.matched_skills).length
            ? normaliseArray(parsedResult?.matched_skills)
            : normaliseArray(parsedResult?.matched_keywords).length
              ? normaliseArray(parsedResult?.matched_keywords)
              : normaliseArray(parsedAnalysis?.matched_skills).length
                ? normaliseArray(parsedAnalysis?.matched_skills)
                : normaliseArray(parsedAnalysis?.matched_keywords)

    const backendMissing =
      normaliseArray(parsedData?.missing_skills).length
        ? normaliseArray(parsedData?.missing_skills)
        : normaliseArray(parsedData?.missing_keywords).length
          ? normaliseArray(parsedData?.missing_keywords)
          : normaliseArray(parsedResult?.missing_skills).length
            ? normaliseArray(parsedResult?.missing_skills)
            : normaliseArray(parsedResult?.missing_keywords).length
              ? normaliseArray(parsedResult?.missing_keywords)
              : normaliseArray(parsedAnalysis?.missing_skills).length
                ? normaliseArray(parsedAnalysis?.missing_skills)
                : normaliseArray(parsedAnalysis?.missing_keywords)

    const localAnalysis = calculateLocalAnalysis()

    matchedSkills.value = backendMatched.length
      ? backendMatched
      : localAnalysis.matched

    missingSkills.value = backendMissing.length
      ? backendMissing
      : localAnalysis.missing

    const rawScore =
      parsedData?.ats_score ??
      parsedData?.score ??
      parsedData?.match_score ??
      parsedData?.percentage ??
      parsedResult?.ats_score ??
      parsedResult?.score ??
      parsedAnalysis?.ats_score ??
      parsedAnalysis?.score

    const totalKeywords =
      matchedSkills.value.length + missingSkills.value.length

    atsScore.value = Number(rawScore)

    if (!Number.isFinite(atsScore.value) || atsScore.value === 0) {
      atsScore.value =
        totalKeywords > 0
          ? Math.round(
              (matchedSkills.value.length / totalKeywords) * 100
            )
          : localAnalysis.score
    }

    gapResult.value =
      `Matched skills: ${matchedSkills.value.join(", ") || "None"}\n\n` +
      `Missing skills: ${missingSkills.value.join(", ") || "None"}\n\n` +
      `Recommendation: Add the missing skills and job-specific keywords to improve your ATS score.`
  } catch (error: any) {
  console.error(
    "ATS calculation error:",
    error.response?.data || error.message
  )

  matchedSkills.value = []
  missingSkills.value = []
  atsScore.value = 0

  gapResult.value =
    error.response?.data?.detail ||
    error.message ||
    "Unable to calculate ATS score."

} finally {
  loadingATS.value = false
}
}
const tailorResumeContent = async () => {
  if (!jobDescription.value.trim()) {
    alert("Please paste a job description.")
    return
  }

  if (!resumeText.value.trim()) {
    alert("Resume content is not available.")
    return
  }

  loadingTailor.value = true

  try {
    const data = await tailorResumeApi(
      resumeText.value,
      jobDescription.value
    )

    console.log(
      "Tailoring result:",
      data
    )

    tailoredSummary.value =
      String(
        data.professional_summary || ""
      )

    tailoredDescription.value =
      String(
        data.tailored_description || ""
      )

    tailoredResume.value =
      String(
        data.tailored_resume || ""
      )

    demonstratedSkills.value =
      Array.isArray(data.demonstrated_skills)
        ? data.demonstrated_skills
        : []

    developingSkills.value =
      Array.isArray(data.developing_skills)
        ? data.developing_skills
        : []

    if (
      !tailoredSummary.value &&
      !tailoredDescription.value &&
      !tailoredResume.value
    ) {
      throw new Error(
        "The backend returned empty tailoring content."
      )
    }

  } catch (error: any) {
    console.error(
      "Tailoring page error:",
      error
    )

    tailoredSummary.value = ""
    tailoredDescription.value = ""
    tailoredResume.value = ""
    demonstratedSkills.value = []
    developingSkills.value = []

    alert(
      error.message ||
      "Failed to tailor resume."
    )

  } finally {
    loadingTailor.value = false
  }
}

const runGapAnalysis = async () => {
  if (!jobDescription.value.trim()) {
    alert("Please paste a job description.")
    return
  }

  if (!resumeText.value.trim()) {
    alert("Resume content is not available.")
    return
  }

  try {
    loadingGap.value = true

    const data = await analyzeGap(
      resumeText.value,
      jobDescription.value
    )

    console.log(
      "Gap analysis response:",
      data
    )

    matchedSkills.value =
      Array.isArray(data?.matched_skills)
        ? data.matched_skills
        : []

    missingSkills.value =
      Array.isArray(data?.missing_skills)
        ? data.missing_skills
        : []

    atsScore.value =
      Number(data?.ats_score || 0)

    gapResult.value =
      data?.gap_analysis ||
      data?.recommendation ||
      (
        `Matched skills: ${
          matchedSkills.value.join(", ") || "None"
        }\n\n` +
        `Missing skills: ${
          missingSkills.value.join(", ") || "None"
        }\n\n` +
        "Recommendation: Add the missing skills and job-specific keywords to improve your resume match."
      )

  } catch (error: any) {
    console.error(
      "Gap analysis error:",
      error.response?.data ||
      error.message
    )

    matchedSkills.value = []
    missingSkills.value = []
    atsScore.value = 0

    gapResult.value =
      error.response?.data?.detail ||
      error.message ||
      "Gap analysis failed."

  } finally {
    loadingGap.value = false
  }
}

const downloadAnalysisReport = () => {
  const reportContent = `
AI Resume Analysis Report

Resume Score:
${score.value}

ATS Score:
${atsScore.value}

AI Suggestions:
${suggestions.value}

Word Count:
${suggestionData.value.word_count}

Character Count:
${suggestionData.value.character_count}

Matched Skills:
${matchedSkills.value.join(", ") || "No matched skills found"}

Missing Skills:
${missingSkills.value.join(", ") || "No missing skills found"}

Gap Analysis:
${gapResult.value || "No gap analysis generated"}

Tailored Resume:
${tailoredResume.value || "No tailored resume generated"}
`

  const blob = new Blob([reportContent], {
    type: "text/plain",
  })

  const url = URL.createObjectURL(blob)

  const link = document.createElement("a")
  link.href = url
  link.download = "resume-analysis-report.txt"
  link.click()

  URL.revokeObjectURL(url)
}

onMounted(() => {
  loadSuggestions()
})
</script>

<style scoped>
.analysis-page {
  min-height: 100vh;
  background-image: url("../assets/login-background.png");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-attachment: fixed;
}

.overlay {
  min-height: 100vh;
  background: rgba(10, 12, 22, 0.35);
  padding-top: 90px;
  padding-bottom: 60px;
}

.analysis-container {
  max-width: 900px;
}

.page-title {
  color: white;
  text-align: center;
  font-size: 2.6rem;
  font-weight: 700;
  margin-bottom: 30px;
}

.nav-glass-bar {
  background: rgba(15, 18, 32, 0.45) !important;
  backdrop-filter: blur(14px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.glass-card {
  background: rgba(255, 255, 255, 0.05) !important;
  backdrop-filter: blur(20px) saturate(140%);
  -webkit-backdrop-filter: blur(20px) saturate(140%);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 28px;
  color: white;
  box-shadow:
    0 10px 40px rgba(0, 0, 0, 0.35),
    inset 0 1px 1px rgba(255, 255, 255, 0.08);
}

.section-title {
  color: #00e5ff;
  font-size: 2rem;
  font-weight: 700;
  margin-bottom: 30px;
}

.sub-title {
  color: white;
  font-size: 1.25rem;
  font-weight: 800;
  margin-bottom: 16px;
}

.score-wrapper {
  display: flex;
  justify-content: center;
}

.score-circle {
  width: 160px;
  height: 160px;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  font-size: 3rem;
  font-weight: bold;
  color: white;
  margin: 0 auto;
  background: linear-gradient(135deg, #00e5ff, #7c4dff);
  box-shadow:
    0 0 40px rgba(0, 229, 255, 0.4),
    0 0 80px rgba(124, 77, 255, 0.25);
}

.loader-wrapper {
  display: flex;
  justify-content: center;
  padding: 30px 0;
}

.stat-card {
  background: rgba(255, 255, 255, 0.08) !important;
  padding: 22px;
  text-align: center;
  border-radius: 18px;
  color: white;
  border: 1px solid rgba(255, 255, 255, 0.08);
}

.stat-title {
  color: #00e5ff;
  font-size: 0.95rem;
  font-weight: 700;
  margin-bottom: 12px;
}

.stat-value {
  font-size: 2.2rem;
  font-weight: 800;
  color: white;
}

.analysis-grid {
  display: grid;
  grid-template-columns: 280px 1fr;
  gap: 32px;
  align-items: start;
}

.score-panel {
  text-align: center;
}

.gap-panel {
  width: 100%;
}

.recommendation-box {
  background: rgba(0, 229, 255, 0.08);
  border-left: 5px solid #00e5ff;
  border-radius: 12px;
  padding: 22px 24px;
  color: white;
}

.recommendation-title {
  color: #00e5ff;
  font-size: 1.1rem;
  font-weight: 800;
  margin-bottom: 10px;
}

.recommendation-text {
  color: white;
  font-size: 1rem;
  line-height: 1.7;
  white-space: pre-line;
}

.suggestion-text {
  color: white;
  white-space: pre-line;
  line-height: 1.8;
  font-size: 1rem;
}

.button-row {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  margin-top: 18px;
}

.center-row {
  justify-content: center;
}

.action-btn {
  background: linear-gradient(135deg, #00e5ff, #7c4dff) !important;
  color: white !important;
  font-weight: bold;
}

.chip-area {
  margin-top: 10px;
  min-height: 38px;
}

.helper-text {
  color: rgba(255, 255, 255, 0.75);
  margin-top: 16px;
  font-size: 0.9rem;
}

@media (max-width: 768px) {
  .analysis-grid {
    grid-template-columns: 1fr;
  }

  .score-panel {
    text-align: left;
  }
}
</style>