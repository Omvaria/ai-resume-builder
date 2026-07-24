def improve_resume_prompt(text: str):
 
    return f"""
You are an expert professional resume writer.

Your task is to improve resume bullet points.

Rules:
- Make content professional
- Use action verbs
- Be concise
- ATS friendly
- Improve grammar
- Keep realistic wording
- Do not exaggerate

Resume Content:
{text}

Return only improved version.
"""


def generate_summary_prompt(
    role: str,
    skills: str,
    experience: str
):

    return f"""
Generate a professional resume summary.

Role:
{role}

Skills:
{skills}

Experience:
{experience}

Keep concise and ATS-friendly.
"""

def improve_resume_section_prompt(
    text: str,
    instruction: str
):

    return f"""
    You are a professional resume writer.

    Improve this resume content.

    Rules:
    - Make it professional
    - ATS friendly
    - Keep meaning same
    - Use action verbs
    - Keep concise

    Instruction:
    {instruction}

    Resume text:
    {text}

    Return only improved text.
    """
    
def analyze_resume_prompt(content: str):
   
    return f"""
    Analyze this resume section.

    Resume Content:
    {content}

    Provide:

    1. ATS score out of 100
    2. Strengths
    3. Weaknesses
    4. Suggestions for improvement

    Keep response professional.
    """