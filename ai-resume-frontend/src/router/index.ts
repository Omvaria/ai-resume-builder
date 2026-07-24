import { createRouter, createWebHistory } from "vue-router"

import LoginView from "../views/LoginView.vue"
import DashboardView from "../views/DashboardView.vue"
import TempletSectionview from "../views/TempletSectionview.vue"
import CreateResumeView from "../views/CreateResumeView.vue"
import ResumeEditorView from "../views/ResumeEditorView.vue"
import ResumeBuilderView from "../views/ResumeBuilderView.vue"
import MyResumesView from "../views/MyResumesView.vue"
import TemplatePreviewView from "../views/TempletPreviewView.vue"
import SignupView from "../views/SignupView.vue"
import StartResumeView from "../views/StartResumeView.vue"
import ResumeAnalysisView from "../views/ResumeAnalysisView.vue"

const routes = [
  { path: "/", redirect: "/login" },

  { path: "/login", component: LoginView },
  { path: "/signup", component: SignupView },

  {
    path: "/dashboard",
    component: DashboardView,
    meta: { requiresAuth: true },
  },

  {
    path: "/start-resume",
    component: StartResumeView,
    meta: { requiresAuth: true },
  },

  {
    path: "/create-resume",
    component: CreateResumeView,
    meta: { requiresAuth: true },
  },

  {
    path: "/resume-builder/new",
    name: "ResumeBuilderNew",
    component: ResumeBuilderView,
    meta: { requiresAuth: true },
  },

  {
    path: "/resume-editor/:id",
    name: "ResumeEditor",
    component: ResumeEditorView,
    meta: { requiresAuth: true },
  },

  {
    path: "/my-resumes",
    component: MyResumesView,
    meta: { requiresAuth: true },
  },

  {
    path: "/templates/:id",
    component: TempletSectionview,
    meta: { requiresAuth: true },
  },

  {
    path: "/template-preview",
    component: TemplatePreviewView,
    meta: { requiresAuth: true },
  },

  {
    path: "/resume-analysis/:id",
    component: ResumeAnalysisView,
    meta: { requiresAuth: true },
  },

  {
    path: "/:pathMatch(.*)*",
    redirect: "/dashboard",
  },
  {
  path: "/resume-builder/:id",
  name: "resume-builder",
  component: () => import("../views/ResumeBuilderView.vue"),
  meta: {
    requiresAuth: true
  }
}
]
const router = createRouter({
  history: createWebHistory(),
  routes,
})

router.beforeEach((to) => {
  const token = localStorage.getItem("authToken")

  if (to.meta.requiresAuth && (!token || token === "undefined")) {
    return { path: "/login" }
  }

  return true
})

export default router