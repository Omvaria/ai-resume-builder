<template>
  <div class="modern-resume">
    <div class="top-accent"></div>

    <div class="left-column">
      <div class="profile-photo">
        <img
          v-if="resume.photo"
          :src="resume.photo"
          alt="Profile photo"
        />
        <div v-else class="photo-placeholder">
          {{ initials }}
        </div>
      </div>

      <h1 v-if="resume.name">
        {{ resume.name }}
      </h1>

      <p v-if="resume.title" class="job-title">
        {{ resume.title }}
      </p>

      <section v-if="resume.experiences.length">
        <h2>Professional Experience</h2>

        <div
          v-for="(exp, index) in resume.experiences"
          :key="'exp-' + index"
          class="item"
        >
          <h3 v-if="exp.role">
            {{ exp.role }}
          </h3>

          <p v-if="exp.company" class="sub-text">
            {{ exp.company }}
          </p>

          <p v-if="exp.description">
            {{ exp.description }}
          </p>
        </div>
      </section>

      <section v-if="resume.projects.length">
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
    </div>

    <div class="right-column">
      <section v-if="resume.email || resume.phone">
        <h2>Contact</h2>

        <p v-if="resume.phone" class="contact-line">
          ☎ {{ resume.phone }}
        </p>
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
        <p v-if="resume.email" class="contact-line">
          ✉ {{ resume.email }}
        </p>
      </section>

      <section v-if="resume.summary">
        <h2>Profile</h2>

        <div class="profile-box">
          {{ resume.summary }}
        </div>
      </section>

      <section v-if="resume.education.length">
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
        <h2>Key Skills</h2>

        <div class="skill-list">
          <span
            v-for="skill in skillsList"
            :key="skill"
            class="skill-chip"
          >
            {{ skill }}
          </span>
        </div>
      </section>

      <section v-if="resume.certifications.length">
        <h2>Certifications</h2>

        <div
          v-for="(cert, index) in resume.certifications"
          :key="'cert-' + index"
          class="item"
        >
          <p v-if="cert.name">
            {{ cert.name }}
          </p>
        </div>
      </section>
    </div>

    <div class="bottom-accent"></div>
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
    .filter((skill) => skill.length > 0)
})

const initials = computed(() => {
  if (!props.resume.name) return "Photo"

  return String(props.resume.name)
    .split(" ")
    .map((part) => part.charAt(0))
    .join("")
    .slice(0, 2)
    .toUpperCase()
})
</script>

<style scoped>
.modern-resume {
  position: relative;
  display: grid;
  grid-template-columns: 52% 48%;
  gap: 0;
  width: 100%;
  min-height: 720px;
  background: #ffffff;
  color: #30364a;
  border-radius: 18px;
  overflow: hidden;
  font-family: "Inter", Arial, sans-serif;
  box-shadow: 0 20px 45px rgba(0, 0, 0, 0.18);
}

.top-accent {
  position: absolute;
  top: 0;
  left: 0;
  width: 39%;
  height: 18px;
  background: #4b4a78;
  clip-path: polygon(0 0, 92% 0, 100% 100%, 0% 100%);
}

.bottom-accent {
  position: absolute;
  bottom: 0;
  right: 0;
  width: 39%;
  height: 18px;
  background: #4b4a78;
  clip-path: polygon(8% 0, 100% 0, 100% 100%, 0% 100%);
}

.left-column {
  padding: 42px 34px;
}

.right-column {
  padding: 42px 34px;
  border-left: 1px solid #e6e2d5;
}

.profile-photo {
  width: 78px;
  height: 78px;
  border-radius: 50%;
  background: #eef0df;
  margin-bottom: 18px;
  border: 6px solid #eef0df;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.profile-photo img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.photo-placeholder {
  font-size: 13px;
  color: #4b4a78;
  font-weight: 700;
}

h1 {
  font-size: 28px;
  margin: 0;
  color: #4b4a78;
  text-transform: uppercase;
  line-height: 1.1;
}

.job-title {
  color: #9ba35f;
  font-weight: 700;
  margin-top: 6px;
  margin-bottom: 26px;
}

section {
  margin-top: 26px;
}

h2 {
  color: #4b4a78;
  font-size: 12px;
  text-transform: uppercase;
  letter-spacing: 1.2px;
  margin-bottom: 12px;
}

.item {
  margin-bottom: 16px;
}

.item h3 {
  font-size: 13px;
  color: #4b4a78;
  margin: 0 0 4px;
}

.sub-text {
  background: #f3f1f7;
  padding: 6px 8px;
  color: #4b4a78;
  font-size: 11px;
  margin-bottom: 8px;
}

p {
  font-size: 12px;
  line-height: 1.6;
  margin: 5px 0;
}

.contact-line {
  font-size: 12px;
  color: #4b4a78;
  margin-bottom: 10px;
}

.profile-box {
  background: #f4f2f8;
  color: #4b4a78;
  padding: 12px;
  font-size: 12px;
  line-height: 1.6;
}

.skill-list {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.skill-chip {
  background: #e9e7dc;
  color: #4b4a78;
  font-size: 11px;
  padding: 7px 9px;
  border-radius: 3px;
}
</style>