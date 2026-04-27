from fpdf import FPDF
pdf = FPDF()
pdf.add_page()
pdf.set_draw_color(0, 128, 0)
pdf.set_line_width(2)
try:
    pdf.ellipse(10, 10, 20, 20, style="D")
    print("ellipse worked")
except Exception as e:
    print("ellipse failed:", e)
