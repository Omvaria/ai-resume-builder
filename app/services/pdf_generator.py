import os
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import base64
import time
from io import BytesIO
from PIL import Image, ImageDraw
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.enums import TA_LEFT
from xml.sax.saxutils import escape
PAGE_WIDTH, PAGE_HEIGHT = A4

# --- Helper Functions ---

def split_skills(skills):
    if not skills: return []
    if isinstance(skills, list): return skills
    return [s.strip() for s in str(skills).replace("\n", ",").split(",") if s.strip()]

def check_page(c, y):
    if y < 70:
        c.showPage()
        return PAGE_HEIGHT - 60
    return y

def normalize_pdf_skills(data):
    skills = data.get("skills") or []

    if isinstance(skills, str):
        normalized_text = (
            skills
            .replace("•", ",")
            .replace(";", ",")
            .replace("|", ",")
            .replace("\n", ",")
        )

        skills = [
            skill.strip()
            for skill in normalized_text.split(",")
            if skill.strip()
        ]

    elif isinstance(skills, list):
        skills = [
            str(skill or "").strip()
            for skill in skills
            if str(skill or "").strip()
        ]

    else:
        skills = []

    cleaned_skills = []
    seen_skills = set()

    for skill in skills:
        normalized_skill = skill.casefold()

        if normalized_skill in seen_skills:
            continue

        seen_skills.add(normalized_skill)
        cleaned_skills.append(skill)

    return cleaned_skills
# --- Main Generator ---
def generate_resume_pdf(resume_data: dict):
    """
    Generate a PDF resume using the template saved with the resume.

    Supported templates:
    - simple_ats
    - professional_ats
    - executive_modern
    - europass
    """

    output_dir = os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            "..",
            "..",
            "generated_resumes"
        )
    )

    os.makedirs(
        output_dir,
        exist_ok=True
    )

    title = (
        resume_data.get("title")
        or resume_data.get("name")
        or "resume"
    )

    resume_id = (
        resume_data.get("id")
        or "0"
    )

    # Create a safe PDF filename
    safe_title_text = "".join(
        character
        if (
            character.isalnum()
            or character in {
                " ",
                "_",
                "-"
            }
        )
        else ""
        for character in str(title)
    ).strip()

    safe_title_text = (
        safe_title_text
        .replace(" ", "_")
    )

    if not safe_title_text:
        safe_title_text = "resume"

    # Add milliseconds so repeated downloads do not reuse an older file
    timestamp = int(
        time.time() * 1000
    )

    file_name = (
        f"{safe_title_text}_"
        f"{resume_id}_"
        f"{timestamp}.pdf"
    )

    pdf_path = os.path.abspath(
        os.path.join(
            output_dir,
            file_name
        )
    )

    # Resolve the summary once to reduce duplicate summary issues
    resolved_summary = (
        resume_data.get(
            "professional_summary"
        )
        or resume_data.get(
            "summary"
        )
        or ""
    )

    resume_data["summary"] = (
        resolved_summary
    )

    resume_data[
        "professional_summary"
    ] = resolved_summary

    # Normalise template values from the frontend/database
    raw_template_type = str(
        resume_data.get(
            "template_type"
        )
        or resume_data.get(
            "template_name"
        )
        or "simple_ats"
    ).strip().lower()

    normalized_template = (
        raw_template_type
        .replace("-", "_")
        .replace(" ", "_")
    )

    # Convert possible frontend/display names to backend values
    template_aliases = {
        "simple": "simple_ats",
        "simple_ats": "simple_ats",
        "simpleats": "simple_ats",

        "professional": "professional_ats",
        "professional_ats": "professional_ats",
        "professionalats": "professional_ats",

        "modern": "executive_modern",
        "modern_ats": "executive_modern",
        "modernats": "executive_modern",
        "executive": "executive_modern",
        "executive_modern": "executive_modern",
        "executivemodern": "executive_modern",

        "europass": "europass",
        "euro_pass": "europass",
        "europass_ats": "europass",
        "europassats": "europass"
    }

    selected_template = (
        template_aliases.get(
            normalized_template,
            normalized_template
        )
    )

    # Keep the resolved template available to template functions
    resume_data[
        "template_type"
    ] = selected_template

    print(
        "----------------------------------------"
    )
    print(
        "PDF GENERATION STARTED"
    )
    print(
        "Resume ID:",
        resume_id
    )
    print(
        "Original template value:",
        raw_template_type
    )
    print(
        "Normalized template value:",
        normalized_template
    )
    print(
        "Selected PDF template:",
        selected_template
    )
    print(
        "PDF output path:",
        pdf_path
    )
    print(
        "----------------------------------------"
    )

    pdf_canvas = canvas.Canvas(
        pdf_path,
        pagesize=A4
    )

    try:
        if selected_template == "professional_ats":
            draw_professional_ats(
                pdf_canvas,
                resume_data
            )

        elif selected_template == "executive_modern":
            draw_modern_resume(
                pdf_canvas,
                resume_data
            )

        elif selected_template == "europass":
            draw_europass_resume(
                pdf_canvas,
                resume_data
            )

        elif selected_template == "simple_ats":
            draw_simple_ats(
                pdf_canvas,
                resume_data
            )

        else:
            print(
                "WARNING: Unknown template type:",
                selected_template
            )

            print(
                "Falling back to Simple ATS."
            )

            resume_data[
                "template_type"
            ] = "simple_ats"

            draw_simple_ats(
                pdf_canvas,
                resume_data
            )

        pdf_canvas.save()

    except Exception:
        print(
            "ERROR: PDF generation failed."
        )

        print(
            "Template that failed:",
            selected_template
        )

        print(
            "PDF path:",
            pdf_path
        )

        import traceback
        traceback.print_exc()

        # Attempt to remove an incomplete PDF file
        try:
            if os.path.exists(pdf_path):
                os.remove(pdf_path)
        except OSError:
            pass

        raise

    if not os.path.exists(pdf_path):
        raise RuntimeError(
            "PDF generation finished, "
            "but the PDF file was not created."
        )

    if os.path.getsize(pdf_path) <= 0:
        try:
            os.remove(pdf_path)
        except OSError:
            pass

        raise RuntimeError(
            "The generated PDF file is empty."
        )

    print(
        "PDF generated successfully:",
        pdf_path
    )

    return pdf_path

