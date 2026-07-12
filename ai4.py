from bs4 import BeautifulSoup

from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH


def create_docx(html):

    soup = BeautifulSoup(html, "html.parser")

    doc = Document()

    # --------------------------
    # Page Layout
    # --------------------------

    section = doc.sections[0]

    section.top_margin = Inches(0.45)
    section.bottom_margin = Inches(0.45)
    section.left_margin = Inches(0.55)
    section.right_margin = Inches(0.55)

    section.header_distance = Inches(0.2)
    section.footer_distance = Inches(0.2)

    # --------------------------
    # Default Font
    # --------------------------

    normal = doc.styles["Normal"]

    normal.font.name = "Aptos"
    normal.font.size = Pt(11.5)

    normal.paragraph_format.space_after = Pt(4)

    # --------------------------
    # Parse HTML
    # --------------------------

    for element in soup.find_all(
        ["h1", "h2", "h3", "p", "ul", "hr"]
    ):

        # ======================
        # NAME
        # ======================

        if element.name == "h1":

            p = doc.add_paragraph()

            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

            run = p.add_run(
                element.get_text(strip=True)
            )

            run.bold = True
            run.font.size = Pt(28)
            run.font.color.rgb = RGBColor(20, 20, 20)

            p.space_after = Pt(3)

        # ======================
        # SECTION HEADINGS
        # ======================

        elif element.name == "h2":

            p = doc.add_paragraph()

            p.space_before = Pt(12)
            p.space_after = Pt(4)

            run = p.add_run(
                element.get_text(strip=True)
            )

            run.bold = True
            run.font.size = Pt(15)

            run.font.color.rgb = RGBColor(
                0,
                76,
                153
            )

        # ======================
        # JOB TITLES
        # ======================

        elif element.name == "h3":

            p = doc.add_paragraph()

            p.space_before = Pt(8)

            run = p.add_run(
                element.get_text(strip=True)
            )

            run.bold = True
            run.font.size = Pt(13)

        # ======================
        # PARAGRAPHS
        # ======================

        elif element.name == "p":

            text = element.get_text(
                " ",
                strip=True
            )

            p = doc.add_paragraph()

            if "|" in text:

                p.alignment = WD_ALIGN_PARAGRAPH.CENTER

                run = p.add_run(text)

                run.italic = True
                run.font.size = Pt(11)
                run.font.color.rgb = RGBColor(
                    95,
                    95,
                    95
                )

                p.space_after = Pt(10)

            else:

                run = p.add_run(text)

                run.bold = True

        # ======================
        # DIVIDER
        # ======================

        elif element.name == "hr":

            p = doc.add_paragraph()

            p.alignment = WD_ALIGN_PARAGRAPH.CENTER

            run = p.add_run(
                "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
            )

            run.font.color.rgb = RGBColor(
                0,
                82,
                155
            )

        # ======================
        # BULLETS
        # ======================

        elif element.name == "ul":

            for li in element.find_all(
                "li",
                recursive=False
            ):

                bullet = doc.add_paragraph(
                    style="List Bullet"
                )

                bullet.paragraph_format.space_after = Pt(2)

                run = bullet.add_run(
                    li.get_text(
                        " ",
                        strip=True
                    )
                )

                run.font.size = Pt(11.5)
    
    # --------------------------
    # Save File
    # --------------------------

    filename = "JobMatch_Resume.docx"

    doc.save(filename)

    return filename