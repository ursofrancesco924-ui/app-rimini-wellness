import os
from fpdf import FPDF
from datetime import datetime
import report_content

class CleanOSPDF(FPDF):
    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(156, 163, 175)
        self.cell(0, 10, f'Report generato il {datetime.now().strftime("%d/%m/%Y")} al Rimini Wellness - Confidenziale e Proprietario', 0, 0, 'C')

def generate_pdf(lead):
    pdf = CleanOSPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    score_a_val = lead.score_a if lead.score_a else 0
    score_b_val = lead.score_b if lead.score_b else 0
    
    level_a = report_content.get_risk_level(score_a_val)
    level_b = report_content.get_risk_level(score_b_val)
    
    sub_scores = report_content.get_sub_scores(score_a_val, score_b_val)
    evidences = report_content.get_clinical_evidences(getattr(lead, 'risposte', {}), score_a_val, score_b_val)
    recommendations = report_content.get_improvement_plan(level_a, level_b)

    # Styling constants
    COLOR_DARK = (44, 62, 80)
    
    def get_level_color(level):
        if level == "high": return (231, 76, 60), (253, 237, 236)
        if level == "medium": return (230, 126, 34), (253, 242, 233)
        return (46, 204, 113), (234, 250, 241)

    def get_level_text(level):
        if level == "high": return "Critico"
        if level == "medium": return "Moderato"
        return "Elevato"

    # Header / Title
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(*COLOR_DARK)
    pdf.cell(0, 10, f"Report CleanOS: {lead.nome} {lead.cognome}", 0, 1, 'C')
    pdf.ln(5)

    # SCORE CARDS (SIDE BY SIDE)
    card_w = 90
    card_h = 75
    margin_x = 10
    gutter = 10
    start_y = pdf.get_y()
    
    # CARD 1 (Score A)
    pdf.set_fill_color(255, 255, 255)
    pdf.set_draw_color(248, 204, 198) # Light red border
    pdf.set_line_width(0.5)
    pdf.rect(margin_x, start_y, card_w, card_h, style="DF", round_corners=True, corner_radius=3)
    
    # Text inside Card 1
    pdf.set_xy(margin_x + 5, start_y + 5)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(card_w - 10, 6, "SCORE 1", 0, 1)
    
    pdf.set_x(margin_x + 5)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(231, 76, 60) # Reddish
    pdf.cell(card_w - 10, 5, "Salute orale -> Performance", 0, 1)
    
    # Badge Score A
    badge_color, badge_bg = get_level_color(level_a)
    pdf.set_fill_color(*badge_bg)
    pdf.set_draw_color(*badge_color)
    pdf.rect(margin_x + 30, start_y + 20, 25, 6, style="F", round_corners=True, corner_radius=3)
    pdf.set_xy(margin_x + 30, start_y + 20)
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(*badge_color)
    pdf.cell(25, 6, get_level_text(level_a), 0, 0, 'C')
    
    # Circular Gauge 1
    pdf.set_draw_color(*badge_color)
    pdf.set_line_width(2)
    pdf.ellipse(margin_x + 5, start_y + 18, 16, 16, style="D")
    pdf.set_xy(margin_x + 5, start_y + 18)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(16, 16, str(score_a_val), 0, 0, 'C')
    
    # Subtitle Text 1
    pdf.set_xy(margin_x + 30, start_y + 28)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(100, 100, 100)
    title_a, desc_a = report_content.get_score_interpretation("A", level_a)
    pdf.multi_cell(card_w - 35, 4, desc_a[:60] + "...")
    
    # Progress bars 1
    pdf.set_xy(margin_x + 5, start_y + 45)
    y_bar = start_y + 50
    for key, val in sub_scores["A"].items():
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(80, 80, 80)
        pdf.text(margin_x + 5, y_bar, key)
        
        pdf.set_draw_color(240, 240, 240)
        pdf.set_line_width(2)
        pdf.line(margin_x + 35, y_bar - 1, margin_x + 75, y_bar - 1)
        
        pdf.set_draw_color(231, 76, 60)
        pdf.line(margin_x + 35, y_bar - 1, margin_x + 35 + (40 * (val/100)), y_bar - 1)
        
        pdf.set_font("Helvetica", "B", 9)
        pdf.text(margin_x + 80, y_bar, str(val))
        y_bar += 8
    
    # CARD 2 (Score B)
    start_x_2 = margin_x + card_w + gutter
    pdf.set_fill_color(255, 255, 255)
    pdf.set_draw_color(200, 230, 201) # Light green border
    pdf.set_line_width(0.5)
    pdf.rect(start_x_2, start_y, card_w, card_h, style="DF", round_corners=True, corner_radius=3)
    
    # Text inside Card 2
    pdf.set_xy(start_x_2 + 5, start_y + 5)
    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(card_w - 10, 6, "SCORE 2", 0, 1)
    
    pdf.set_x(start_x_2 + 5)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(46, 204, 113) # Greenish
    pdf.cell(card_w - 10, 5, "Performance -> Salute orale", 0, 1)
    
    # Badge Score B
    badge_color_b, badge_bg_b = get_level_color(level_b)
    pdf.set_fill_color(*badge_bg_b)
    pdf.set_draw_color(*badge_color_b)
    pdf.rect(start_x_2 + 30, start_y + 20, 25, 6, style="F", round_corners=True, corner_radius=3)
    pdf.set_xy(start_x_2 + 30, start_y + 20)
    pdf.set_font("Helvetica", "B", 8)
    pdf.set_text_color(*badge_color_b)
    pdf.cell(25, 6, get_level_text(level_b), 0, 0, 'C')
    
    # Circular Gauge 2
    pdf.set_draw_color(*badge_color_b)
    pdf.set_line_width(2)
    pdf.ellipse(start_x_2 + 5, start_y + 18, 16, 16, style="D")
    pdf.set_xy(start_x_2 + 5, start_y + 18)
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(16, 16, str(score_b_val), 0, 0, 'C')
    
    # Subtitle Text 2
    pdf.set_xy(start_x_2 + 30, start_y + 28)
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(100, 100, 100)
    title_b, desc_b = report_content.get_score_interpretation("B", level_b)
    pdf.multi_cell(card_w - 35, 4, desc_b[:60] + "...")
    
    # Progress bars 2
    y_bar = start_y + 50
    for key, val in sub_scores["B"].items():
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(80, 80, 80)
        pdf.text(start_x_2 + 5, y_bar, key)
        
        pdf.set_draw_color(240, 240, 240)
        pdf.set_line_width(2)
        pdf.line(start_x_2 + 35, y_bar - 1, start_x_2 + 75, y_bar - 1)
        
        pdf.set_draw_color(46, 204, 113)
        pdf.line(start_x_2 + 35, y_bar - 1, start_x_2 + 35 + (40 * (val/100)), y_bar - 1)
        
        pdf.set_font("Helvetica", "B", 9)
        pdf.text(start_x_2 + 80, y_bar, str(val))
        y_bar += 8

    # EVIDENZE CLINICHE
    y_ev = start_y + card_h + 10
    
    def draw_evidence_section(title, section_evidences, y_start):
        # Header
        pdf.set_fill_color(255, 255, 255)
        pdf.set_draw_color(230, 230, 230)
        pdf.set_line_width(0.3)
        
        pdf.rect(margin_x, y_start, 190, 12, style="DF", round_corners=True, corner_radius=2)
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(40, 40, 40)
        pdf.set_xy(margin_x + 5, y_start + 3)
        pdf.cell(100, 6, title, 0, 0, 'L')
        
        y_cur = y_start + 15
        
        # Draw 2x2 grid for evidences
        grid_w = 92
        grid_h = 22
        for idx, ev in enumerate(section_evidences):
            col = idx % 2
            row = idx // 2
            x_box = margin_x + (col * (grid_w + 6))
            y_box = y_cur + (row * (grid_h + 4))
            
            # Colors
            if ev["color"] == "red":
                bg = (253, 237, 236); fg = (192, 57, 43)
            elif ev["color"] == "green":
                bg = (234, 250, 241); fg = (39, 174, 96)
            elif ev["color"] == "orange":
                bg = (253, 242, 233); fg = (211, 84, 0)
            else: # blue
                bg = (235, 245, 251); fg = (41, 128, 185)
                
            pdf.set_fill_color(*bg)
            pdf.set_draw_color(*bg)
            pdf.rect(x_box, y_box, grid_w, grid_h, style="DF", round_corners=True, corner_radius=2)
            
            pdf.set_font("Helvetica", "B", 9)
            pdf.set_text_color(*fg)
            pdf.set_xy(x_box + 3, y_box + 2)
            # FPDF2 unicode support requires a specific font, standard helvetica might not render ✓ and ▲.
            # We'll use multi_cell but replace icons with text prefixes if fonts are missing. 
            # Helvetica in fpdf2 standard fonts only supports latin-1.
            # I will replace icons with standard ascii
            icon_text = ""
            if ev["color"] == "red" or ev["color"] == "orange": icon_text = "!"
            elif ev["color"] == "green": icon_text = "v"
            elif ev["color"] == "blue": icon_text = ">"

            pdf.multi_cell(grid_w - 6, 4, f"{icon_text} {ev['title']}")
            
            pdf.set_font("Helvetica", "", 9)
            pdf.set_xy(x_box + 7, y_box + 8)
            pdf.multi_cell(grid_w - 10, 4, ev["text"])
            
        return y_cur + ((len(section_evidences) + 1) // 2) * (grid_h + 4)

    y_ev = draw_evidence_section("Evidenze cliniche - salute orale", evidences["A"], y_ev)
    y_ev = draw_evidence_section("Evidenze cliniche - attivita sportiva", evidences["B"], y_ev + 5)

    # RACCOMANDAZIONI
    y_rec = y_ev + 5
    if y_rec > 230:
        pdf.add_page()
        y_rec = 20

    pdf.set_fill_color(255, 255, 255)
    pdf.set_draw_color(230, 230, 230)
    pdf.rect(margin_x, y_rec, 190, 12, style="DF", round_corners=True, corner_radius=2)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(40, 40, 40)
    pdf.set_xy(margin_x + 5, y_rec + 3)
    pdf.cell(100, 6, "* Raccomandazioni prioritarie", 0, 0, 'L')
    
    y_cur = y_rec + 15
    
    for i, rec in enumerate(recommendations, 1):
        level, title, desc = rec
        
        if i == 1: num_col = (231, 76, 60); num_bg = (253, 237, 236)
        elif i == 2: num_col = (46, 204, 113); num_bg = (234, 250, 241)
        elif i == 3: num_col = (230, 126, 34); num_bg = (253, 242, 233)
        else: num_col = (52, 152, 219); num_bg = (235, 245, 251)
        
        pdf.set_fill_color(*num_bg)
        pdf.set_draw_color(*num_bg)
        pdf.ellipse(margin_x + 2, y_cur, 6, 6, style="F")
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(*num_col)
        pdf.set_xy(margin_x + 2, y_cur)
        pdf.cell(6, 6, str(i), 0, 0, 'C')
        
        pdf.set_font("Helvetica", "B", 10)
        pdf.set_text_color(50, 50, 50)
        pdf.set_xy(margin_x + 12, y_cur)
        # Handle special characters
        title_sanitized = title.encode('latin-1', 'replace').decode('latin-1')
        desc_sanitized = desc.encode('latin-1', 'replace').decode('latin-1')
        
        pdf.cell(0, 6, title_sanitized + " - ", 0, 0)
        
        w_title = pdf.get_string_width(title_sanitized + " - ")
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(80, 80, 80)
        pdf.set_xy(margin_x + 12 + w_title, y_cur)
        pdf.multi_cell(190 - 12 - w_title, 5, desc_sanitized)
        
        pdf.set_draw_color(240, 240, 240)
        pdf.set_line_width(0.2)
        y_cur = pdf.get_y() + 2
        pdf.line(margin_x, y_cur, margin_x + 190, y_cur)
        y_cur += 4
        
        if y_cur > 270:
            pdf.add_page()
            y_cur = 20

    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    report_dir = os.path.join(root_dir, '.tmp', 'reports')
    os.makedirs(report_dir, exist_ok=True)
    
    safe_name = f"{lead.nome}_{lead.cognome}".replace(" ", "_")
    filename = f"Report_CleanOS_{safe_name}.pdf"
    file_path = os.path.join(report_dir, filename)
    
    pdf.output(file_path)
    return file_path