# =====================================================
# SIMPLE ATS DESIGN - FULL PAGE
# =====================================================
def draw_simple_ats(c, data):
    c.setFillColor(colors.white)
    print("DEBUG: draw_simple_ats is running!")
    c.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=True, stroke=False)

    left, right = 35, PAGE_WIDTH - 35
    y = PAGE_HEIGHT - 45

    # 1. Name
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 26)
    c.drawCentredString(PAGE_WIDTH / 2, y, data.get("name") or "Your Name")
    y -= 30 # Increased gap

    # 2. Contact (Explicitly check keys)
    email = data.get("email") or ""
    phone = data.get("phone") or ""
    if email or phone:
        c.setFont("Helvetica", 9)
        c.drawCentredString(PAGE_WIDTH / 2, y, f"{email} | {phone}".strip(" | "))
        y -= 20

    # 3. LinkedIn
    if data.get("linkedin"):
        c.setFont("Helvetica", 9)
        c.setFillColor(colors.blue)
        c.drawCentredString(PAGE_WIDTH / 2, y, "LinkedIn Profile")
        # Ensure the link is actually there
        c.linkURL(data.get("linkedin"), (150, y, 450, y + 10))
        y -= 20

    c.setLineWidth(1.5)
    c.line(left, y, right, y)
    y -= 20

    # Summary
    summary = data.get("summary", "")
    if summary:
        y = simple_heading(c, y, "Professional Summary", left, right)
        style = ParagraphStyle(name="Simple", fontName="Helvetica", fontSize=10, leading=13, alignment=TA_JUSTIFY)
        paragraph = Paragraph(summary, style)
        _, used_height = paragraph.wrap(right - left, 120)
        y = simple_page_check(c, y - used_height)
        paragraph.drawOn(c, left, y)
        y -= 18

    # Remaining Sections
    y = simple_section_text(c, y, "Skills", data.get("skills"), left, right)
    y = simple_experience(c, y, data.get("experiences", []), left, right)
    y = simple_education(c, y, data.get("education", []), left, right)
    y = simple_projects(c, y, data.get("projects", []), left, right)
    simple_certifications(c, y, data.get("certifications", []), left, right)

def simple_page_check(c, y):
    if y < 45:
        c.showPage()
        c.setFillColor(colors.white)
        c.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=True, stroke=False)
        return PAGE_HEIGHT - 45
    return y

def simple_heading(c, y, title, left, right):
    y = simple_page_check(c, y)
    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(left, y, title.upper())
    y -= 5
    c.setLineWidth(0.6)
    c.line(left, y, right, y)
    return y - 15

def simple_section_text(c, y, title, text, left, right):
    if not text: return y
    y = simple_heading(c, y, title, left, right)
    c.setFont("Helvetica", 10)
    for line in wrap_text(text, 105):
        y = simple_page_check(c, y)
        c.drawString(left, y, line)
        y -= 13
    return y - 10

def simple_experience(c, y, experiences, left, right):
    if not experiences: return y
    y = simple_heading(c, y, "Work Experience", left, right)
    for exp in experiences:
        y = simple_page_check(c, y)
        company, role = exp.get("company", ""), exp.get("role", "")
        date = f"{exp.get('startDate', '')} - {exp.get('endDate', '')}".strip(" - ")
        c.setFont("Helvetica-Bold", 10)
        c.drawString(left, y, company)
        c.drawRightString(right, y, date)
        y -= 13
        c.setFont("Helvetica-Oblique", 10)
        c.drawString(left, y, role)
        y -= 13
        for line in wrap_text(exp.get("description", ""), 105):
            y = simple_page_check(c, y)
            c.drawString(left, y, line)
            y -= 13
        y -= 9
    return y

def simple_education(c, y, education, left, right):
    if not education: return y
    y = simple_heading(c, y, "Education", left, right)
    for edu in education:
        y = simple_page_check(c, y)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(left, y, edu.get("university", ""))
        y -= 13
        c.setFont("Helvetica-Oblique", 10)
        c.drawString(left, y, edu.get("degree", ""))
        y -= 13
    return y

def simple_projects(c, y, projects, left, right):
    if not projects: return y
    y = simple_heading(c, y, "Projects", left, right)
    for project in projects:
        y = simple_page_check(c, y)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(left, y, project.get("title", ""))
        y -= 13
        for line in wrap_text(project.get("description", ""), 105):
            y = simple_page_check(c, y)
            c.drawString(left, y, line)
            y -= 13
        y -= 8
    return y

def simple_certifications(c, y, certifications, left, right):
    if not certifications: return y
    y = simple_heading(c, y, "Certifications", left, right)
    c.setFont("Helvetica", 10)
    for cert in certifications:
        y = simple_page_check(c, y)
        c.drawString(left + 10, y, f"• {cert.get('name', '')}")
        y -= 13
    return y
