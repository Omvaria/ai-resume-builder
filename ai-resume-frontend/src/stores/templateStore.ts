import { defineStore } from "pinia"

export const useTemplateStore = defineStore("template", {
  state: () => ({
    selectedTemplate: "simple_ats"
  }),

  actions: {
    setTemplate(template: string) {
      this.selectedTemplate = String(template || "simple_ats")
        .toLowerCase()
        .replaceAll(" ", "_")
    }
  }
})