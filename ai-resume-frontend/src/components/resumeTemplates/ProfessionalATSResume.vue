cv<template>
  <div class="professional-ats">
    <header class="header">
      <h1>{{ resume.name || "Your Name" }}</h1>

      <p v-if="resume.title" class="role">
        {{ resume.title }}
      </p>

      <div
        v-if="resume.phone || resume.email || resume.linkedin"
        class="contact-bar"
      >
        <span v-if="resume.phone">{{ resume.phone }}</span>
        <span v-if="resume.phone && resume.email"> — </span>
        <span v-if="resume.email">{{ resume.email }}</span>
        <span v-if="resume.linkedin"> — </span>
        <a
          v-if="resume.linkedin"
          :href="resume.linkedin"
          target="_blank"
          rel="noopener noreferrer"
        >
          LinkedIn
        </a>
      </div>
  
    </header>
    <section v-if="resume.summary">
      <p class="summary-text">
        {{ resume.summary }}
      </p>
    </section>

    <section v-if="resume.experiences?.length">
      <h2>Work Experience</h2>

      <div
        v-for="(exp, index) in resume.experiences"
        :key="'exp-' + index"
        class="item"
      >
        <h3 v-if="exp.company || exp.role">
          <span v-if="exp.company">{{ exp.company }}</span>
          <span v-if="exp.company && exp.role"> - </span>
          <span v-if="exp.role">{{ exp.role }}</span>
        </h3>

        <p v-if="exp.description">
          {{ exp.description }}
        </p>
      </div>
    </section>

    <section v-if="resume.education?.length">
      <h2>Education</h2>

      <div
        v-for="(edu, index) in resume.education"
        :key="'edu-' + index"
        class="item"
      >
        <h3 v-if="edu.degree">
          {{ edu.degree }}
        </h3>

        <p v-if="edu.university">
          {{ edu.university }}
        </p>
      </div>
    </section>

    <section v-if="skillsList.length">
      <h2>Skills</h2>

      <ul>
        <li
          v-for="skill in skillsList"
          :key="skill"
        >
          {{ skill }}
        </li>
      </ul>
    </section>

    <section v-if="resume.projects?.length">
      <h2>Projects</h2>

      <div
        v-for="(project, index) in resume.projects"
        :key="'project-' + index"
        class="item"
      >
        <h3 v-if="project.title">
          {{ project.title }}
        </h3>

        <p v-if="project.description">
          {{ project.description }}
        </p>
      </div>
    </section>

    <section v-if="resume.certifications?.length">
      <h2>Certifications</h2>

      <ul>
        <template v-for="(cert, index) in resume.certifications" :key="'cert-' + index">
          <li v-if="cert.name">
            {{ cert.name }}
          </li>
        </template>
      </ul>
  
    </section>
  </div>
</template>

<script setup lang="ts">
import { computed } from "vue"

interface Experience { company?: string; role?: string; description?: string }
interface Education { degree?: string; university?: string }
interface Project { title?: string; description?: string }
interface Certification { name?: string }

interface ResumeData {
  name?: string
  title?: string
  phone?: string
  email?: string
  summary?: string
  linkedin?: string
  skills?: string | string[]
  experiences: Experience[]
  education: Education[]
  projects: Project[]
  certifications: Certification[]
}

const props = defineProps<{
  resume: ResumeData
}>()

const skillsList = computed(() => {
  if (!props.resume.skills) return []
  return String(props.resume.skills)
    .split(/,|\n/)
    .map((skill) => skill.trim())
    .filter((skill) => skill.length > 0)
})
</script>

<style scoped>
.professional-ats {
  width: 100%;
  min-height: 720px;
  background: #ffffff;
  color: #333333;
  padding: 42px;
  border-radius: 18px;
  font-family: Georgia, "Times New Roman", serif;
  box-shadow: 0 20px 45px rgba(0, 0, 0, 0.18);
}

.header {
  text-align: center;
  margin-bottom: 28px;
}

.header h1 {
  margin: 0;
  color: #9b7d73;
  font-size: 34px;
  font-weight: 600;
  letter-spacing: 0.5px;
}

.role {
  margin: 6px 0 10px;
  font-size: 12px;
  color: #555555;
  text-transform: uppercase;
  letter-spacing: 0.7px;
}

.contact-bar {
  background: #9b7d73;
  color: white;
  padding: 8px 14px;
  border-radius: 3px;
  font-size: 11px;
  width: 72%;
  margin: 0 auto;
}

section {
  margin-top: 26px;
}

section h2 {
  color: #9b7d73;
  font-size: 18px;
  font-weight: 500;
  border-bottom: 1px solid #cdbbb4;
  padding-bottom: 6px;
  margin-bottom: 12px;
}

.summary-text,
section p,
li {
  font-size: 13px;
  line-height: 1.55;
}

.item {
  margin-bottom: 18px;
}

.item h3 {
  font-size: 14px;
  margin: 0 0 6px;
  font-weight: 700;
  color: #333333;
}

ul {
  margin-top: 6px;
  padding-left: 22px;
}

li {
  margin-bottom: 5px;
}
</style>