# =====================================================
# PROFESSIONAL ATS DESIGN 
# =====================================================
def draw_professional_ats(c, data):
    brown = colors.HexColor("#9b7d73") 
    dark = colors.HexColor("#333333")
    
    # Background
    c.setFillColor(colors.white)
    c.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=True, stroke=False)

    left, right = 45, PAGE_WIDTH - 45
    y = PAGE_HEIGHT - 60

    # Draw Header (Name) - Using Times-Bold and Title Case to match Vue preview
    c.setFillColor(brown)
    c.setFont("Times-Bold", 36) 
    name = data.get("name") or "Your Name"
    # .title() ensures "OM VARIA" becomes "Om Varia"
    c.drawCentredString(PAGE_WIDTH / 2, y, name.title())
    y -= 30
    
    # Header (Job Title) - Match Vue preview styling
    c.setFillColor(dark)
    c.setFont("Times-Roman", 11)
    title = data.get("title") or ""
    c.drawCentredString(PAGE_WIDTH / 2, y, title.upper())
    y -= 25

    # Contact Info
    contact_parts = []
    if data.get("phone"): contact_parts.append(data.get("phone"))
    if data.get("email"): contact_parts.append(data.get("email"))
    
    # Construct the full string
    display_text = " — ".join(contact_parts)
    if data.get("linkedin"):
        if contact_parts: display_text += " — "
        display_text += "LinkedIn"
    
    if display_text:
        c.setFont("Helvetica", 9)
        text_width = c.stringWidth(display_text, "Helvetica", 9)
        
        # Pill Background Dimensions
        padding_x, padding_y = 20, 6
        box_width = text_width + (padding_x * 2)
        box_height = 18
        box_x = (PAGE_WIDTH - box_width) / 2
        box_y = y - 4
        
        # Draw Brown Pill
        c.setFillColor(brown)
        c.roundRect(box_x, box_y, box_width, box_height, radius=9, fill=True, stroke=False)
        
        # Draw White Text Centered
        c.setFillColor(colors.white)
        c.drawCentredString(PAGE_WIDTH / 2, y + 1, display_text)
        
        # Make "LinkedIn" clickable
        # Make "LinkedIn" clickable
        # Make "LinkedIn" clickable
        if data.get("linkedin"):
            linkedin_url = data.get("linkedin")
            # Ensure the URL is valid
            if not linkedin_url.startswith("http"):
                linkedin_url = "https://" + linkedin_url
            
            # Calculate the precise position of the word "LinkedIn"
            base_text = " — ".join(contact_parts)
            if contact_parts: base_text += " — "
            
            # Calculate offset and width for the clickable area
            offset_x = c.stringWidth(base_text, "Helvetica", 9)
            linkedin_width = c.stringWidth("LinkedIn", "Helvetica", 9)
            
            # Define the link rectangle (x1, y1, x2, y2)
            # We add a small buffer (±5 pixels) to the width to make clicking easier
            link_x_start = box_x + offset_x
            rect = (link_x_start - 2, box_y, link_x_start + linkedin_width + 2, box_y + box_height)
            
            # Apply the link URL exactly over the "LinkedIn" text area
            c.linkURL(linkedin_url, rect, thickness=0, relative=0)
            
        y -= 35

    summary = data.get("summary", "")
    if summary:
        y = professional_heading(c, y, "Professional Summary", left, right)

        summary_style = ParagraphStyle(
            name="ProfessionalSummaryStyle",
            fontName="Times-Roman",
            fontSize=11,
            leading=14,
            alignment=TA_JUSTIFY,
        )

        paragraph = Paragraph(summary, summary_style)
        paragraph_width = right - left
        used_width, used_height = paragraph.wrap(paragraph_width, 130)

        y = professional_page_check(c, y - used_height)

        paragraph.drawOn(c, left, y)

        y -= 22

    y = professional_heading(c, y, "Work Experience", left, right)

    for exp in data.get("experiences") or []:
        if isinstance(exp, dict):
            y = professional_experience_item(c, y, exp, left, right)

    y = professional_heading(c, y, "Education", left, right)

    education_list = data.get("education") or []

    for edu in education_list:
        if isinstance(edu, list):
            for item in edu:
                if isinstance(item, dict):
                    y = professional_education_item(c, y, item, left, right)
        elif isinstance(edu, dict):
            y = professional_education_item(c, y, edu, left, right)

    y = professional_skills(c, y, data.get("skills"), left, right)

    y = professional_heading(c, y, "Projects", left, right)

    for proj in data.get("projects") or []:
        if isinstance(proj, dict):
            y = professional_projects_item(c, y, proj, left, right)

    y = professional_heading(c, y, "Certifications", left, right)

    for cert in data.get("certifications") or []:
        if isinstance(cert, dict):
            y = professional_certifications_item(c, y, cert, left, right)


def professional_experience_item(c, y, exp, left, right):
    y = professional_page_check(c, y)

    company = exp.get("company", "")
    role = exp.get("role", "")
    location = exp.get("location", "")
    start = exp.get("startDate", "")
    end = exp.get("endDate", "")
    description = exp.get("description", "")

    date = f"{start} - {end}".strip(" - ")
    title = f"{company} - {role}".strip(" - ")

    if title:
        c.setFillColor(colors.HexColor("#333333"))
        c.setFont("Times-Bold", 12)
        c.drawString(left, y, title)

    if date:
        c.setFont("Times-Roman", 10)
        c.drawRightString(right, y, date)

    y -= 15

    if location:
        c.setFont("Times-Italic", 10)
        c.drawString(left, y, location)
        y -= 13

    if description:
        c.setFont("Times-Roman", 11)

        for text_line in wrap_text(description, 95):
            y = professional_page_check(c, y)
            c.drawString(left, y, text_line)
            y -= 14

    return y - 10


def professional_education_item(c, y, edu, left, right):
    y = professional_page_check(c, y)

    degree = edu.get("degree", "")
    university = edu.get("university", "")
    location = edu.get("location", "")
    start = edu.get("startDate", "")
    end = edu.get("endDate", "")

    date = f"{start} - {end}".strip(" - ")

    if degree:
        c.setFillColor(colors.HexColor("#333333"))
        c.setFont("Times-Bold", 12)
        c.drawString(left, y, degree)

    if date:
        c.setFont("Times-Roman", 10)
        c.drawRightString(right, y, date)

    y -= 15

    if university:
        c.setFont("Times-Roman", 11)
        c.drawString(left, y, university)
        y -= 13

    if location:
        c.setFont("Times-Italic", 10)
        c.drawString(left, y, location)
        y -= 13

    return y - 9


def professional_projects_item(c, y, project, left, right):
    y = professional_page_check(c, y)

    title = project.get("title", "")
    description = project.get("description", "")

    if title:
        c.setFont("Times-Bold", 12)
        c.drawString(left, y, title)
        y -= 15

    if description:
        c.setFont("Times-Roman", 11)

        for text_line in wrap_text(description, 95):
            y = professional_page_check(c, y)
            c.drawString(left, y, text_line)
            y -= 14

    return y - 9


def professional_certifications_item(c, y, cert, left, right):
    y = professional_page_check(c, y)

    name = cert.get("name", "")

    if name:
        c.setFont("Times-Roman", 11)
        c.drawString(left + 15, y, f"• {name}")
        y -= 14

    return y


def professional_page_check(c, y):
    if y < 45:
        c.showPage()
        c.setFillColor(colors.white)
        c.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=True, stroke=False)
        return PAGE_HEIGHT - 55

    return y


def professional_heading(c, y, title, left, right):
    y = professional_page_check(c, y)

    brown = colors.HexColor("#9b7d73")
    c.setFillColor(brown)
    c.setFont("Times-Bold", 16) # Increased font size for impact
    c.drawString(left, y, title.upper()) # Uppercase for style
    y -= 7
    c.setStrokeColor(colors.HexColor("#cdbbb4")) # Subtle line
    c.setLineWidth(0.8)
    c.line(left, y, right, y)
    c.setFillColor(colors.black)

    return y - 17


