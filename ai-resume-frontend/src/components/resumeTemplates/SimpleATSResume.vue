<template>
  <div class="simple-ats">
    <h1>{{ resume.name || "Your Name" }}</h1>

    <p class="contact">
      <span v-if="resume.email">{{ resume.email }}</span>
      <span v-if="resume.email && resume.phone"> | </span>
      <span v-if="resume.phone">{{ resume.phone }}</span>
      <span v-if="resume.linkedin"> | </span>
      <a
        v-if="resume.linkedin"
        :href="resume.linkedin"
        target="_blank"
        rel="noopener noreferrer"
      >
        LinkedIn
      </a>
    </p>
    <hr />

    <section v-if="resume.summary">
      <h2>Professional Summary</h2>
      <p>{{ resume.summary }}</p>
    </section>

    <section v-if="resume.skills">
      <h2>Skills</h2>
      <p>{{ resume.skills }}</p>
    </section>

    <section v-if="resume.experiences?.length">
      <h2>Work Experience</h2>

      <div v-for="(exp, i) in resume.experiences" :key="i" class="entry">
        <div class="entry-header">
          <div>
            <h3>{{ exp.company }}</h3>
            <p class="role">{{ exp.role }}</p>
            <p v-if="exp.location">{{ exp.location }}</p>
          </div>

          <p class="date">
            {{ exp.startDate || "MM/YYYY" }} - {{ exp.endDate || "Present" }}
          </p>
        </div>

        <p>{{ exp.description }}</p>
      </div>
    </section>

    <section v-if="resume.education?.length">
      <h2>Education</h2>

      <div v-for="(edu, i) in resume.education" :key="i" class="entry">
        <div class="entry-header">
          <div>
            <h3>{{ edu.university }}</h3>
            <p class="role">{{ edu.degree }}</p>
            <p v-if="edu.location">{{ edu.location }}</p>
          </div>

          <p class="date">
            {{ edu.startDate || "MM/YYYY" }} - {{ edu.endDate || "Present" }}
          </p>
        </div>

        <p v-if="edu.grade">Grade / CGPA: {{ edu.grade }}</p>
        <p v-if="edu.description">{{ edu.description }}</p>
      </div>
    </section>

    <section v-if="resume.projects?.length">
      <h2>Projects</h2>

      <div v-for="(project, i) in resume.projects" :key="i" class="entry">
        <h3>{{ project.title }}</h3>
        <p>{{ project.description }}</p>
      </div>
    </section>

    <section v-if="resume.certifications?.length">
      <h2>Certifications</h2>

      <ul>
        <li v-for="(cert, i) in resume.certifications" :key="i">
          {{ cert.name }}
        </li>
      </ul>
    </section>
  </div>
</template>

<script setup lang="ts">
defineProps<{
  resume: any
}>()
</script>

<style scoped>
.simple-ats {
  background: white;
  color: #222;
  padding: 42px;
  min-height: 850px;
  font-family: Arial, sans-serif;
}

h1 {
  text-align: center;
  font-size: 30px;
  margin-bottom: 6px;
}

.contact {
  text-align: center;
  font-size: 13px;
  margin-bottom: 18px;
}

hr {
  border: none;
  border-top: 2px solid #222;
  margin: 18px 0;
}

h2 {
  font-size: 16px;
  text-transform: uppercase;
  border-bottom: 1px solid #999;
  margin-top: 22px;
  margin-bottom: 10px;
}

h3 {
  font-size: 14px;
  margin: 0;
}

.entry {
  margin-bottom: 18px;
}
a {
  color: inherit;
  text-decoration: underline;
}
.entry-header {
  display: flex;
  justify-content: space-between;
  gap: 20px;
}

.role {
  margin: 4px 0;
  font-style: italic;
  font-weight: 600;
}

.date {
  white-space: nowrap;
  font-size: 12px;
  font-weight: bold;
}

p,
li {
  font-size: 13px;
  line-height: 1.5;
}
</style>