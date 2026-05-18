from fpdf import FPDF
from pathlib import Path

BASE = Path(r"C:\Users\berka\Desktop\sevda\What-is-a-Concerto")
SRC = BASE / "Konçerto-Nedir.md"
OUT = BASE / "Konçerto-Nedir.pdf"

content = SRC.read_text(encoding="utf-8")
lines = content.split("\n")

title = None
sections = []
current_heading = None
current_body = []

for line in lines:
    if line.startswith("# ") and not line.startswith("## "):
        title = line[2:].strip()
    elif line.startswith("## "):
        if current_heading is not None:
            sections.append((current_heading, current_body))
        current_heading = line[3:].strip()
        current_body = []
    else:
        if current_heading is not None:
            current_body.append(line)

if current_heading is not None:
    sections.append((current_heading, current_body))


class PDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font("Arial", "I", 9)
        self.set_text_color(120, 120, 120)
        self.cell(0, 10, f"{self.page_no()}", align="C")


pdf = PDF(format="A4")
pdf.set_auto_page_break(auto=True, margin=20)
pdf.set_margins(left=22, top=22, right=22)

pdf.add_font("Arial", "", r"C:\Windows\Fonts\arial.ttf")
pdf.add_font("Arial", "B", r"C:\Windows\Fonts\arialbd.ttf")
pdf.add_font("Arial", "I", r"C:\Windows\Fonts\ariali.ttf")
pdf.add_font("Arial", "BI", r"C:\Windows\Fonts\arialbi.ttf")

# Cover page
pdf.add_page()
pdf.set_text_color(0, 0, 0)
pdf.ln(80)
pdf.set_font("Arial", "B", 34)
pdf.multi_cell(0, 16, title, align="C")
pdf.ln(8)
pdf.set_font("Arial", "I", 14)
pdf.set_text_color(90, 90, 90)
pdf.multi_cell(0, 8, "Müzik Tarihi", align="C")

# Sections — each on its own page
for heading, body in sections:
    pdf.add_page()
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Arial", "B", 22)
    pdf.multi_cell(0, 12, heading)

    # Underline separator
    y = pdf.get_y() + 2
    pdf.set_draw_color(180, 180, 180)
    pdf.set_line_width(0.4)
    pdf.line(pdf.l_margin, y, pdf.w - pdf.r_margin, y)
    pdf.ln(8)

    in_blank = False
    for raw in body:
        line = raw.rstrip()
        if not line.strip():
            if not in_blank:
                pdf.ln(3)
                in_blank = True
            continue
        in_blank = False

        stripped = line.strip()
        if stripped.startswith("[") and stripped.endswith("]"):
            pdf.set_font("Arial", "I", 10)
            pdf.set_text_color(110, 110, 110)
            pdf.multi_cell(0, 6, stripped, align="C")
            pdf.set_text_color(0, 0, 0)
            pdf.ln(2)
        else:
            pdf.set_font("Arial", "", 11.5)
            pdf.set_text_color(20, 20, 20)
            pdf.multi_cell(0, 6.5, line, align="J")
            pdf.ln(1)

pdf.output(str(OUT))
print(f"PDF created: {OUT}")
print(f"Pages: {pdf.page_no()}")