def professional_skills(c, y, skills, left, right):
    skill_list = split_skills(skills)

    if not skill_list:
        return y

    y = professional_heading(c, y, "Skills", left, right)

    c.setFillColor(colors.black)
    c.setFont("Times-Roman", 11)

    for skill in skill_list:
        y = professional_page_check(c, y)
        c.drawString(left + 15, y, f"• {skill}")
        y -= 14

    return y - 10
# =====================================================
# EXECUTIVE MODERN DESIGN
# =====================================================
def safe_url(url):
    """
    Return a valid clickable URL.

    If the user enters a LinkedIn address without http/https,
    https:// is added automatically.
    """
    if not url:
        return ""

    url = str(url).strip()

    if not url:
        return ""

    if not url.startswith(
        (
            "http://",
            "https://"
        )
    ):
        url = "https://" + url

    return url


def draw_modern_resume(c, data):
    """
    Draw the Executive Modern resume.

    Left column:
    - Photo
    - Name
    - Job title
    - Professional experience
    - Projects

    Right column:
    - Contact
    - Profile
    - Education
    - Skills
    - Certifications
    """

    purple = colors.HexColor("#4b4a78")
    green = colors.HexColor("#9ba35f")
    light_bg = colors.HexColor("#f4f4f2")
    divider_color = colors.HexColor("#e6e2d5")

    # Page layout
    left_x = 0
    left_w = PAGE_WIDTH * 0.52

    right_x = left_w
    right_w = PAGE_WIDTH - right_x

    left_margin = 35
    right_margin = 35

    left_content_x = left_margin
    left_content_w = left_w - (left_margin * 2)

    right_content_x = right_x + right_margin
    right_content_w = right_w - (right_margin * 2)

    # Page background
    c.setFillColor(colors.white)
    c.rect(
        0,
        0,
        PAGE_WIDTH,
        PAGE_HEIGHT,
        fill=True,
        stroke=False
    )

    # Left-column background
    c.setFillColor(light_bg)
    c.rect(
        left_x,
        0,
        left_w,
        PAGE_HEIGHT,
        fill=True,
        stroke=False
    )

    # Decorative top and bottom bars
    c.setFillColor(purple)

    c.rect(
        left_x,
        PAGE_HEIGHT - 18,
        left_w * 0.88,
        18,
        fill=True,
        stroke=False
    )

    c.rect(
        PAGE_WIDTH - 210,
        0,
        210,
        18,
        fill=True,
        stroke=False
    )

    # Vertical divider
    c.setStrokeColor(divider_color)
    c.setLineWidth(0.8)

    c.line(
        right_x,
        0,
        right_x,
        PAGE_HEIGHT
    )

    # ---------------------------------------------------------
    # LEFT COLUMN HEADER
    # ---------------------------------------------------------

    photo_size = 78
    photo_x = left_content_x
    photo_y = PAGE_HEIGHT - 122

    photo_drawn = draw_circle_image(
        c,
        data.get("photo"),
        photo_x,
        photo_y,
        photo_size
    )

    if not photo_drawn:
        c.setFillColor(
            colors.HexColor("#eef0df")
        )

        c.circle(
            photo_x + (photo_size / 2),
            photo_y + (photo_size / 2),
            photo_size / 2,
            fill=True,
            stroke=False
        )

        initials = get_initials(
            data.get("name", "")
        )

        c.setFillColor(purple)
        c.setFont(
            "Helvetica-Bold",
            12
        )

        c.drawCentredString(
            photo_x + (photo_size / 2),
            photo_y + (photo_size / 2) - 4,
            initials or "Photo"
        )

    # Start name below the photograph
    y_left = photo_y - 24

    name = str(
        data.get("name")
        or "Your Name"
    ).upper()

    c.setFillColor(purple)
    c.setFont(
        "Helvetica-Bold",
        23
    )

    name_lines = wrap_text_by_width(
        c=c,
        text=name,
        font_name="Helvetica-Bold",
        font_size=23,
        max_width=left_content_w
    )

    for line in name_lines:
        c.drawString(
            left_content_x,
            y_left,
            line
        )

        y_left -= 27

    # Job title
    job_title = str(
        data.get("title")
        or ""
    ).strip()

    if job_title:
        c.setFillColor(green)
        c.setFont(
            "Helvetica-Bold",
            10
        )

        title_lines = wrap_text_by_width(
            c=c,
            text=job_title,
            font_name="Helvetica-Bold",
            font_size=10,
            max_width=left_content_w
        )

        for line in title_lines:
            c.drawString(
                left_content_x,
                y_left,
                line
            )

            y_left -= 14

    # Space before the left-column sections
    y_left -= 26

    # Professional experience
    y_left = modern_left_section(
        c=c,
        title="Professional Experience",
        items=data.get(
            "experiences",
            []
        ),
        x=left_content_x,
        y=y_left,
        width=left_content_w
    )

    # Projects
    y_left = modern_left_section(
        c=c,
        title="Projects",
        items=data.get(
            "projects",
            []
        ),
        x=left_content_x,
        y=y_left,
        width=left_content_w
    )

    # ---------------------------------------------------------
    # RIGHT COLUMN
    # ---------------------------------------------------------

    y_right = PAGE_HEIGHT - 74

    # Contact section
    y_right = modern_contact(
        c=c,
        data=data,
        x=right_content_x,
        y=y_right,
        width=right_content_w
    )

    # Use one summary value only
    summary = (
        data.get("professional_summary")
        or data.get("summary")
        or ""
    )

    # Profile section
    y_right = modern_profile(
        c=c,
        summary=summary,
        x=right_content_x,
        y=y_right,
        width=right_content_w
    )

    # Education section
    y_right = modern_education(
        c=c,
        education=data.get(
            "education",
            []
        ),
        x=right_content_x,
        y=y_right,
        width=right_content_w
    )

    # Skills section
    y_right = modern_skills(
        c=c,
        skills=data.get(
            "skills",
            ""
        ),
        x=right_content_x,
        y=y_right,
        width=right_content_w
    )

    # Certifications section
    modern_certs(
        c=c,
        certifications=data.get(
            "certifications",
            []
        ),
        x=right_content_x,
        y=y_right,
        width=right_content_w
    )


