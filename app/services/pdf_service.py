from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML
import os
from reportlab.pdfbase.pdfmetrics import stringWidth

TEMPLATE_DIR = "app/templates"
env = Environment(loader=FileSystemLoader(TEMPLATE_DIR))

def generate_pdf(template_name, context, output_file):
    template = env.get_template(template_name)
    html_content = template.render(**context)
    
    # Ensure the directory exists
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    
    # Generate the PDF
    HTML(string=html_content).write_pdf(output_file)
    
    # Return absolute path
    return os.path.abspath(output_file)


def draw_wrapped_text(
    c,
    text,
    x,
    y,
    max_width,
    font_name="Helvetica",
    font_size=9,
    leading=13
):
    """
    Draw wrapped text on the PDF canvas.

    Returns the updated vertical position after drawing.
    """

    cleaned_text = str(text or "").strip()

    if not cleaned_text:
        return y

    words = cleaned_text.split()
    lines = []
    current_line = ""

    for word in words:
        test_line = (
            f"{current_line} {word}".strip()
        )

        test_width = stringWidth(
            test_line,
            font_name,
            font_size
        )

        if test_width <= max_width:
            current_line = test_line
        else:
            if current_line:
                lines.append(current_line)

            current_line = word

    if current_line:
        lines.append(current_line)

    c.setFont(
        font_name,
        font_size
    )

    for line in lines:
        c.drawString(
            x,
            y,
            line
        )

        y -= leading

    return y