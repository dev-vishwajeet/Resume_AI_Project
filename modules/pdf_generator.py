import os
from fpdf import FPDF


def generate_resume(
    template,
    name,
    email,
    phone,
    address,
    linkedin,
    github,
    summary,
    college,
    degree,
    cgpa,
    graduation,
    skills,
    projects,
    experience,
    certifications,
    languages
):

    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # ==========================
    # TEMPLATE SETTINGS
    # ==========================

    if template == "Professional":
        header_font = ("Arial", "B", 22)
        section_font = ("Arial", "B", 15)
        body_font = ("Arial", "", 12)

    elif template == "Modern":
        header_font = ("Helvetica", "B", 24)
        section_font = ("Helvetica", "B", 16)
        body_font = ("Helvetica", "", 12)

    elif template == "Minimal":
        header_font = ("Times", "B", 20)
        section_font = ("Times", "B", 14)
        body_font = ("Times", "", 11)

    else:
        header_font = ("Arial", "B", 22)
        section_font = ("Arial", "B", 15)
        body_font = ("Arial", "", 12)

    # ==========================
    # HEADER
    # ==========================

    if template == "Modern":

        pdf.set_fill_color(41, 128, 185)
        pdf.set_text_color(255, 255, 255)

        pdf.set_font(
            header_font[0],
            header_font[1],
            header_font[2]
        )

        pdf.cell(
            0,
            15,
            name.upper(),
            ln=True,
            align="C",
            fill=True
        )

        pdf.set_text_color(0, 0, 0)

    else:

        pdf.set_font(
            header_font[0],
            header_font[1],
            header_font[2]
        )

        pdf.cell(
            0,
            12,
            name.upper(),
            ln=True,
            align="C"
        )

    pdf.set_font(
        body_font[0],
        body_font[1],
        body_font[2]
    )

    contact = f"{email} | {phone}"

    pdf.cell(0, 7, contact, ln=True, align="C")

    if linkedin.strip():
        pdf.cell(0, 7, linkedin, ln=True, align="C")

    if github.strip():
        pdf.cell(0, 7, github, ln=True, align="C")

    if address.strip():
        pdf.cell(0, 7, address, ln=True, align="C")

    pdf.ln(4)

    if template != "Minimal":
        y = pdf.get_y()
        pdf.line(10, y, 200, y)
        pdf.ln(8)

    # ==========================
    # PROFESSIONAL SUMMARY
    # ==========================

    if summary.strip():

        pdf.set_font(
            section_font[0],
            section_font[1],
            section_font[2]
        )

        pdf.cell(0, 8, "PROFESSIONAL SUMMARY", ln=True)

        pdf.set_font(
            body_font[0],
            body_font[1],
            body_font[2]
        )

        pdf.multi_cell(0, 7, summary)

        pdf.ln(4)

    # ==========================
    # EDUCATION
    # ==========================

    pdf.set_font(
        section_font[0],
        section_font[1],
        section_font[2]
    )

    pdf.cell(0, 8, "EDUCATION", ln=True)

    pdf.set_font(
        body_font[0],
        body_font[1],
        body_font[2]
    )

    education = (
        f"College: {college}\n"
        f"Degree: {degree}\n"
        f"CGPA: {cgpa}\n"
        f"Graduation Year: {graduation}"
    )

    pdf.multi_cell(0, 7, education)

    pdf.ln(4)

    # ==========================
    # SKILLS
    # ==========================

    if skills.strip():

        pdf.set_font(
            section_font[0],
            section_font[1],
            section_font[2]
        )

        pdf.cell(0, 8, "SKILLS", ln=True)

        pdf.set_font(
            body_font[0],
            body_font[1],
            body_font[2]
        )

        pdf.multi_cell(0, 7, skills)

        pdf.ln(4)

    # ==========================
    # PROJECTS
    # ==========================

    if projects.strip():

        pdf.set_font(
            section_font[0],
            section_font[1],
            section_font[2]
        )

        pdf.cell(0, 8, "PROJECTS", ln=True)

        pdf.set_font(
            body_font[0],
            body_font[1],
            body_font[2]
        )

        pdf.multi_cell(0, 7, projects)

        pdf.ln(4)

    # ==========================
    # EXPERIENCE
    # ==========================

    if experience.strip():

        pdf.set_font(
            section_font[0],
            section_font[1],
            section_font[2]
        )

        pdf.cell(0, 8, "EXPERIENCE", ln=True)

        pdf.set_font(
            body_font[0],
            body_font[1],
            body_font[2]
        )

        pdf.multi_cell(0, 7, experience)

        pdf.ln(4)

    # ==========================
    # CERTIFICATIONS
    # ==========================

    if certifications.strip():

        pdf.set_font(
            section_font[0],
            section_font[1],
            section_font[2]
        )

        pdf.cell(0, 8, "CERTIFICATIONS", ln=True)

        pdf.set_font(
            body_font[0],
            body_font[1],
            body_font[2]
        )

        pdf.multi_cell(0, 7, certifications)

        pdf.ln(4)

    # ==========================
    # LANGUAGES
    # ==========================

    if languages.strip():

        pdf.set_font(
            section_font[0],
            section_font[1],
            section_font[2]
        )

        pdf.cell(0, 8, "LANGUAGES", ln=True)

        pdf.set_font(
            body_font[0],
            body_font[1],
            body_font[2]
        )

        pdf.multi_cell(0, 7, languages)

    # ==========================
    # FOOTER
    # ==========================

    pdf.ln(8)

    pdf.set_font("Arial", "I", 9)

    pdf.cell(
        0,
        5,
        "Generated using AI Resume Builder",
        ln=True,
        align="C"
    )

    # ==========================
    # SAVE PDF
    # ==========================

    os.makedirs(
        "generated_resume",
        exist_ok=True
    )

    pdf_path = os.path.join(
        "generated_resume",
        f"{template}_resume.pdf"
    )

    pdf.output(pdf_path)

    return pdf_path