def draw_circle_image(
    c,
    image_data,
    x,
    y,
    size
):
    """
    Draw a Base64-encoded image as a circular profile photo.
    """
    try:
        if not image_data:
            return False

        img_str = str(
            image_data
        ).strip()

        if not img_str:
            return False

        if "base64," in img_str:
            img_str = img_str.split(
                "base64,",
                1
            )[1]

        elif img_str.startswith(
            "data:image"
        ):
            img_str = img_str.split(
                ",",
                1
            )[1]

        img_bytes = base64.b64decode(
            img_str
        )

        image = Image.open(
            BytesIO(img_bytes)
        ).convert("RGBA")

        image_width, image_height = (
            image.size
        )

        crop_size = min(
            image_width,
            image_height
        )

        crop_left = (
            image_width - crop_size
        ) // 2

        crop_top = (
            image_height - crop_size
        ) // 2

        image = image.crop(
            (
                crop_left,
                crop_top,
                crop_left + crop_size,
                crop_top + crop_size
            )
        )

        high_resolution_size = int(
            size * 4
        )

        image = image.resize(
            (
                high_resolution_size,
                high_resolution_size
            ),
            Image.Resampling.LANCZOS
        )

        mask = Image.new(
            "L",
            (
                high_resolution_size,
                high_resolution_size
            ),
            0
        )

        ImageDraw.Draw(
            mask
        ).ellipse(
            (
                0,
                0,
                high_resolution_size,
                high_resolution_size
            ),
            fill=255
        )

        image.putalpha(
            mask
        )

        image_buffer = BytesIO()

        image.save(
            image_buffer,
            format="PNG"
        )

        image_buffer.seek(0)

        c.drawImage(
            ImageReader(
                image_buffer
            ),
            x,
            y,
            width=size,
            height=size,
            mask="auto"
        )

        return True

    except Exception as error:
        print(
            "DEBUG: Image processing failed:",
            error
        )

        return False


def get_initials(name):
    """
    Return a maximum of two initials from the person's name.
    """
    return "".join(
        part[0]
        for part in str(
            name or ""
        ).split()
        if part
    ).upper()[:2]


def modern_heading(
    c,
    title,
    x,
    y
):
    """
    Draw a Modern-template section heading.
    """
    if not title:
        return y

    c.setFillColor(
        colors.HexColor("#4b4a78")
    )

    c.setFont(
        "Helvetica-Bold",
        10
    )

    c.drawString(
        x,
        y,
        str(title).upper()
    )

    return y - 20


def modern_left_section(
    c,
    title,
    items,
    x,
    y,
    width
):
    """
    Draw experience or project entries in the left column.
    """
    if not items:
        return y

    y = modern_heading(
        c,
        title,
        x,
        y
    )

    if not isinstance(
        items,
        list
    ):
        items = [items]

    for item in items:
        if y < 75:
            return y

        if not isinstance(
            item,
            dict
        ):
            item = {
                "description": str(
                    item
                )
            }

        heading = str(
            item.get("role")
            or item.get("title")
            or item.get("name")
            or item.get("company")
            or ""
        ).strip()

        company = str(
            item.get("company")
            or item.get("organisation")
            or item.get("organization")
            or ""
        ).strip()

        location = str(
            item.get("location")
            or ""
        ).strip()

        start_date = str(
            item.get("startDate")
            or item.get("start_date")
            or ""
        ).strip()

        end_date = str(
            item.get("endDate")
            or item.get("end_date")
            or ""
        ).strip()

        description = str(
            item.get("description")
            or item.get("details")
            or ""
        ).strip()

        if heading:
            c.setFillColor(
                colors.HexColor("#4b4a78")
            )

            c.setFont(
                "Helvetica-Bold",
                10
            )

            heading_lines = wrap_text_by_width(
                c=c,
                text=heading,
                font_name="Helvetica-Bold",
                font_size=10,
                max_width=width
            )

            for line in heading_lines:
                if y < 75:
                    return y

                c.drawString(
                    x,
                    y,
                    line
                )

                y -= 14

        # Do not repeat the company if it was already used as heading
        if (
            company
            and company.lower()
            != heading.lower()
        ):
            c.setFillColor(
                colors.HexColor("#4b4a78")
            )

            c.setFont(
                "Helvetica",
                9
            )

            company_text = company

            if location:
                company_text = (
                    f"{company} — {location}"
                )

            company_lines = wrap_text_by_width(
                c=c,
                text=company_text,
                font_name="Helvetica",
                font_size=9,
                max_width=width
            )

            for line in company_lines:
                if y < 75:
                    return y

                c.drawString(
                    x,
                    y,
                    line
                )

                y -= 13

        date_parts = []

        if start_date:
            date_parts.append(
                start_date
            )

        if end_date:
            date_parts.append(
                end_date
            )

        date_text = " - ".join(
            date_parts
        )

        if date_text:
            c.setFillColor(
                colors.HexColor("#555555")
            )

            c.setFont(
                "Helvetica-Oblique",
                8
            )

            c.drawString(
                x,
                y,
                date_text
            )

            y -= 13

        if description:
            description_style = ParagraphStyle(
                name=(
                    f"ModernLeftDescription"
                    f"{id(item)}"
                ),
                fontName="Helvetica",
                fontSize=8.5,
                leading=12,
                textColor=colors.black,
                alignment=TA_LEFT,
                spaceBefore=0,
                spaceAfter=0
            )

            safe_description = escape(
                description
            ).replace(
                "\n",
                "<br/>"
            )

            paragraph = Paragraph(
                safe_description,
                description_style
            )

            _, paragraph_height = (
                paragraph.wrap(
                    width,
                    PAGE_HEIGHT
                )
            )

            if (
                y - paragraph_height
                < 70
            ):
                return y

            paragraph.drawOn(
                c,
                x,
                y - paragraph_height
            )

            y -= (
                paragraph_height + 10
            )

        y -= 7

    return y - 10


