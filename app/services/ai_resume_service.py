from app.ai.resume_generator import (
    improve_resume_text
)


def improve_resume_section(
    content: str
):

    improved_text = improve_resume_text(
        content
    )

    return improved_text