<template>
  <div class="europass-resume">
    <header class="header">
      <h1>{{ resume.name || "Your Name" }}</h1>

      <p class="job-title">
        {{ resume.title || "Job Title" }}
      </p>

      <div class="contact">
        <span v-if="resume.phone">☎ {{ resume.phone }}</span>
        <span v-if="resume.email">✉ {{ resume.email }}</span>
        <span v-if="resume.location">📍 {{ resume.location }}</span>
      </div>
      <p v-if="resume.linkedin">
        🔗
        <a
          :href="resume.linkedin"
          target="_blank"
          rel="noopener noreferrer"
        >
          LinkedIn Profile
        </a>
      </p>
    </header>

    <section v-if="resume.summary">
      <h2>SUMMARY</h2>
      <p>{{ resume.summary }}</p>
    </section>

    <section v-if="resume.experiences?.length">
      <h2>EXPERIENCE</h2>

      <div
        v-for="(exp, i) in resume.experiences"
        :key="'exp-' + i"
        class="entry"
      >
        <h3>{{ exp.role || "Job Title" }}</h3>
        <h4>{{ exp.company || "Company Name" }}</h4>

        <p class="meta">
          <span>{{ exp.startDate || "MM/YYYY" }} - {{ exp.endDate || "Present" }}</span>
          <span v-if="exp.location">📍 {{ exp.location }}</span>
        </p>

        <ul v-if="splitBullets(exp.description).length">
          <li
            v-for="(line, index) in splitBullets(exp.description)"
            :key="index"
          >
            {{ line }}
          </li>
        </ul>
      </div>
    </section>

    <section v-if="resume.education?.length">
      <h2>EDUCATION</h2>

      <div
        v-for="(edu, i) in resume.education"
        :key="'edu-' + i"
        class="entry"
      >
        <h3>{{ edu.degree || "Degree" }}</h3>
        <h4>{{ edu.university || "University" }}</h4>

        <p class="meta">
          <span>{{ edu.startDate || "MM/YYYY" }} - {{ edu.endDate || "Present" }}</span>
          <span v-if="edu.location">📍 {{ edu.location }}</span>
        </p>
      </div>
    </section>

    <section v-if="skillsList.length">
      <h2>SKILLS</h2>

      <div class="skills">
        <span
          v-for="skill in skillsList"
          :key="skill"
        >
          {{ skill }}
        </span>
      </div>
    </section>

    <section v-if="resume.projects?.length">
      <h2>PROJECTS</h2>

      <div
        v-for="(project, i) in resume.projects"
        :key="'project-' + i"
        class="entry"
      >
        <h3>{{ project.title }}</h3>
        <p>{{ project.description }}</p>
      </div>
    </section>

    <section v-if="resume.certifications?.length">
      <h2>CERTIFICATION</h2>

      <div class="cert-grid">
        <div
          v-for="(cert, i) in resume.certifications"
          :key="'cert-' + i"
          class="cert-item"
        >
          <h3>{{ cert.name }}</h3>
          <p v-if="cert.description">
            {{ cert.description }}
          </p>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue"

const props = defineProps<{
  resume: any
}>()

const skillsList = computed(() => {
  if (!props.resume.skills) return []

  return String(props.resume.skills)
    .split(/,|\n/)
    .map((skill) => skill.trim())
    .filter(Boolean)
})

const splitBullets = (text: string) => {
  if (!text) return []

  return String(text)
    .split(/\n|•/)
    .map((line) => line.trim())
    .filter(Boolean)
}
</script>

<style scoped>
.europass-resume {
  width: 100%;
  min-height: 850px;
  background: #ffffff;
  color: #111111;
  padding: 34px 38px;
  font-family: Arial, Helvetica, sans-serif;
  border-radius: 12px;
  box-sizing: border-box;
}

.header {
  text-align: left;
  margin-bottom: 18px;
}

.header h1 {
  font-size: 28px;
  font-weight: 900;
  margin: 0;
  line-height: 1.1;
  color: #111111;
}

.job-title {
  font-size: 13px;
  font-weight: 700;
  margin: 2px 0 8px;
  color: #222222;
}

.contact {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 9.5px;
  font-weight: 700;
  color: #222222;
}

section {
  margin-top: 18px;
}

h2 {
  font-size: 13px;
  font-weight: 900;
  color: #111111;
  border-bottom: 3px solid #111111;
  padding-bottom: 4px;
  margin: 0 0 8px;
  text-transform: uppercase;
}

.entry {
  padding-bottom: 9px;
  margin-bottom: 11px;
  border-bottom: 1px dashed #d4d4d4;
}

.entry h3 {
  font-size: 12px;
  font-weight: 700;
  margin: 0 0 2px;
  color: #111111;
}

.entry h4 {
  font-size: 11px;
  font-weight: 700;
  margin: 0 0 4px;
  color: #222222;
}

.meta {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  font-size: 9px;
  margin: 3px 0 5px;
  color: #333333;
}

p,
li {
  font-size: 9.5px;
  line-height: 1.42;
  margin: 0;
  color: #111111;
}

ul {
  margin: 4px 0 0;
  padding-left: 16px;
}

a {
  color: inherit;
  text-decoration: underline;
}
.skills {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 8px;
}

.skills span {
  font-size: 9.5px;
  font-weight: 700;
  border-bottom: 1px solid #999999;
  padding-bottom: 4px;
}

.cert-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 18px;
}

.cert-item h3 {
  font-size: 10.5px;
  font-weight: 800;
  margin: 0 0 3px;
}
</style>