def modern_contact(
    c,
    data,
    x,
    y,
    width
):
    """
    Draw contact information only.

    The professional summary must not be drawn here.
    """
    phone = str(
        data.get("phone")
        or ""
    ).strip()

    email = str(
        data.get("email")
        or ""
    ).strip()

    linkedin = str(
        data.get("linkedin")
        or ""
    ).strip()

    if not phone and not email and not linkedin:
        return y

    y = modern_heading(
        c,
        "Contact",
        x,
        y
    )

    contact_color = colors.HexColor(
        "#4b4a78"
    )

    c.setFillColor(
        contact_color
    )

    c.setFont(
        "Helvetica",
        8.5
    )

    if phone:
        phone_text = (
            f"Phone: {phone}"
        )

        phone_lines = wrap_text_by_width(
            c=c,
            text=phone_text,
            font_name="Helvetica",
            font_size=8.5,
            max_width=width
        )

        for line in phone_lines:
            c.drawString(
                x,
                y,
                line
            )

            y -= 14

    if email:
        email_text = (
            f"Email: {email}"
        )

        email_lines = wrap_text_by_width(
            c=c,
            text=email_text,
            font_name="Helvetica",
            font_size=8.5,
            max_width=width
        )

        for line_index, line in enumerate(
            email_lines
        ):
            c.setFillColor(
                contact_color
            )

            c.drawString(
                x,
                y,
                line
            )

            if line_index == 0:
                line_width = (
                    c.stringWidth(
                        line,
                        "Helvetica",
                        8.5
                    )
                )

                c.linkURL(
                    f"mailto:{email}",
                    (
                        x,
                        y - 2,
                        x + line_width,
                        y + 10
                    ),
                    relative=0
                )

            y -= 14

    if linkedin:
        linkedin_url = safe_url(
            linkedin
        )

        link_text = (
            "LinkedIn Profile"
        )

        c.setFont(
            "Helvetica",
            8.5
        )

        link_width = (
            c.stringWidth(
                link_text,
                "Helvetica",
                8.5
            )
        )

        c.setFillColor(
            colors.blue
        )

        c.drawString(
            x,
            y,
            link_text
        )

        c.setStrokeColor(
            colors.blue
        )

        c.setLineWidth(
            0.5
        )

        c.line(
            x,
            y - 1,
            x + link_width,
            y - 1
        )

        c.linkURL(
            linkedin_url,
            (
                x,
                y - 3,
                x + link_width,
                y + 10
            ),
            relative=0
        )

        y -= 16

    c.setFillColor(
        colors.black
    )

    return y - 28


def modern_profile(
    c,
    summary,
    x,
    y,
    width
):
    """
    Draw the professional summary once, inside the right-side Profile box.
    """
    summary = str(
        summary
        or ""
    ).strip()

    if not summary:
        return y

    y = modern_heading(
        c,
        "Profile",
        x,
        y
    )

    box_padding_x = 10
    box_padding_y = 10

    profile_style = ParagraphStyle(
        name="ModernProfileStyle",
        fontName="Helvetica",
        fontSize=8.5,
        leading=12,
        textColor=colors.HexColor(
            "#4b4a78"
        ),
        alignment=TA_LEFT,
        spaceBefore=0,
        spaceAfter=0
    )

    safe_summary = escape(
        summary
    ).replace(
        "\n",
        "<br/>"
    )

    paragraph = Paragraph(
        safe_summary,
        profile_style
    )

    paragraph_width = (
        width - (box_padding_x * 2)
    )

    _, paragraph_height = (
        paragraph.wrap(
            paragraph_width,
            PAGE_HEIGHT
        )
    )

    box_height = (
        paragraph_height
        + (box_padding_y * 2)
    )

    c.setFillColor(
        colors.HexColor("#f4f2f8")
    )

    c.rect(
        x,
        y - box_height + 5,
        width,
        box_height,
        fill=True,
        stroke=False
    )

    paragraph.drawOn(
        c,
        x + box_padding_x,
        y - paragraph_height - box_padding_y + 5
    )

    return y - box_height - 24


def modern_education(
    c,
    education,
    x,
    y,
    width
):
    """
    Draw education entries in the right column.
    """
    if not education:
        return y

    if not isinstance(
        education,
        list
    ):
        education = [education]

    y = modern_heading(
        c,
        "Education",
        x,
        y
    )

    for education_item in education:
        if y < 75:
            return y

        if not isinstance(
            education_item,
            dict
        ):
            education_item = {
                "degree": str(
                    education_item
                )
            }

        degree = str(
            education_item.get("degree")
            or education_item.get("qualification")
            or education_item.get("title")
            or ""
        ).strip()

        university = str(
            education_item.get("university")
            or education_item.get("institution")
            or education_item.get("school")
            or ""
        ).strip()

        location = str(
            education_item.get("location")
            or ""
        ).strip()

        start_date = str(
            education_item.get("startDate")
            or education_item.get("start_date")
            or ""
        ).strip()

        end_date = str(
            education_item.get("endDate")
            or education_item.get("end_date")
            or ""
        ).strip()

        if degree:
            c.setFillColor(
                colors.HexColor("#4b4a78")
            )

            c.setFont(
                "Helvetica-Bold",
                10
            )

            degree_lines = wrap_text_by_width(
                c=c,
                text=degree,
                font_name="Helvetica-Bold",
                font_size=10,
                max_width=width
            )

            for line in degree_lines:
                c.drawString(
                    x,
                    y,
                    line
                )

                y -= 14

        if university:
            university_text = university

            if location:
                university_text = (
                    f"{university}, {location}"
                )

            c.setFillColor(
                colors.black
            )

            c.setFont(
                "Helvetica",
                8.5
            )

            university_lines = wrap_text_by_width(
                c=c,
                text=university_text,
                font_name="Helvetica",
                font_size=8.5,
                max_width=width
            )

            for line in university_lines:
                c.drawString(
                    x,
                    y,
                    line
                )

                y -= 13

        date_parts = []

        if start_date:
            date_parts.append(
                start_date
            )

        if end_date:
            date_parts.append(
                end_date
            )

        date_text = " - ".join(
            date_parts
        )

        if date_text:
            c.setFillColor(
                colors.black
            )

            c.setFont(
                "Helvetica-Oblique",
                8
            )

            c.drawString(
                x,
                y,
                date_text
            )

            y -= 14

        y -= 8

    return y - 12


