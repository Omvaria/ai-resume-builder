import axios from "axios";

// 1. THIS WAS THE MISSING FUNCTION! It fetches your list of resumes.
export const getMyResumes = async () => {
  try {
    // Note: If your backend URL for fetching resumes is different, update this link!
    const response = await axios.get("http://127.0.0.1:8000/resumes", {
      headers: {
        Authorization: `Bearer ${localStorage.getItem("token")}`
      }
    });
    return response.data;
  } catch (error) {
    console.error("Failed to fetch resumes:", error);
    return []; // Returns an empty array if it fails so the page doesn't crash
  }
};


// 2. The PDF download function we just built
export const downloadResume = async (id: number) => {
  try {
    const response = await axios.get(`http://127.0.0.1:8000/resume/download/${id}`, {
      headers: {
        Authorization: `Bearer ${localStorage.getItem("token")}`
      },
      responseType: 'blob', 
    });

    const url = window.URL.createObjectURL(new Blob([response.data]));
    const link = document.createElement('a');
    link.href = url;
    link.setAttribute('download', `Resume_${id}.pdf`); 
    document.body.appendChild(link);
    link.click(); 

    link.parentNode?.removeChild(link);
    window.URL.revokeObjectURL(url);

  } catch (error) {
    console.error("Failed to download resume:", error);
    alert("Could not download the PDF. Please try again.");
  }
};