def modern_skills(
    c,
    skills,
    x,
    y,
    width
):
    """
    Draw skills as rounded chips.
    """
    if not skills:
        return y

    y = modern_heading(
        c,
        "Skills",
        x,
        y
    )

    if isinstance(
        skills,
        str
    ):
        normalized_skills = (
            skills
            .replace("\n", ",")
            .replace(";", ",")
        )

        skills_list = [
            skill.strip()
            for skill in normalized_skills.split(",")
            if skill.strip()
        ]

    elif isinstance(
        skills,
        list
    ):
        skills_list = []

        for skill in skills:
            if isinstance(
                skill,
                dict
            ):
                skill_text = (
                    skill.get("name")
                    or skill.get("skill")
                    or skill.get("title")
                    or skill.get("description")
                    or ""
                )
            else:
                skill_text = str(
                    skill or ""
                )

            skill_text = str(
                skill_text
            ).strip()

            if skill_text:
                skills_list.append(
                    skill_text
                )

    else:
        skills_list = [
            str(skills).strip()
        ]

    chip_background = colors.HexColor(
        "#e9e7dc"
    )

    purple = colors.HexColor(
        "#4b4a78"
    )

    current_x = x
    current_y = y

    font_name = "Helvetica"
    font_size = 7.5
    horizontal_padding = 7
    chip_height = 14
    chip_gap = 5
    row_gap = 18

    c.setFont(
        font_name,
        font_size
    )

    for skill in skills_list:
        skill = str(
            skill
        ).strip()

        if not skill:
            continue

        maximum_text_width = (
            width - (
                horizontal_padding * 2
            )
        )

        if (
            c.stringWidth(
                skill,
                font_name,
                font_size
            )
            > maximum_text_width
        ):
            skill_lines = wrap_text_by_width(
                c=c,
                text=skill,
                font_name=font_name,
                font_size=font_size,
                max_width=maximum_text_width
            )

            skill = (
                skill_lines[0]
                if skill_lines
                else skill
            )

        chip_width = (
            c.stringWidth(
                skill,
                font_name,
                font_size
            )
            + (horizontal_padding * 2)
        )

        if (
            current_x + chip_width
            > x + width
        ):
            current_x = x
            current_y -= row_gap

        if current_y < 70:
            return current_y

        c.setFillColor(
            chip_background
        )

        c.roundRect(
            current_x,
            current_y - 5,
            chip_width,
            chip_height,
            chip_height / 2,
            fill=True,
            stroke=False
        )

        c.setFillColor(
            purple
        )

        c.drawString(
            current_x + horizontal_padding,
            current_y,
            skill
        )

        current_x += (
            chip_width + chip_gap
        )

    return current_y - 30


def modern_certs(
    c,
    certifications,
    x,
    y,
    width
):
    """
    Draw certification entries in the right column.
    """
    if not certifications:
        return y

    if not isinstance(
        certifications,
        list
    ):
        certifications = [
            certifications
        ]

    y = modern_heading(
        c,
        "Certifications",
        x,
        y
    )

    c.setFillColor(
        colors.black
    )

    c.setFont(
        "Helvetica",
        8.5
    )

    for certification in certifications:
        if y < 70:
            return y

        if isinstance(
            certification,
            dict
        ):
            certification_text = str(
                certification.get("name")
                or certification.get("title")
                or certification.get("description")
                or ""
            ).strip()
        else:
            certification_text = str(
                certification
            ).strip()

        if not certification_text:
            continue

        bullet_width = c.stringWidth(
            "• ",
            "Helvetica",
            8.5
        )

        certification_lines = (
            wrap_text_by_width(
                c=c,
                text=certification_text,
                font_name="Helvetica",
                font_size=8.5,
                max_width=width - bullet_width
            )
        )

        for line_index, line in enumerate(
            certification_lines
        ):
            prefix = (
                "• "
                if line_index == 0
                else "  "
            )

            c.drawString(
                x,
                y,
                prefix + line
            )

            y -= 13

        y -= 4

    return y


def wrap_text(
    text,
    max_chars
):
    """
    Character-based text wrapping.

    Retained for compatibility with other template functions.
    """
    text = str(
        text
        or ""
    ).strip()

    if not text:
        return []

    words = text.split()
    lines = []
    current_line = ""

    for word in words:
        candidate_line = (
            f"{current_line} {word}"
        ).strip()

        if len(candidate_line) <= max_chars:
            current_line = candidate_line

        else:
            if current_line:
                lines.append(
                    current_line
                )

            current_line = word

    if current_line:
        lines.append(
            current_line
        )

    return lines


def wrap_text_by_width(
    c,
    text,
    font_name,
    font_size,
    max_width
):
    """
    Wrap text using actual ReportLab font width instead of character count.
    """
    text = str(
        text
        or ""
    ).strip()

    if not text:
        return []

    paragraphs = text.splitlines()
    wrapped_lines = []

    for paragraph_text in paragraphs:
        paragraph_text = (
            paragraph_text.strip()
        )

        if not paragraph_text:
            wrapped_lines.append("")
            continue

        words = paragraph_text.split()
        current_line = ""

        for word in words:
            candidate_line = (
                f"{current_line} {word}"
            ).strip()

            candidate_width = (
                c.stringWidth(
                    candidate_line,
                    font_name,
                    font_size
                )
            )

            if (
                candidate_width
                <= max_width
            ):
                current_line = (
                    candidate_line
                )

            else:
                if current_line:
                    wrapped_lines.append(
                        current_line
                    )

                # Handle a word that is itself wider than the column
                if (
                    c.stringWidth(
                        word,
                        font_name,
                        font_size
                    )
                    > max_width
                ):
                    remaining_word = word
                    partial_word = ""

                    for character in remaining_word:
                        candidate_partial = (
                            partial_word
                            + character
                        )

                        partial_width = (
                            c.stringWidth(
                                candidate_partial,
                                font_name,
                                font_size
                            )
                        )

                        if (
                            partial_width
                            <= max_width
                        ):
                            partial_word = (
                                candidate_partial
                            )

                        else:
                            if partial_word:
                                wrapped_lines.append(
                                    partial_word
                                )

                            partial_word = (
                                character
                            )

                    current_line = (
                        partial_word
                    )

                else:
                    current_line = word

        if current_line:
            wrapped_lines.append(
                current_line
            )

    return wrapped_lines
# =====================================================
# EUROPASS DESIGN
# =====================================================

def draw_europass_resume(c, data):
    left = 38
    right = PAGE_WIDTH - 38
    y = PAGE_HEIGHT - 45

    c.setFillColor(colors.white)
    c.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=True, stroke=False)

    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 24)
    c.drawString(left, y, data.get("name") or "Your Name")

    y -= 18
    c.setFont("Helvetica-Bold", 11)
    c.drawString(left, y, data.get("title") or "")

    y -= 18
    c.setFont("Helvetica", 8)

    contact = []
    if data.get("phone"):
        contact.append(f"☎ {data.get('phone')}")
    if data.get("email"):
        contact.append(f"✉ {data.get('email')}")
    if data.get("linkedin"):
        text = "LinkedIn Profile"
        font = "Helvetica"
        size = 9
        text_width = c.stringWidth(text, font, size)
        x = (PAGE_WIDTH - text_width) / 2

        c.setFillColor(colors.blue)
        c.setFont(font, size)
        c.drawString(x, y, text)

        c.linkURL(
            data.get("linkedin"),
            (x, y - 2, x + text_width, y + size + 2),
            relative=0
        )

        c.setFillColor(colors.black)
        y -= 14
    c.drawString(left, y, "   ".join(contact))
    y -= 24
    x=50
    summary = data.get("summary", "")
    if summary:
        c.setFont("Helvetica-Bold", 12)
        c.drawString(x, y, "Professional Summary")
        y -= 28

        summary_style = ParagraphStyle(
            name="SummaryStyle",
            fontName="Helvetica",
            fontSize=10,
            leading=13,
            alignment=TA_JUSTIFY,
        )

        paragraph = Paragraph(summary, summary_style)
        paragraph_width = 500
        paragraph_height = 90

        paragraph.wrapOn(c, paragraph_width, paragraph_height)
        paragraph.drawOn(c, x, y - paragraph_height)

        y -= paragraph_height + 20
    y -= 80
    y = europass_experience(c, y, data.get("experiences", []), left, right)
    y = europass_education(c, y, data.get("education", []), left, right)
    y = europass_skills(c, y, data.get("skills"), left, right)
    y = europass_projects(c, y, data.get("projects", []), left, right)
    europass_certifications(c, y, data.get("certifications", []), left, right)

def europass_page_check(c, y):
    if y < 50:
        c.showPage()
        c.setFillColor(colors.white)
        c.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=True, stroke=False)
        return PAGE_HEIGHT - 45
    return y


def europass_heading(c, y, title, left, right):
    y = europass_page_check(c, y)

    c.setFillColor(colors.black)
    c.setFont("Helvetica-Bold", 12)
    c.drawString(left, y, title.upper())

    y -= 5
    c.setStrokeColor(colors.black)
    c.setLineWidth(1.6)
    c.line(left, y, right, y)

    return y - 14


def europass_text_section(c, y, title, text, left, right):
    if not text:
        return y

    y = europass_heading(c, y, title, left, right)

    c.setFillColor(colors.black)
    c.setFont("Helvetica", 8.5)

    for line in wrap_text(text, 115):
        y = europass_page_check(c, y)
        c.drawString(left, y, line)
        y -= 11

    return y - 12


def europass_experience(c, y, experiences, left, right):
    if not experiences:
        return y

    y = europass_heading(c, y, "EXPERIENCE", left, right)

    for exp in experiences:
        y = europass_page_check(c, y)

        role = exp.get("role", "")
        company = exp.get("company", "")
        location = exp.get("location", "")
        start = exp.get("startDate", "")
        end = exp.get("endDate", "")
        description = exp.get("description", "")

        c.setFont("Helvetica-Bold", 10)
        c.drawString(left, y, role or "Job Title")
        y -= 12

        c.setFont("Helvetica-Bold", 9)
        c.drawString(left, y, company or "Company")
        y -= 11

        meta = f"{start} - {end or 'Present'}".strip(" - ")
        if location:
            meta += f"   📍 {location}"

        c.setFont("Helvetica", 8)
        c.drawString(left, y, meta)
        y -= 11

        c.setFont("Helvetica", 8.5)
        for bullet in split_bullets(description):
            y = europass_page_check(c, y)
            c.drawString(left + 10, y, f"• {bullet}")
            y -= 11

        c.setStrokeColor(colors.HexColor("#d8d8d8"))
        c.setLineWidth(0.4)
        c.line(left, y, right, y)
        y -= 12

    return y


def europass_education(c, y, education, left, right):
    if not education:
        return y

    y = europass_heading(c, y, "EDUCATION", left, right)

    for edu in education:
        y = europass_page_check(c, y)

        degree = edu.get("degree", "")
        university = edu.get("university", "")
        location = edu.get("location", "")
        start = edu.get("startDate", "")
        end = edu.get("endDate", "")

        c.setFont("Helvetica-Bold", 10)
        c.drawString(left, y, degree or "Degree")
        y -= 12

        c.setFont("Helvetica", 9)
        c.drawString(left, y, university or "University")
        y -= 11

        meta = f"{start} - {end or 'Present'}".strip(" - ")
        if location:
            meta += f"   📍 {location}"

        if meta:
            c.setFont("Helvetica", 8)
            c.drawString(left, y, meta)
            y -= 11

        c.setStrokeColor(colors.HexColor("#d8d8d8"))
        c.setLineWidth(0.4)
        c.line(left, y, right, y)
        y -= 12

    return y


def europass_skills(c, y, skills, left, right):
    skill_list = split_skills(skills)

    if not skill_list:
        return y

    y = europass_heading(c, y, "SKILLS", left, right)

    x = left
    c.setFont("Helvetica-Bold", 8)

    for skill in skill_list:
        skill_width = max(50, len(skill) * 5.2)

        if x + skill_width > right:
            x = left
            y -= 16

        y = europass_page_check(c, y)

        c.drawString(x, y, skill)
        c.setLineWidth(0.3)
        c.line(x, y - 3, x + skill_width, y - 3)

        x += skill_width + 12

    return y - 24


def europass_projects(c, y, projects, left, right):
    if not projects:
        return y

    y = europass_heading(c, y, "PROJECTS", left, right)

    for project in projects:
        y = europass_page_check(c, y)

        c.setFont("Helvetica-Bold", 10)
        c.drawString(left, y, project.get("title", ""))
        y -= 12

        c.setFont("Helvetica", 8.5)
        for line in wrap_text(project.get("description", ""), 115):
            y = europass_page_check(c, y)
            c.drawString(left, y, line)
            y -= 11

        y -= 8

    return y


def europass_certifications(c, y, certifications, left, right):
    if not certifications:
        return y

    y = europass_heading(c, y, "CERTIFICATION", left, right)

    col_gap = 25
    col_width = (right - left - col_gap) / 2

    for index, cert in enumerate(certifications):
        x = left if index % 2 == 0 else left + col_width + col_gap

        if index % 2 == 0:
            y = europass_page_check(c, y)

        c.setFont("Helvetica-Bold", 9)
        c.drawString(x, y, cert.get("name", ""))

        if index % 2 == 1:
            y -= 22

    return y


def split_bullets(text):
    if not text:
        return []

    return [
        item.strip()
        for item in str(text).replace("•", "\n").split("\n")
        if item.strip()
    ]