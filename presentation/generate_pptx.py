import os
import sys
import re
from PIL import Image
import pptx
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

OUTPUT_PPTX = os.path.abspath("e:/mankeu/TUGAS4/presentation/BREN_Hamiding_10_Slides_Master_Presentation.pptx")
PREVIEWS_DIR = os.path.abspath("e:/mankeu/TUGAS4/presentation/previews")

# Brand Colors (Warm Alabaster + Navy Ink Palette)
BG_CANVAS = RGBColor(243, 239, 232)      # #f3efe8
CARD_BG = RGBColor(255, 255, 255)        # #ffffff
CARD_NAVY = RGBColor(14, 28, 79)         # #0e1c4f
CARD_NAVY_LIGHT = RGBColor(20, 37, 93)   # #14255d
BORDER_SLATE = RGBColor(203, 213, 225)   # #cbd5e1
TEXT_NAVY = RGBColor(14, 28, 79)         # #0e1c4f
TEXT_PROSE = RGBColor(51, 65, 85)        # #334155
TEXT_MUTED = RGBColor(100, 116, 139)     # #64748b
TEXT_WHITE = RGBColor(255, 255, 255)     # #ffffff
TEXT_WHITE_MUTED = RGBColor(148, 163, 184) # #94a3b8

ACCENT_CYAN = RGBColor(0, 112, 186)      # #0070ba
ACCENT_NAVY = RGBColor(14, 28, 79)       # #0e1c4f
ACCENT_EMERALD = RGBColor(13, 130, 83)   # #0d8253
ACCENT_AMBER = RGBColor(197, 131, 43)    # #c5832b
ACCENT_CRIMSON = RGBColor(168, 35, 35)   # #a82323
ROW_BG_LIGHT = RGBColor(248, 250, 252)   # #f8fafc

# Crop chart images with high resolution
def prepare_chart_images():
    os.makedirs(PREVIEWS_DIR, exist_ok=True)
    
    # Slide 01 Chart
    p1 = os.path.join(PREVIEWS_DIR, "slide_01.png")
    c1 = os.path.join(PREVIEWS_DIR, "chart_crop_01.png")
    if os.path.exists(p1):
        im = Image.open(p1)
        # Crop S-curve chart area
        im.crop((80, 330, 1160, 810)).save(c1)
        
    # Slide 02 Chart
    p2 = os.path.join(PREVIEWS_DIR, "slide_02.png")
    c2 = os.path.join(PREVIEWS_DIR, "chart_crop_02.png")
    if os.path.exists(p2):
        im = Image.open(p2)
        # Crop Waterfall chart area
        im.crop((80, 350, 1160, 820)).save(c2)
        
    # Slide 06 Chart
    p6 = os.path.join(PREVIEWS_DIR, "slide_06.png")
    c6 = os.path.join(PREVIEWS_DIR, "chart_crop_06.png")
    if os.path.exists(p6):
        im = Image.open(p6)
        # Crop Impairment bar chart area
        im.crop((80, 330, 1160, 820)).save(c6)

def add_header(slide, kicker_text, action_title_text, context_text):
    # Kicker & Context
    tb_kicker = slide.shapes.add_textbox(Inches(0.6), Inches(0.35), Inches(8.0), Inches(0.3))
    tf_k = tb_kicker.text_frame
    tf_k.word_wrap = True
    tf_k.margin_left = tf_k.margin_right = tf_k.margin_top = tf_k.margin_bottom = 0
    p_k = tf_k.paragraphs[0]
    p_k.text = kicker_text.upper()
    p_k.font.name = "Arial"
    p_k.font.size = Pt(10)
    p_k.font.bold = True
    p_k.font.color.rgb = ACCENT_CYAN
    
    tb_ctx = slide.shapes.add_textbox(Inches(8.5), Inches(0.35), Inches(4.23), Inches(0.3))
    tf_c = tb_ctx.text_frame
    tf_c.word_wrap = True
    tf_c.margin_left = tf_c.margin_right = tf_c.margin_top = tf_c.margin_bottom = 0
    p_c = tf_c.paragraphs[0]
    p_c.alignment = PP_ALIGN.RIGHT
    p_c.text = context_text
    p_c.font.name = "Arial"
    p_c.font.size = Pt(9.5)
    p_c.font.color.rgb = TEXT_MUTED

    # Action Title
    tb_title = slide.shapes.add_textbox(Inches(0.6), Inches(0.65), Inches(12.13), Inches(0.6))
    tf_t = tb_title.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_right = tf_t.margin_top = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = action_title_text
    p_t.font.name = "Arial"
    p_t.font.size = Pt(17)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_NAVY

    # Header divider line
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.6), Inches(1.22), Inches(12.13), Inches(0.015))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER_SLATE
    line.line.color.rgb = BORDER_SLATE

def add_footer(slide, slide_num):
    # Left Deck Identifier
    tb_left = slide.shapes.add_textbox(Inches(0.6), Inches(7.05), Inches(9.0), Inches(0.3))
    tf_l = tb_left.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_right = tf_l.margin_top = tf_l.margin_bottom = 0
    p_l = tf_l.paragraphs[0]
    p_l.text = "PT BARITO RENEWABLES ENERGY TBK — EVALUASI INVESTASI PLTP WKP HAMIDING"
    p_l.font.name = "Arial"
    p_l.font.size = Pt(9)
    p_l.font.color.rgb = TEXT_MUTED

    # Right Counter
    tb_right = slide.shapes.add_textbox(Inches(10.0), Inches(7.05), Inches(2.73), Inches(0.3))
    tf_r = tb_right.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_right = tf_r.margin_top = tf_r.margin_bottom = 0
    p_r = tf_r.paragraphs[0]
    p_r.alignment = PP_ALIGN.RIGHT
    p_r.text = f"SLIDE {slide_num:02d} / 10"
    p_r.font.name = "Arial"
    p_r.font.size = Pt(10)
    p_r.font.bold = True
    p_r.font.color.rgb = TEXT_NAVY

def add_exhibit_card(slide):
    # Left Exhibit Bento Box
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.6), Inches(1.32), Inches(7.6), Inches(5.6))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_BG
    card.line.color.rgb = BORDER_SLATE
    card.line.width = Pt(1.5)
    return card

def add_panel_card(slide, is_navy=False):
    # Right Metric Panel Bento Box
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.35), Inches(1.32), Inches(4.38), Inches(5.6))
    card.fill.solid()
    card.fill.fore_color.rgb = CARD_NAVY if is_navy else CARD_BG
    card.line.color.rgb = RGBColor(251, 191, 36) if (is_navy and hasattr(slide, 'is_slide_10')) else (RGBColor(51, 65, 85) if is_navy else BORDER_SLATE)
    card.line.width = Pt(2.0 if (is_navy and hasattr(slide, 'is_slide_10')) else 1.5)
    return card

def add_panel_content(slide, kicker, title, hero_val, hero_label, kv_list, summary_text, is_navy=False):
    left = Inches(8.55)
    width = Inches(3.98)
    
    # 1. Kicker
    tb_k = slide.shapes.add_textbox(left, Inches(1.48), width, Inches(0.25))
    tf_k = tb_k.text_frame
    tf_k.word_wrap = True
    tf_k.margin_left = tf_k.margin_right = tf_k.margin_top = tf_k.margin_bottom = 0
    p_k = tf_k.paragraphs[0]
    p_k.text = kicker.upper()
    p_k.font.name = "Arial"
    p_k.font.size = Pt(9.5)
    p_k.font.bold = True
    p_k.font.color.rgb = RGBColor(251, 191, 36) if is_navy else ACCENT_CYAN

    # 2. Title
    tb_t = slide.shapes.add_textbox(left, Inches(1.72), width, Inches(0.4))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_right = tf_t.margin_top = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    p_t.text = title
    p_t.font.name = "Arial"
    p_t.font.size = Pt(13.5)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT_WHITE if is_navy else TEXT_NAVY

    # 3. Hero Metric Box
    tb_h = slide.shapes.add_textbox(left, Inches(2.18), width, Inches(0.7))
    tf_h = tb_h.text_frame
    tf_h.word_wrap = True
    tf_h.margin_left = tf_h.margin_right = tf_h.margin_top = tf_h.margin_bottom = 0
    p_h = tf_h.paragraphs[0]
    p_h.text = hero_val
    p_h.font.name = "Arial"
    p_h.font.size = Pt(30)
    p_h.font.bold = True
    p_h.font.color.rgb = ACCENT_EMERALD if not is_navy else (RGBColor(56, 189, 248) if "194" in hero_val else RGBColor(52, 211, 153))

    p_hl = tf_h.add_paragraph()
    p_hl.text = hero_label.upper()
    p_hl.font.name = "Arial"
    p_hl.font.size = Pt(8.5)
    p_hl.font.bold = True
    p_hl.font.color.rgb = TEXT_WHITE_MUTED if is_navy else TEXT_MUTED

    # 4. Key-Value Rows
    cur_y = 2.95
    for key, val, is_highlight in kv_list:
        row_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(cur_y), width, Inches(0.42))
        row_box.fill.solid()
        row_box.fill.fore_color.rgb = RGBColor(25, 42, 102) if is_navy else ROW_BG_LIGHT
        row_box.line.color.rgb = RGBColor(56, 189, 248) if (is_navy and is_highlight) else (BORDER_SLATE if not is_navy else RGBColor(30, 41, 59))
        row_box.line.width = Pt(1)

        # Key text (left)
        tb_k_item = slide.shapes.add_textbox(left + Inches(0.1), Inches(cur_y + 0.05), Inches(2.2), Inches(0.32))
        tf_ki = tb_k_item.text_frame
        tf_ki.word_wrap = True
        tf_ki.margin_left = tf_ki.margin_right = tf_ki.margin_top = tf_ki.margin_bottom = 0
        p_ki = tf_ki.paragraphs[0]
        p_ki.text = key
        p_ki.font.name = "Arial"
        p_ki.font.size = Pt(9.5)
        p_ki.font.bold = True
        p_ki.font.color.rgb = TEXT_WHITE if is_navy else TEXT_NAVY

        # Value text (right)
        tb_v_item = slide.shapes.add_textbox(left + Inches(2.2), Inches(cur_y + 0.05), Inches(1.68), Inches(0.32))
        tf_vi = tb_v_item.text_frame
        tf_vi.word_wrap = True
        tf_vi.margin_left = tf_vi.margin_right = tf_vi.margin_top = tf_vi.margin_bottom = 0
        p_vi = tf_vi.paragraphs[0]
        p_vi.alignment = PP_ALIGN.RIGHT
        p_vi.text = val
        p_vi.font.name = "Arial"
        p_vi.font.size = Pt(9.5)
        p_vi.font.bold = True
        p_vi.font.color.rgb = (RGBColor(52, 211, 153) if is_highlight else RGBColor(226, 232, 240)) if is_navy else (ACCENT_EMERALD if is_highlight else TEXT_PROSE)

        cur_y += 0.48

    # 5. Executive Summary Box (Bottom)
    sum_box = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(5.42), width, Inches(1.35))
    sum_box.fill.solid()
    sum_box.fill.fore_color.rgb = RGBColor(25, 42, 102) if is_navy else RGBColor(230, 247, 239)
    sum_box.line.color.rgb = RGBColor(56, 189, 248) if is_navy else RGBColor(13, 130, 83)
    sum_box.line.width = Pt(1)

    tb_s = slide.shapes.add_textbox(left + Inches(0.12), Inches(5.48), width - Inches(0.24), Inches(1.22))
    tf_s = tb_s.text_frame
    tf_s.word_wrap = True
    tf_s.margin_left = tf_s.margin_right = tf_s.margin_top = tf_s.margin_bottom = 0
    p_s = tf_s.paragraphs[0]
    p_s.text = summary_text
    p_s.font.name = "Arial"
    p_s.font.size = Pt(9)
    p_s.font.color.rgb = RGBColor(226, 232, 240) if is_navy else RGBColor(6, 95, 70)

def main():
    print("Generating Native PowerPoint Presentation (16:9 Master Deck)...")
    prepare_chart_images()

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    def set_slide_background(slide):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = BG_CANVAS

    # -------------------------------------------------------------
    # SLIDE 01: TEORI 1 - CAPITAL BUDGETING UNDER UNCERTAINTY
    # -------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)
    add_header(s1, "BAGIAN 1 · LANDASAN TEORETIS PENGANGGARAN MODAL DINAMIS", 
               "Integrasi Ekonometrika Stokastik Membuktikan Probabilitas Keberhasilan Finansial 73,8% Berdasarkan Model Ketidakpastian Pindyck",
               "Manajemen Keuangan · Evaluasi Penganggaran Modal dalam Ketidakpastian")
    add_footer(s1, 1)
    add_exhibit_card(s1)
    
    # Left exhibit header
    tb = s1.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT GAMBAR 1 · SIMULASI STOKASTIK BAB II — 16.384 Lintasan Quasi-Monte Carlo"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Kurva S-Curve Distribusi Kumulatif Kelayakan Finansial Proyek"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Insert cropped S-Curve chart
    chart_p1 = os.path.join(PREVIEWS_DIR, "chart_crop_01.png")
    if os.path.exists(chart_p1):
        s1.shapes.add_picture(chart_p1, Inches(0.8), Inches(2.1), width=Inches(7.2))

    # Bottom strip: Thermodynamic reconciliation
    strip1 = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.75), Inches(7.2), Inches(0.95))
    strip1.fill.solid()
    strip1.fill.fore_color.rgb = ROW_BG_LIGHT
    strip1.line.color.rgb = BORDER_SLATE
    
    tb_st1 = s1.shapes.add_textbox(Inches(0.95), Inches(5.82), Inches(6.9), Inches(0.8))
    tf_st1 = tb_st1.text_frame
    tf_st1.word_wrap = True
    p_st = tf_st1.paragraphs[0]
    p_st.text = "REKONSILIASI BATAS FISIK TERMODINAMIKA OUTPUT 1.050 GWh (Hukum I dan II Termodinamika)"
    p_st.font.name = "Arial"
    p_st.font.size = Pt(9.5)
    p_st.font.bold = True
    p_st.font.color.rgb = TEXT_NAVY
    p_st2 = tf_st1.add_paragraph()
    p_st2.text = "• Asumsi Statis 60 MW — CF 199,77% (Anomali Fisika Mustahil)\n• Batas Maksimal Teoretis — CF 100,00% (Batas Fisika Mutlak)\n• Masterplan Efektif 130 MW — CF 92,20% (Ideal Baseload Geotermal)"
    p_st2.font.name = "Arial"
    p_st2.font.size = Pt(9)
    p_st2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s1, is_navy=False)
    add_panel_content(
        s1,
        kicker="INFERENSI EKONOMETRIKA STOKASTIK",
        title="Kerangka Ketidakpastian Pindyck (1991)",
        hero_val="73,8%",
        hero_label="Probabilitas Kelayakan Finansial P(NPV > 0)",
        kv_list=[
            ("Scrambled Sobol QMC (N = 16.384)", "69,4x Lebih Presisi dari PRNG", True),
            ("Student-t Copula (df = 4)", "VaR 95% Terlindungi -USD 71,00M", False),
            ("Bayesian MCMC Enthalpy Decline", "Laju Deplesi 1,075% (BF10 18,45)", False),
            ("Uji Stres Standalone 60 MW Murni", "NPV +USD 42,18M · IRR 12,85%", True),
        ],
        summary_text="Rangkuman Eksekutif — Model linier deterministik mengabaikan ketidakpastian geologis. Melalui simulasi stokastik Sobol berdiskrepansi rendah, peluang kelayakan proyek melonjak dari 4,8% menjadi 73,8% saat didukung struktur utang lunak 4,50%, memvalidasi kelayakan proyek di bawah ketidakpastian.",
        is_navy=False
    )

    # -------------------------------------------------------------
    # SLIDE 02: TEORI 2 - REAL OPTIONS VALUATION THEORY
    # -------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_background(s2)
    add_header(s2, "BAGIAN 1 · LANDASAN TEORETIS VALUASI OPSI RIIL",
               "Fleksibilitas Manajerial Opsi Ekspansi Tahap 2 Bernilai USD 194,22 Juta Mentransformasi Kelayakan Proyek Menjadi Expanded NPV Positif",
               "Manajemen Keuangan · Teori Opsi Riil & Pengambilan Keputusan Bertahap")
    add_footer(s2, 2)
    add_exhibit_card(s2)

    # Left exhibit header
    tb = s2.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT GAMBAR 2 · REAL OPTIONS VALUATION BRIDGE — Framework Dixit & Pindyck (1994)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Jembatan Nilai Strategis dari Defisit Statis Menuju Expanded NPV"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Insert cropped Waterfall chart
    chart_p2 = os.path.join(PREVIEWS_DIR, "chart_crop_02.png")
    if os.path.exists(chart_p2):
        s2.shapes.add_picture(chart_p2, Inches(0.8), Inches(2.1), width=Inches(7.2))

    # Bottom strip: BSM parameters
    strip2 = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.85), Inches(7.2), Inches(0.85))
    strip2.fill.solid()
    strip2.fill.fore_color.rgb = ROW_BG_LIGHT
    strip2.line.color.rgb = BORDER_SLATE
    
    tb_st2 = s2.shapes.add_textbox(Inches(0.95), Inches(5.92), Inches(6.9), Inches(0.7))
    tf_st2 = tb_st2.text_frame
    tf_st2.word_wrap = True
    p_st = tf_st2.paragraphs[0]
    p_st.text = "PARAMETER VALUASI OPSI RIIL EKSPANSI TAHAP 2 (+70 MW)"
    p_st.font.name = "Arial"
    p_st.font.size = Pt(9.5)
    p_st.font.bold = True
    p_st.font.color.rgb = TEXT_NAVY
    p_st2 = tf_st2.add_paragraph()
    p_st2.text = "Underlying S0 USD 450,00M · Strike X USD 380,00M · Volatilitas σ 25,00% · Tenor T 5,00 Thn · Suku Bunga Bebas Risiko r 6,25% (UST + 200bps)"
    p_st2.font.name = "Arial"
    p_st2.font.size = Pt(9)
    p_st2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s2, is_navy=True)
    add_panel_content(
        s2,
        kicker="VALUASI OPSI AMERIKA DINAMIS",
        title="Model LSMC Longstaff & Schwartz (2001)",
        hero_val="USD 194,22M",
        hero_label="Nilai Fleksibilitas Opsi Amerika (LSMC)",
        kv_list=[
            ("Opsi Beli Eropa (Formula BSM)", "USD 192,79 Juta", False),
            ("Premi Eksekusi Dini (Early Exercise)", "+USD 1,43 Juta", True),
            ("Opsi Penundaan / Abandonment Gate 1", "USD 54,76 Juta", False),
            ("Sensitivitas Suku Bunga Bebas Risiko", "r 4,25% → USD 172,70M", True),
        ],
        summary_text="Rangkuman Eksekutif — Penilaian DCF statis mengabaikan hak manajerial untuk menyesuaikan kapasitas. Menggunakan model Black-Scholes dan regresi polinomial ortogonal Laguerre LSMC, hak ekspansi Tahap 2 bernilai USD 194,22 Juta, membalikkan kerugian statis menjadi Strategic Expanded NPV surplus USD 168,80 Juta (BSM) hingga USD 170,23 Juta (LSMC).",
        is_navy=True
    )

    # -------------------------------------------------------------
    # SLIDE 03: TEORI 3 - STRUKTUR MODAL & REGULASI NASIONAL
    # -------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_background(s3)
    add_header(s3, "BAGIAN 1 · LANDASAN TEORETIS STRUKTUR MODAL & WACC",
               "Rekonstruksi WACC 7,10% Ditopang Utang Hijau Lunak 4,50% Serta Empat Pilar Regulasi Energi Nasional",
               "Manajemen Keuangan · Struktur Modal Optimal & Pembiayaan Proyek Hijau")
    add_footer(s3, 3)
    add_exhibit_card(s3)

    # Exhibit content
    tb = s3.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT MATRIKS TEORI · STRUKTUR MODAL & REGULASI NASIONAL — Berk & DeMarzo (2020) · Ross et al. (2022)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Mekanisme Rekonstruksi WACC Non-Recourse SPV dan Landasan Hukum"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Formula Box
    f_box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.15), Inches(7.2), Inches(1.15))
    f_box.fill.solid()
    f_box.fill.fore_color.rgb = ROW_BG_LIGHT
    f_box.line.color.rgb = BORDER_SLATE
    
    tb_fb = s3.shapes.add_textbox(Inches(0.95), Inches(2.22), Inches(6.9), Inches(1.0))
    tf_fb = tb_fb.text_frame
    tf_fb.word_wrap = True
    p = tf_fb.paragraphs[0]
    p.text = "FORMULA REKONSTRUKSI WACC PEMBIAYAAN PROYEK NON-RECOURSE"
    p.font.name = "Arial"
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_fb.add_paragraph()
    p2.text = "WACC = (0,40 × 11,00%) + (0,60 × 4,50% × (1 - 0)) = 4,40% + 2,70% = 7,10%"
    p2.font.name = "Arial"
    p2.font.size = Pt(12)
    p2.font.bold = True
    p2.font.color.rgb = ACCENT_CYAN
    p3 = tf_fb.add_paragraph()
    p3.text = "Saat Tax Holiday PPh Badan 0% berlaku (t = 0), pelindung pajak utang (tax shield) bernilai nihil. Efisiensi WACC dari 10,20% ke 7,10% murni ditopang oleh pinjaman sindikasi hijau multilateral (JETP/ETM)."
    p3.font.name = "Arial"
    p3.font.size = Pt(9)
    p3.font.color.rgb = TEXT_MUTED

    # 4 Regulatory Cards (2x2 Grid)
    cards_data = [
        ("1. UU No. 21 Tahun 2014", "Mendeklasifikasi panas bumi dari sektor pertambangan, mengizinkan eksplorasi di kawasan hutan konservasi dengan kepastian hukum izin pemanfaatan 30 tahun.", ACCENT_CYAN),
        ("2. PMK 130/2020 jo. PMK 69/2024", "Pembebasan PPh Badan 100% untuk industri pionir EBT (Tier 10 tahun capex mandiri Rp 5T s.d. 15T; Tier 20 tahun skenario klaster regional EBT > Rp 30T).", ACCENT_EMERALD),
        ("3. Perpres No. 112 Tahun 2022", "Penetapan tarif batas atas (ceiling tariff) pembangkit geotermal USD 0,094/kWh berdenominasi valas serta jaminan penjaminan kelayakan finansial PT PII.", ACCENT_AMBER),
        ("4. PSAK 216 / 223 / 236 & POJK 14", "Standardisasi larangan depresiasi aset CIP, kapitalisasi bunga masa konstruksi (IDC), metodologi uji impairment FVLCD vs VIU, dan legalitas kredit karbon SPE-GRK.", CARD_NAVY),
    ]
    
    positions = [
        (Inches(0.8), Inches(3.42)),
        (Inches(4.45), Inches(3.42)),
        (Inches(0.8), Inches(4.55)),
        (Inches(4.45), Inches(4.55)),
    ]
    
    for idx, (title_c, desc_c, col_c) in enumerate(cards_data):
        cx, cy = positions[idx]
        c_box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, Inches(3.55), Inches(1.05))
        c_box.fill.solid()
        c_box.fill.fore_color.rgb = CARD_BG
        c_box.line.color.rgb = col_c
        c_box.line.width = Pt(1.5)

        tb_c = s3.shapes.add_textbox(cx + Inches(0.1), cy + Inches(0.08), Inches(3.35), Inches(0.9))
        tf_c = tb_c.text_frame
        tf_c.word_wrap = True
        p_c1 = tf_c.paragraphs[0]
        p_c1.text = title_c
        p_c1.font.name = "Arial"
        p_c1.font.size = Pt(9.5)
        p_c1.font.bold = True
        p_c1.font.color.rgb = col_c
        p_c2 = tf_c.add_paragraph()
        p_c2.text = desc_c
        p_c2.font.name = "Arial"
        p_c2.font.size = Pt(8.5)
        p_c2.font.color.rgb = TEXT_PROSE

    # Strategic Insight Box
    si_box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.72), Inches(7.2), Inches(0.98))
    si_box.fill.solid()
    si_box.fill.fore_color.rgb = ROW_BG_LIGHT
    si_box.line.color.rgb = BORDER_SLATE
    
    tb_si = s3.shapes.add_textbox(Inches(0.95), Inches(5.78), Inches(6.9), Inches(0.85))
    tf_si = tb_si.text_frame
    tf_si.word_wrap = True
    p = tf_si.paragraphs[0]
    p.text = "SINERGI STRUKTUR FINANSIAL & REGULASI"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_si.add_paragraph()
    p2.text = "Kombinasi pinjaman sindikasi hijau multilateral (JETP/ETM kupon 4,50%) dengan fasilitas Tax Holiday 20 tahun memangkas WACC riil ke 7,10%, mempertahankan bantalan kenaikan suku bunga hingga 235 bps di atas titik impas kelayakan proyek."
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s3, is_navy=False)
    add_panel_content(
        s3,
        kicker="STRUKTUR MODAL OPTIMAL",
        title="Parameter CAPM & Persamaan Hamada",
        hero_val="βL 1,164",
        hero_label="Re-Levered Beta Ekuitas Proyek (dari βU 0,465)",
        kv_list=[
            ("Unlevered Beta Industri (Damodaran)", "βU = 0,465", False),
            ("Persamaan Hamada βL = βU[1+(1-t)(D/E)]", "βL = 1,164 (D/E = 1,50)", True),
            ("Biaya Ekuitas Ke = Rf + βL(ERP)", "Ke = 11,00% (Rf 4,25% + ERP 5,80%)", False),
            ("Bauran Utang Lunak Sindikasi Hijau", "60,00% (Kupon Bunga Kd 4,50%)", False),
            ("Full-Cycle Break-Even WACC", "9,45% (Bantalan +235 bps)", True),
        ],
        summary_text="Rangkuman Eksekutif — Melalui penyesuaian beta terregulasi dan pembiayaan non-recourse berbunga lunak 4,50%, WACC proyek turun signifikan ke 7,10%. Tanpa bergantung pada tax shield yang nihil di masa Tax Holiday, proyek tetap membukukan toleransi kenaikan suku bunga hingga batas impas 9,45%.",
        is_navy=False
    )

    # -------------------------------------------------------------
    # SLIDE 04: TEORI 4 - MARKET MICROSTRUCTURE & FINITE GGM
    # -------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_background(s4)
    add_header(s4, "BAGIAN 1 · LANDASAN TEORETIS MIKROSTRUKTUR PASAR & DIVIDEN",
               "Kelangkaan Free Float 3,01% Menjelaskan Disparitas Multiples Pasar Sementara Kebijakan Dividen Residual Menjaga Likuiditas",
               "Manajemen Keuangan · Mikrostruktur Pasar Modal & Kebijakan Dividen")
    add_footer(s4, 4)
    add_exhibit_card(s4)

    # Exhibit content
    tb = s4.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT DERIVASI TEORITIS · AMIHUD ILLIQUIDITY & FINITE GGM — Amihud (2002) · Bhattacharya (1979) · Gordon (1959)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Dinamika Pasar Terkunci dan Derivasi Model Anuitas Dividen Terhingga"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Free Float Bar
    ff_bg = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.15), Inches(7.2), Inches(0.35))
    ff_bg.fill.solid()
    ff_bg.fill.fore_color.rgb = CARD_NAVY
    ff_bg.line.fill.background()
    
    ff_cyan = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(7.78), Inches(2.15), Inches(0.22), Inches(0.35))
    ff_cyan.fill.solid()
    ff_cyan.fill.fore_color.rgb = ACCENT_CYAN
    ff_cyan.line.fill.background()

    tb_ff = s4.shapes.add_textbox(Inches(0.8), Inches(2.55), Inches(7.2), Inches(0.3))
    tf_ff = tb_ff.text_frame
    tf_ff.word_wrap = True
    p = tf_ff.paragraphs[0]
    p.text = "Sponsor Terkunci (96,99% — 129,76 Miliar Lembar)                                              Free Float Publik (3,01% — 4,03 Miliar Lembar)"
    p.font.name = "Arial"
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_PROSE

    # Formula Box 1: Amihud
    f1_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(2.9), Inches(7.2), Inches(1.1))
    f1_box.fill.solid()
    f1_box.fill.fore_color.rgb = ROW_BG_LIGHT
    f1_box.line.color.rgb = BORDER_SLATE
    
    tb_f1 = s4.shapes.add_textbox(Inches(0.95), Inches(2.96), Inches(6.9), Inches(0.98))
    tf_f1 = tb_f1.text_frame
    tf_f1.word_wrap = True
    p = tf_f1.paragraphs[0]
    p.text = "1. RASIO KETIDAKLIKUIDITAS AMIHUD (AMIHUD ILLIQUIDITY RATIO)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_f1.add_paragraph()
    p2.text = "ILLIQ_t = |R_t| / (P_t × Volume_t) → Transaksi Rp 50M–100M memicu dampak harga 5%–10%"
    p2.font.name = "Arial"
    p2.font.size = Pt(11)
    p2.font.bold = True
    p2.font.color.rgb = ACCENT_NAVY
    p3 = tf_f1.add_paragraph()
    p3.text = "Tingginya kelipatan valuasi P/E 360x dan EV/EBITDA 110,5x mencerminkan cornered market di mana permintaan institusional ESG membentur pasokan publik yang sangat tipis."
    p3.font.name = "Arial"
    p3.font.size = Pt(8.5)
    p3.font.color.rgb = TEXT_MUTED

    # Formula Box 2: Finite GGM
    f2_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.1), Inches(7.2), Inches(1.1))
    f2_box.fill.solid()
    f2_box.fill.fore_color.rgb = ROW_BG_LIGHT
    f2_box.line.color.rgb = BORDER_SLATE
    
    tb_f2 = s4.shapes.add_textbox(Inches(0.95), Inches(4.16), Inches(6.9), Inches(0.98))
    tf_f2 = tb_f2.text_frame
    tf_f2.word_wrap = True
    p = tf_f2.paragraphs[0]
    p.text = "2. PENURUNAN RUMUS MODEL DIVIDEN TERHINGGA 30 TAHUN (FINITE GGM)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_f2.add_paragraph()
    p2.text = "P0 = Σ [ Dt / (1+Ke)^t ] + [ TV30 / (1+Ke)^30 ] = USD 87,42M + USD 21,03M = USD 108,45M"
    p2.font.name = "Arial"
    p2.font.size = Pt(11)
    p2.font.bold = True
    p2.font.color.rgb = ACCENT_EMERALD
    p3 = tf_f2.add_paragraph()
    p3.text = "Nilai kapitalisasi ekuitas terhingga USD 108,45 Juta berselisih hanya 8,9% dari model abadi Gordon (USD 119,17 Juta), membuktikan keandalan model dividen di masa konsesi terbatas."
    p3.font.name = "Arial"
    p3.font.size = Pt(8.5)
    p3.font.color.rgb = TEXT_MUTED

    # Strategic Reconciliation Box
    f3_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.3), Inches(7.2), Inches(1.4))
    f3_box.fill.solid()
    f3_box.fill.fore_color.rgb = CARD_BG
    f3_box.line.color.rgb = BORDER_SLATE
    
    tb_f3 = s4.shapes.add_textbox(Inches(0.95), Inches(5.38), Inches(6.9), Inches(1.25))
    tf_f3 = tb_f3.text_frame
    tf_f3.word_wrap = True
    p = tf_f3.paragraphs[0]
    p.text = "3. REKONSILIASI VALUASI & KEBIJAKAN DIVIDEN RESIDUAL (BHATTACHARYA 1979)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_f3.add_paragraph()
    p2.text = "Teori pensinyalan Bhattacharya (1979) menegaskan menahan dividen selama fase konstruksi 2026–2030 bukan sinyal kelemahan, melainkan kebijakan kehati-hatian (managed residual dividend) untuk membiayai capex ekuitas USD 288M dan menjaga kovenan DSCR sindikasi bank."
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s4, is_navy=False)
    add_panel_content(
        s4,
        kicker="KEBIJAKAN DIVIDEN RESIDUAL",
        title="Teori Pensinyalan & Solvabilitas Konstruksi",
        hero_val="8,9%",
        hero_label="Deviasi Model Anuitas 30 Tahun vs Gordon Abadi",
        kv_list=[
            ("Model Gordon Growth Abadi (GGM)", "P2030 = USD 119,17M (PV 78,50M)", False),
            ("Model Anuitas Dividen 30 Tahun", "USD 108,45 Juta (Tervalidasi)", True),
            ("Teori Pensinyalan (Bhattacharya 1979)", "Menahan Dividen = Menjaga Solvabilitas", False),
            ("Managed Residual Policy", "Alokasi Utama EPC dan DSRA 6 Bulan", True),
        ],
        summary_text="Rangkuman Eksekutif — Memaksakan dividen saat konstruksi memicu risiko gagal bayar kredit perbankan. Berdasarkan teori pensinyalan Bhattacharya (1979), menahan dividen selama fase konstruksi melindungi solvabilitas proyek dan memvalidasi kapitalisasi ekuitas terhingga sebesar USD 108,45 Juta.",
        is_navy=False
    )

    # -------------------------------------------------------------
    # SLIDE 05: KASUS 1 (SOAL 1) - PROFIL AUDITAN BREN & SHARED CAPEX
    # -------------------------------------------------------------
    s5 = prs.slides.add_slide(blank_layout)
    set_slide_background(s5)
    add_header(s5, "BAGIAN 2 · STUDI KASUS SOAL 1 · STRATEGI INVESTASI & DE-RISKING",
               "Infrastruktur Bersama USD 180 Juta Memangkas Blended Capex Menjadi USD 8,46M/MW Ditopang Daya Dukung Kas Bebas BREN",
               "Studi Kasus BREN Hamiding · Evaluasi Efektivitas Belanja Modal & Portofolio EBT")
    add_footer(s5, 5)
    add_exhibit_card(s5)

    # Exhibit content
    tb = s5.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT TABEL 3.1 & 3.3 · KINERJA AUDITAN BREN & ALOKASI CAPEX — Laporan Keuangan Konsolidasian WTP"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Profil Keuangan Auditan FY 2023–2025 dan Dekomposisi Belanja Modal"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Native Table 3.1
    table_shape = s5.shapes.add_table(5, 4, Inches(0.8), Inches(2.15), Inches(7.2), Inches(2.1))
    t5 = table_shape.table
    t5.columns[0].width = Inches(2.7)
    t5.columns[1].width = Inches(1.5)
    t5.columns[2].width = Inches(1.5)
    t5.columns[3].width = Inches(1.5)

    headers5 = ["Indikator Keuangan Kunci", "FY 2023 Auditan", "FY 2024 Auditan", "FY 2025 Auditan"]
    for c_idx, h in enumerate(headers5):
        cell = t5.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = CARD_NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE

    rows5_data = [
        ("Pendapatan Konsolidasian", "USD 594,9M", "USD 596,8M", "USD 605,0M (+1,4%)"),
        ("EBITDA Konsolidasian (Margin)", "USD 501,9M (84,4%)", "USD 514,9M (86,3%)", "USD 518,0M (85,62%)"),
        ("Rasio Utang Bank / Ekuitas (DER)", "4,20x", "2,75x", "2,36x (Silabus Kasus)"),
        ("Rasio Cakupan Utang (DSCR Induk)", "2,24x", "2,15x", "2,20x (Sangat Kuat)"),
    ]
    for r_idx, row in enumerate(rows5_data):
        for c_idx, val in enumerate(row):
            cell = t5.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = ROW_BG_LIGHT if r_idx % 2 == 1 else CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(9)
            p.font.color.rgb = TEXT_NAVY if c_idx == 0 else (ACCENT_EMERALD if "Sangat Kuat" in val or "85,62%" in val else TEXT_PROSE)
            p.font.bold = True if c_idx == 0 or "Sangat Kuat" in val else False

    # Capex shared platform boxes
    sh_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.35), Inches(7.2), Inches(1.05))
    sh_box.fill.solid()
    sh_box.fill.fore_color.rgb = ROW_BG_LIGHT
    sh_box.line.color.rgb = BORDER_SLATE

    tb_sh = s5.shapes.add_textbox(Inches(0.95), Inches(4.42), Inches(6.9), Inches(0.9))
    tf_sh = tb_sh.text_frame
    tf_sh.word_wrap = True
    p = tf_sh.paragraphs[0]
    p.text = "ALOKASI FASILITAS BERSAMA MASTERPLAN 130 MW (Penghematan Belanja Modal 55%)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_sh.add_paragraph()
    p2.text = "• Tahap 1 Khusus 60 MW — USD 12,00M/MW (Menyerap infrastruktur bersama USD 180 Juta)\n• Tahap 2 Marjinal (+70 MW) — USD 5,43M/MW (Ekspansi marjinal sangat hemat)\n• Blended Penuh 130 MW — USD 8,46M/MW (Tolok ukur kompetitif internasional)"
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Strategic Insight Box
    si_box5 = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.5), Inches(7.2), Inches(1.2))
    si_box5.fill.solid()
    si_box5.fill.fore_color.rgb = CARD_BG
    si_box5.line.color.rgb = BORDER_SLATE
    
    tb_si5 = s5.shapes.add_textbox(Inches(0.95), Inches(5.56), Inches(6.9), Inches(1.05))
    tf_si5 = tb_si5.text_frame
    tf_si5.word_wrap = True
    p = tf_si5.paragraphs[0]
    p.text = "RASIONAL FASILITAS BERSAMA USD 180 JUTA"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_si5.add_paragraph()
    p2.text = "Seluruh belanja transmisi 150 kV 45 km, gardu induk, jalan akses, dan pembebasan lahan 1.500 Ha dibebankan penuh pada Tahap 1, sehingga Tahap 2 murni menikmati biaya marjinal ekspansi dan menghasilkan tingkat pengembalian investasi yang tinggi."
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s5, is_navy=False)
    add_panel_content(
        s5,
        kicker="KEPUTUSAN STRUKTUR PENDANAAN",
        title="Daya Dukung Arus Kas Bebas Induk",
        hero_val="USD 8,46M",
        hero_label="Blended Capex per MW Masterplan 130 MW",
        kv_list=[
            ("Surplus Kas Bebas Induk (Tabel 3.3)", "+USD 89,9M/th (USD 359,6M)", True),
            ("Porsi Ekuitas Hamiding 40%", "USD 288,00M (Didanai Mandiri)", False),
            ("Talangan Bunga Subordinasi IDC", "USD 52,49M (Kas Bebas Induk)", False),
            ("Beban Dilusi Saham (Skenario B)", "0,00% (Tanpa Rights Issue)", True),
        ],
        summary_text="Rangkuman Eksekutif — Capex Tahap 1 sebesar USD 720 Juta memuat infrastruktur bersama senilai USD 180 Juta yang memangkas biaya marjinal Tahap 2 ke USD 5,43M/MW. Dengan arus kas bebas induk USD 89,9 Juta per tahun, porsi ekuitas proyek dan IDC didanai mandiri 100% tanpa dilusi pemegang saham.",
        is_navy=False
    )

    # -------------------------------------------------------------
    # SLIDE 06: KASUS 2 (SOAL 2) - STANDAR AKUNTANSI & UJI IMPAIRMENT
    # -------------------------------------------------------------
    s6 = prs.slides.add_slide(blank_layout)
    set_slide_background(s6)
    add_header(s6, "BAGIAN 2 · STUDI KASUS SOAL 2 · STANDAR AKUNTANSI & PENILAIAN ASET",
               "Kepatuhan PSAK 216 Mengeliminasi Depresiasi 2026 Serta Menghasilkan Headroom Penurunan Nilai +USD 68,03 Juta",
               "Studi Kasus BREN Hamiding · Kepatuhan Akuntansi Pelaporan & Uji Penurunan Nilai")
    add_footer(s6, 6)
    add_exhibit_card(s6)

    # Exhibit content
    tb = s6.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT UJI PENURUNAN NILAI · PSAK 236 / IAS 36 — Subbab 4.2.3 Paragraf 18"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Komparasi Nilai Terpulihkan vs Nilai Tercatat Aset Konstruksi"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Insert cropped Impairment chart
    chart_p6 = os.path.join(PREVIEWS_DIR, "chart_crop_06.png")
    if os.path.exists(chart_p6):
        s6.shapes.add_picture(chart_p6, Inches(0.8), Inches(2.1), width=Inches(7.2))

    # Bottom strip: Stress test
    strip6 = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.85), Inches(7.2), Inches(0.85))
    strip6.fill.solid()
    strip6.fill.fore_color.rgb = ROW_BG_LIGHT
    strip6.line.color.rgb = BORDER_SLATE
    
    tb_st6 = s6.shapes.add_textbox(Inches(0.95), Inches(5.92), Inches(6.9), Inches(0.7))
    tf_st6 = tb_st6.text_frame
    tf_st6.word_wrap = True
    p_st = tf_st6.paragraphs[0]
    p_st.text = "UJI STRES DEPLESI ENTALPI 2,5% PER TAHUN (Skenario Pesimistis)"
    p_st.font.name = "Arial"
    p_st.font.size = Pt(9.5)
    p_st.font.bold = True
    p_st.font.color.rgb = TEXT_NAVY
    p_st2 = tf_st6.add_paragraph()
    p_st2.text = "Nilai Terpulihkan USD 742,15M menghasilkan bantalan aman +USD 22,15M di atas nilai tercatat, menegaskan tidak terdapat rugi penurunan nilai aset dalam seluruh kondisi."
    p_st2.font.name = "Arial"
    p_st2.font.size = Pt(9)
    p_st2.font.color.rgb = ACCENT_EMERALD

    # Right panel
    add_panel_card(s6, is_navy=True)
    add_panel_content(
        s6,
        kicker="KEPATUHAN STANDAR AKUNTANSI",
        title="Penegakan PSAK 216 & PSAK 223",
        hero_val="USD 0,00",
        hero_label="Beban Depresiasi Sah Tahun 2026 (PSAK 216 Par. 55)",
        kv_list=[
            ("Nilai Buku Bersih (NBV) Akhir 2026", "USD 720,00M Utuh (vs 691,2M)", True),
            ("Lahan Konsesi 1.500 Ha (Par. 58)", "USD 110,00M (Non-Depreciable)", False),
            ("Akumulasi Bunga Konstruksi (IDC)", "USD 52,49M (Kapitalisasi ke Aset)", False),
            ("Carrying Amount saat COD 2030", "USD 772,49 Juta (Aset Lengkap)", False),
            ("Putusan Uji Penurunan Nilai", "Rugi Impairment NIHIL (USD 0)", True),
        ],
        summary_text="Rangkuman Eksekutif — Asumsi statis membebankan depresiasi prematur USD 28,8 Juta saat aset masih dibangun. Berdasarkan PSAK 216, depresiasi 2026 adalah nol dan nilai buku tercatat utuh USD 720 Juta. Uji penurunan nilai membuktikan aset memiliki bantalan pasar USD 68,03 Juta, sehingga rugi penurunan nilai mutlak nihil.",
        is_navy=True
    )

    # -------------------------------------------------------------
    # SLIDE 07: KASUS 3 (SOAL 3) - REKONSTRUKSI DCF 4 SKENARIO
    # -------------------------------------------------------------
    s7 = prs.slides.add_slide(blank_layout)
    set_slide_background(s7)
    add_header(s7, "BAGIAN 2 · STUDI KASUS SOAL 3 · ARBITRASE WACC & MODEL DCF",
               "Rekonstruksi DCF Membalikkan Defisit Silabus Menjadi Dynamic NPV +USD 87,89 Juta dan Equity IRR 14,39%",
               "Studi Kasus BREN Hamiding · Rekonstruksi Finansial Arus Kas Diskonto & Monetisasi Karbon")
    add_footer(s7, 7)
    add_exhibit_card(s7)

    # Exhibit content
    tb = s7.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT TABEL 4.3 & GAMBAR 4 · MATRIKS 4 SKENARIO DCF — Rekonstruksi Finansial Terverifikasi"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Perbandingan Empat Skenario Pemodelan Arus Kas Diskonto"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Native Table 4.3
    table_shape = s7.shapes.add_table(5, 4, Inches(0.8), Inches(2.15), Inches(7.2), Inches(2.1))
    t7 = table_shape.table
    t7.columns[0].width = Inches(2.7)
    t7.columns[1].width = Inches(1.2)
    t7.columns[2].width = Inches(1.65)
    t7.columns[3].width = Inches(1.65)

    headers7 = ["Model Evaluasi", "WACC", "Net Present Value", "Periode Pengembalian"]
    for c_idx, h in enumerate(headers7):
        cell = t7.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = CARD_NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE

    rows7_data = [
        ("Model A (Asumsi Kasus Statis)", "10,20%", "-USD 105,11M", "10,64 Thn (Simple)"),
        ("Model B (Realistis COD 2030)", "10,20%", "-USD 178,13M", "12,85 Thn"),
        ("Model C (Levered Project Finance)", "7,10%", "+USD 9,50M", "8,33 / 8,88 Thn"),
        ("Model D (Komprehensif Tim Penyaji)", "7,10%", "+USD 87,89M (IRR 14,39%)", "7,20 Thn (Equity)"),
    ]
    for r_idx, row in enumerate(rows7_data):
        for c_idx, val in enumerate(row):
            cell = t7.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = ROW_BG_LIGHT if r_idx % 2 == 1 else CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(9)
            p.font.color.rgb = TEXT_NAVY if c_idx == 0 else (ACCENT_CRIMSON if "-" in val else (ACCENT_EMERALD if "+USD" in val else TEXT_PROSE))
            p.font.bold = True if c_idx == 0 or "+USD" in val else False

    # Tornado strip
    tor_box = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.35), Inches(7.2), Inches(1.15))
    tor_box.fill.solid()
    tor_box.fill.fore_color.rgb = ROW_BG_LIGHT
    tor_box.line.color.rgb = BORDER_SLATE

    tb_tor = s7.shapes.add_textbox(Inches(0.95), Inches(4.42), Inches(6.9), Inches(1.0))
    tf_tor = tb_tor.text_frame
    tf_tor.word_wrap = True
    p = tf_tor.paragraphs[0]
    p.text = "SENSITIVITAS TORNADO 6 PARAMETER KUNCI (Titik Impas WACC 9,45%)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_tor.add_paragraph()
    p2.text = "• Tarif Listrik PPA (±15%) — Dampak NPV ±USD 54,20M\n• Faktor Kapasitas CF (85% s.d. 95%) — Dampak NPV ±USD 38,10M\n• Biaya Modal WACC (6,10% s.d. 9,45%) — NPV Bertahan Positif s.d. 9,45%\n• Kredit Karbon SPE-GRK (USD 4,40/ton) — Injeksi Kas +USD 6,72M/th (Base NPV +USD 81,35M)"
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Strategic Insight Box
    si_box7 = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.6), Inches(7.2), Inches(1.1))
    si_box7.fill.solid()
    si_box7.fill.fore_color.rgb = CARD_BG
    si_box7.line.color.rgb = BORDER_SLATE
    
    tb_si7 = s7.shapes.add_textbox(Inches(0.95), Inches(5.66), Inches(6.9), Inches(0.95))
    tf_si7 = tb_si7.text_frame
    tf_si7.word_wrap = True
    p = tf_si7.paragraphs[0]
    p.text = "RESOLUSI ARBITRASE SILABUS"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_si7.add_paragraph()
    p2.text = "Model A dan B silabus membukukan defisit akibat WACC komersial 10,20% dan depresiasi prematur. Model D Tim Penyaji membuktikan kelayakan kokoh dengan WACC riil 7,10% dan Tax Holiday, memberikan bantalan suku bunga +235 bps hingga titik impas WACC 9,45%."
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s7, is_navy=False)
    add_panel_content(
        s7,
        kicker="KEPUTUSAN KELAYAKAN FINANSIAL",
        title="Model D Komprehensif",
        hero_val="+USD 87,89M",
        hero_label="Dynamic NPV (WACC 7,10% · Equity IRR 14,39%)",
        kv_list=[
            ("Tax Holiday 20 Thn (Skenario Klaster)", "NPV +USD 87,89M", True),
            ("Tax Holiday 10 Thn (Basis Mandiri)", "NPV +USD 61,80M", False),
            ("Kredit Karbon SPE-GRK IDXCarbon", "+USD 6,72M/th (Base +USD 81,35M)", False),
            ("Project IRR (Basis FCFF Tanpa Utang)", "12,85% (> WACC 7,10%)", True),
            ("Full-Cycle Break-Even WACC", "9,45% (Bantalan +235 bps)", False),
        ],
        summary_text="Rangkuman Eksekutif — Rekonstruksi DCF membuktikan proyek Hamiding sangat layak. Mengintegrasikan struktur utang hijau 60%, insentif Tax Holiday, dan kredit karbon, proyek menghasilkan Dynamic NPV surplus USD 87,89 Juta dan Equity IRR 14,39%, dengan bantalan aman WACC hingga 9,45%.",
        is_navy=False
    )

    # -------------------------------------------------------------
    # SLIDE 08: KASUS 4 (SOAL 4) - DEKONSTRUKSI MULTIPLES PASAR
    # -------------------------------------------------------------
    s8 = prs.slides.add_slide(blank_layout)
    set_slide_background(s8)
    add_header(s8, "BAGIAN 2 · STUDI KASUS SOAL 4 · DEKONSTRUKSI MULTIPLES PASAR",
               "Distorsi Likuiditas Menjelaskan Valuasi Saham Sementara Hamiding Menginjeksi Nilai Intrinsik Bersih +Rp 14,70/Saham",
               "Studi Kasus BREN Hamiding · Pendekatan Pasar, Multiples Komparatif & MVA Ekuitas")
    add_footer(s8, 8)
    add_exhibit_card(s8)

    # Exhibit content
    tb = s8.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT TABEL 4.4 & GAMBAR 5 · BENCHMARK PEERS & SOTP FLOOR — Kepatuhan Analisis Multiples Soal 4"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Perbandingan Kelipatan Valuasi Emiten Panas Bumi Global"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Native Table 4.4
    table_shape = s8.shapes.add_table(7, 4, Inches(0.8), Inches(2.15), Inches(7.2), Inches(2.2))
    t8 = table_shape.table
    t8.columns[0].width = Inches(2.7)
    t8.columns[1].width = Inches(1.5)
    t8.columns[2].width = Inches(1.5)
    t8.columns[3].width = Inches(1.5)

    headers8 = ["Emiten Panas Bumi", "P/E Ratio", "EV/EBITDA", "Free Float Publik"]
    for c_idx, h in enumerate(headers8):
        cell = t8.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = CARD_NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE

    rows8_data = [
        ("BREN (Silabus / ATH)", "360,0x", "44,0x", "3,01% (Squeeze)"),
        ("BREN (Normalisasi)", "88,4x", "34,2x", "3,01%"),
        ("PGEO (Pertamina Geothermal)", "18,5x", "9,8x", "10,05% (Likuid)"),
        ("ACEN Corporation (Filipina)", "28,4x", "14,2x", "21,30%"),
        ("Ormat Technologies (NYSE)", "43,2x", "16,4x", "98,50%"),
        ("Star Energy (Transaksi Jawa)", "~18,0x", "~8,8x", "USD 2,63M/MW"),
    ]
    for r_idx, row in enumerate(rows8_data):
        for c_idx, val in enumerate(row):
            cell = t8.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = ROW_BG_LIGHT if r_idx % 2 == 1 else CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(9)
            p.font.color.rgb = TEXT_NAVY if c_idx == 0 else (ACCENT_EMERALD if "PGEO" in row[0] or "Star Energy" in row[0] else TEXT_PROSE)
            p.font.bold = True if c_idx == 0 or "Star Energy" in row[0] else False

    # SOTP Price corridor box
    sotp_box = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.45), Inches(7.2), Inches(0.95))
    sotp_box.fill.solid()
    sotp_box.fill.fore_color.rgb = ROW_BG_LIGHT
    sotp_box.line.color.rgb = BORDER_SLATE

    tb_sotp = s8.shapes.add_textbox(Inches(0.95), Inches(4.52), Inches(6.9), Inches(0.8))
    tf_sotp = tb_sotp.text_frame
    tf_sotp.word_wrap = True
    p = tf_sotp.paragraphs[0]
    p.text = "KORIDOR VALUASI SOTP TERMINAL TRADINGVIEW (Titik POC Rp 2.158)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_sotp.add_paragraph()
    p2.text = "• Tier 1 Star Energy Jawa — Rp 515–750 (Biaya Penggantian Aset Riil)\n• Tier 2 SOTP Fundamental — Rp 1.800–2.450 (Konsensus Valuasi DCF & Titik POC Rp 2.158)\n• Harga ATH Spekulatif — Rp 12.100 (Anomali Kelangkaan Likuiditas Free Float)"
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Strategic Insight Box
    si_box8 = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.5), Inches(7.2), Inches(1.2))
    si_box8.fill.solid()
    si_box8.fill.fore_color.rgb = CARD_BG
    si_box8.line.color.rgb = BORDER_SLATE
    
    tb_si8 = s8.shapes.add_textbox(Inches(0.95), Inches(5.56), Inches(6.9), Inches(1.05))
    tf_si8 = tb_si8.text_frame
    tf_si8.word_wrap = True
    p = tf_si8.paragraphs[0]
    p.text = "DEKONSTRUKSI DISPARITAS PASAR"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_si8.add_paragraph()
    p2.text = "Kelipatan bursa ekstrem BREN (P/E 88x–360x) merupakan anomali struktural akibat kelangkaan pasokan saham publik (free float 3,01%), bukan cerminan nilai fundamental. Proyek Hamiding memberikan injeksi nilai ekuitas riil +USD 87,89 Juta (+Rp 14,70/lembar) yang memperkuat batas bawah fundamental SOTP."
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s8, is_navy=False)
    add_panel_content(
        s8,
        kicker="SINTESIS TIGA PERTANYAAN SOAL 4",
        title="Injeksi Nilai Fundamental",
        hero_val="+Rp 14,70",
        hero_label="Injeksi Nilai Intrinsik per Lembar Saham",
        kv_list=[
            ("Soal 4a (Overvalued vs Fundamental)", "Overvalued Float, Floor SOTP Kuat", False),
            ("Soal 4b (Injeksi Nilai Intrinsik)", "+Rp 10,84 s.d. +Rp 14,70/saham", True),
            ("Market Value Added (MVA Ekuitas)", "+81,38% (PV Ekuitas USD 522M)", True),
            ("Soal 4c (ESG Sentimen vs Riil)", "Manfaat Riil Bunga 4,50% & Karbon", False),
        ],
        summary_text="Rangkuman Eksekutif — Kelipatan bursa BREN berakar dari kelangkaan saham publik 3,01%, bukan gelembung aset yang rapuh. Dibandingkan transaksi historis Star Energy 8,8x EV/EBITDA, proyek Hamiding memberikan fondasi fundamental riil dengan menyuntikkan nilai intrinsik bersih hingga Rp 14,70 per saham dan menciptakan MVA ekuitas 81,38%.",
        is_navy=False
    )

    # -------------------------------------------------------------
    # SLIDE 09: KASUS 5 (SOAL 5) - KEBIJAKAN DIVIDEN & DSCR
    # -------------------------------------------------------------
    s9 = prs.slides.add_slide(blank_layout)
    set_slide_background(s9)
    add_header(s9, "BAGIAN 2 · STUDI KASUS SOAL 5 · KEBIJAKAN DIVIDEN & KOVENAN UTANG",
               "Kebijakan Dividen Residual Pasca-COD Melindungi Kovenan Utang dan Memvalidasi Kapitalisasi Ekuitas USD 119,17 Juta",
               "Studi Kasus BREN Hamiding · Kebijakan Dividen Korporasi & Rekonsiliasi Model Gordon")
    add_footer(s9, 9)
    add_exhibit_card(s9)

    # Exhibit content
    tb = s9.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT GAMBAR 6 & LAMPIRAN 3 · JADWAL KAS & DSCR — Kepatuhan Kovenan Sindikasi Bank"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Komparasi Tuntutan Dividen Silabus vs Realisasi Terkelola Tim Penyaji"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # Native Table 5
    table_shape = s9.shapes.add_table(5, 4, Inches(0.8), Inches(2.15), Inches(7.2), Inches(2.1))
    t9 = table_shape.table
    t9.columns[0].width = Inches(2.5)
    t9.columns[1].width = Inches(1.5)
    t9.columns[2].width = Inches(1.7)
    t9.columns[3].width = Inches(1.5)

    headers9 = ["Periode Waktu", "Tuntutan Silabus Soal 5a", "Realisasi Tim Penyaji", "Rasio DSCR Proyek"]
    for c_idx, h in enumerate(headers9):
        cell = t9.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = CARD_NAVY
        p = cell.text_frame.paragraphs[0]
        p.text = h
        p.font.name = "Arial"
        p.font.size = Pt(9.5)
        p.font.bold = True
        p.font.color.rgb = TEXT_WHITE

    rows9_data = [
        ("Tahun 2028 (Puncak Capex)", "USD 6,81 Juta", "USD 0,00 (Ditahan)", "Silabus 1,05x (Default)"),
        ("Tahun 2029 (Konstruksi Akhir)", "USD 7,15 Juta", "USD 0,00 (Ditahan)", "Masa Konstruksi"),
        ("Tahun 2030 (COD Q3 Komersial)", "USD 7,51 Juta", "USD 5,55M (Lock-Up DSRA)", "Grace Period Bank"),
        ("Tahun 2031 (Operasi Penuh Perdana)", "USD 7,88 Juta", "USD 12,70M (Cair Penuh)", "1,40x (Lolos Kovenan)"),
    ]
    for r_idx, row in enumerate(rows9_data):
        for c_idx, val in enumerate(row):
            cell = t9.cell(r_idx + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = ROW_BG_LIGHT if r_idx % 2 == 1 else CARD_BG
            p = cell.text_frame.paragraphs[0]
            p.text = val
            p.font.name = "Arial"
            p.font.size = Pt(9)
            p.font.color.rgb = TEXT_NAVY if c_idx == 0 else (ACCENT_CRIMSON if "Default" in val else (ACCENT_EMERALD if "Lolos" in val or "Cair" in val else TEXT_PROSE))
            p.font.bold = True if c_idx == 0 or "Lolos" in val else False

    # DSCR covenant strip
    dscr_box = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.35), Inches(7.2), Inches(1.05))
    dscr_box.fill.solid()
    dscr_box.fill.fore_color.rgb = ROW_BG_LIGHT
    dscr_box.line.color.rgb = BORDER_SLATE

    tb_dscr = s9.shapes.add_textbox(Inches(0.95), Inches(4.42), Inches(6.9), Inches(0.9))
    tf_dscr = tb_dscr.text_frame
    tf_dscr.word_wrap = True
    p = tf_dscr.paragraphs[0]
    p.text = "KETAHANAN KOVENAN UTANG SINDIKASI (Ambang Batas Minimum ≥ 1,30x)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_dscr.add_paragraph()
    p2.text = "• Proyek Thn 1 (2031) — 1,40x (Lolos Uji Kovenan Sindikasi Bank)\n• Proyek Stabil (2035) — 1,65x s.d. 2,44x (Sangat Kuat)\n• Konsolidasi BREN — 2,15x–2,20x · Saldo Kas Akhir USD 65,00M"
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Strategic Insight Box
    si_box9 = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.5), Inches(7.2), Inches(1.2))
    si_box9.fill.solid()
    si_box9.fill.fore_color.rgb = CARD_BG
    si_box9.line.color.rgb = BORDER_SLATE
    
    tb_si9 = s9.shapes.add_textbox(Inches(0.95), Inches(5.56), Inches(6.9), Inches(1.05))
    tf_si9 = tb_si9.text_frame
    tf_si9.word_wrap = True
    p = tf_si9.paragraphs[0]
    p.text = "RESOLUSI SOLVABILITAS DIVIDEN"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_si9.add_paragraph()
    p2.text = "Tuntutan dividen silabus sebesar USD 29,35 Juta selama masa konstruksi memicu kegagalan bayar utang (default) karena menekan DSCR ke 1,05x. Kebijakan dividen residual Tim Penyaji menahan dividen hingga COD 2030, menjaga saldo cadangan utang DSRA, dan mencairkan akumulasi kas USD 12,70 Juta di 2031 dengan DSCR aman 1,40x s.d. 1,65x."
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s9, is_navy=False)
    add_panel_content(
        s9,
        kicker="SOLVABILITAS & GORDON MODEL",
        title="Mekanisme Dividen Pasca-COD",
        hero_val="USD 12,70M",
        hero_label="Total Kas Dividen Cair Pasca-COD 2030–2031",
        kv_list=[
            ("Tuntutan Dividen Silabus 2028–2031", "USD 29,35M (Memicu Default)", False),
            ("Dividen Sah Masa Konstruksi", "USD 0,00 (Managed Residual)", True),
            ("Dividen Perdana 2031 + Rilis DSRA", "USD 12,70 Juta (Setelah Servis)", True),
            ("Valuasi GGM Terminal COD 2030", "P2030 = USD 119,17M (PV 78,50M)", False),
        ],
        summary_text="Rangkuman Eksekutif — Membayar dividen saat puncak konstruksi 2028 melanggar kovenan dan mengancam solvabilitas. Tim Penyaji menerapkan managed residual dividend policy — dividen ditahan selama konstruksi dan baru dicairkan pasca-COD tahun 2031 sebesar USD 12,70 Juta, mempertahankan DSCR di 1,65x dan memvalidasi GGM terhingga USD 108,45 Juta.",
        is_navy=False
    )

    # -------------------------------------------------------------
    # SLIDE 10: STRATEGIS - ROADMAP 24 TRIWULAN & KEPUTUSAN FINAL
    # -------------------------------------------------------------
    s10 = prs.slides.add_slide(blank_layout)
    set_slide_background(s10)
    setattr(s10, 'is_slide_10', True)
    add_header(s10, "BAGIAN 2 · SINTESIS STRATEGIS · ROADMAP EKSEKUSI & PUTUSAN AKHIR",
               "Roadmap 24 Triwulan Memandu Integrasi Bisnis Menuju Putusan Akhir Persetujuan Penuh Investasi BREN Hamiding",
               "Studi Kasus BREN Hamiding · Sintesis Rekomendasi Terapan & Putusan Eksekutif Akhir")
    add_footer(s10, 10)
    add_exhibit_card(s10)

    # Exhibit content
    tb = s10.shapes.add_textbox(Inches(0.8), Inches(1.48), Inches(7.2), Inches(0.5))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = "EXHIBIT ROADMAP 24 TRIWULAN · AKSI STRATEGIS 2026–2031 — Master Actionable Timeline"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = ACCENT_CYAN
    p2 = tf.add_paragraph()
    p2.text = "Arsitektur Eksekusi 4 Fase Strategis Menuju Operasi Komersial"
    p2.font.name = "Arial"
    p2.font.size = Pt(13)
    p2.font.bold = True
    p2.font.color.rgb = TEXT_NAVY

    # 4 Roadmap Phase Cards (2x2 Grid)
    phases_data = [
        ("FASE I (2026) — Delineasi & Fiskal", "Survei 3D MT, pemboran 3 sumur delineasi HMD-01..03, pengesahan Tax Holiday 20 th PMK 130/2020 jo. PMK 69/2024, dan pencatatan aset CIP utuh USD 720M.", ACCENT_CYAN),
        ("FASE II (2027) — FID & Sindikasi", "Persetujuan FID Gate 2 dewan komisaris, amandemen PPA Take-or-Pay 30 th, dan financial close pinjaman hijau sindikasi USD 432M kupon bunga 4,50%.", ACCENT_EMERALD),
        ("FASE III (2028–2030) — EPC & COD", "Konstruksi pondasi turbin 60 MW dan transmisi 150 kV 45 km, uji keandalan 72 jam, dan Commercial Operation Date resmi Q3 2030 (aliran kas perdana PLN).", ACCENT_AMBER),
        ("FASE IV (2031+) — Monetisasi & Opsi", "Monetisasi karbon SPE-GRK (+USD 6,7M/th), Green-Tariff smelter IWIP Halmahera (penangkal EU CBAM), dividen cair USD 12,70M, dan eksekusi opsi 130 MW.", CARD_NAVY),
    ]
    
    positions10 = [
        (Inches(0.8), Inches(2.15)),
        (Inches(4.45), Inches(2.15)),
        (Inches(0.8), Inches(3.28)),
        (Inches(4.45), Inches(3.28)),
    ]
    
    for idx, (title_p, desc_p, col_p) in enumerate(phases_data):
        cx, cy = positions10[idx]
        p_box = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cx, cy, Inches(3.55), Inches(1.05))
        p_box.fill.solid()
        p_box.fill.fore_color.rgb = CARD_BG
        p_box.line.color.rgb = col_p
        p_box.line.width = Pt(1.5)

        tb_p = s10.shapes.add_textbox(cx + Inches(0.1), cy + Inches(0.08), Inches(3.35), Inches(0.9))
        tf_p = tb_p.text_frame
        tf_p.word_wrap = True
        p_p1 = tf_p.paragraphs[0]
        p_p1.text = title_p
        p_p1.font.name = "Arial"
        p_p1.font.size = Pt(9.5)
        p_p1.font.bold = True
        p_p1.font.color.rgb = col_p
        p_p2 = tf_p.add_paragraph()
        p_p2.text = desc_p
        p_p2.font.name = "Arial"
        p_p2.font.size = Pt(8.5)
        p_p2.font.color.rgb = TEXT_PROSE

    # Decarbonization Strip
    dec_box = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(4.42), Inches(7.2), Inches(1.05))
    dec_box.fill.solid()
    dec_box.fill.fore_color.rgb = ROW_BG_LIGHT
    dec_box.line.color.rgb = BORDER_SLATE

    tb_dec = s10.shapes.add_textbox(Inches(0.95), Inches(4.48), Inches(6.9), Inches(0.9))
    tf_dec = tb_dec.text_frame
    tf_dec.word_wrap = True
    p = tf_dec.paragraphs[0]
    p.text = "DAMPAK HILIRISASI NIKEL HALMAHERA & TRANSISI ENERGI NASIONAL (Net Zero Emission 2060)"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_dec.add_paragraph()
    p2.text = "• Reduksi Emisi — 840k Ton CO2e/th (Pembangkitan EBT Bersih)\n• Penghematan Solar — 142M Liter/th (Substitusi PLTD Kawasan Industri)\n• Kepatuhan Ekspor — Penangkal Regulasi Bea Masuk Karbon Eropa (EU CBAM)"
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Strategic Integration Box
    si_box10 = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.55), Inches(7.2), Inches(1.15))
    si_box10.fill.solid()
    si_box10.fill.fore_color.rgb = CARD_BG
    si_box10.line.color.rgb = BORDER_SLATE
    
    tb_si10 = s10.shapes.add_textbox(Inches(0.95), Inches(5.61), Inches(6.9), Inches(1.0))
    tf_si10 = tb_si10.text_frame
    tf_si10.word_wrap = True
    p = tf_si10.paragraphs[0]
    p.text = "SINTESIS NILAI TAMBAH INDUSTRI"
    p.font.name = "Arial"
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = TEXT_NAVY
    p2 = tf_si10.add_paragraph()
    p2.text = "PLTP Hamiding bukan sekadar proyek ketenagalistrikan independen, melainkan jangkar transisi energi hijau bagi kawasan industri hilirisasi nikel Halmahera (IWIP). Penyediaan listrik EBT memangkas emisi 840k ton CO2e/th, menjamin premi ekspor nikel bebas bea karbon Eropa, dan memaksimalkan nilai ekuitas pemegang saham BREN."
    p2.font.name = "Arial"
    p2.font.size = Pt(8.5)
    p2.font.color.rgb = TEXT_PROSE

    # Right panel
    add_panel_card(s10, is_navy=True)
    add_panel_content(
        s10,
        kicker="PUTUSAN INVESTASI EKSEKUTIF",
        title="PROYEK DISETUJUI SECARA PENUH",
        hero_val="UNANIMOUS GO",
        hero_label="Putusan Mutlak Paripurna Direksi & Dewan Komisaris",
        kv_list=[
            ("1. Finansial Teruji", "Dynamic NPV +USD 87,89M (IRR 14%)", True),
            ("2. Akuntansi Patuh", "Depresiasi CIP $0 · Headroom +$68M", False),
            ("3. Opsi Riil Bernilai", "Fleksibilitas Opsi USD 194,22M", True),
            ("4. Nilai Intrinsik Riil", "Suntikan Fundamental +Rp 14,70/Lembar", False),
            ("5. Solvabilitas Terkunci", "DSCR 1,65x & Ekuitas Kas Mandiri", True),
        ],
        summary_text="Rangkuman Eksekutif — Proyek PLTP Hamiding 60 MW terbukti sangat layak dan memenuhi seluruh pilar kelayakan investasi profesional. Didukung kontrak PPA 30 tahun, insentif fiskal, dan dekarbonisasi industri Halmahera, Tim Penyaji merekomendasikan keputusan paripurna — Proyek disetujui penuh (Unanimous GO).",
        is_navy=True
    )

    # -------------------------------------------------------------
    # STRICT VERIFICATION & INVARIANTS CHECK
    # -------------------------------------------------------------
    prs.save(OUTPUT_PPTX)
    print(f"Master PowerPoint Deck saved: {OUTPUT_PPTX}")
    print(f"File size: {os.path.getsize(OUTPUT_PPTX):,} bytes")

    # Audit text inside pptx for colons, forbidden terms, slide count
    print("\nAuditing PowerPoint Deck for Invariants...")
    prs_check = Presentation(OUTPUT_PPTX)
    print(f"Slide count: {len(prs_check.slides)} (Expected: 10)")
    assert len(prs_check.slides) == 10, "Slide count must be exactly 10!"

    colon_violations = []
    forbidden_terms = ["Lanjutan", "Kelompok", "Wisudanto", "Nafia", "NIM", "Dosen", "Mahasiswa", "Cover", "Tanya Jawab"]
    forbidden_violations = {term: [] for term in forbidden_terms}

    for s_idx, slide in enumerate(prs_check.slides):
        for shape in slide.shapes:
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    txt = p.text.strip()
                    if ":" in txt:
                        colon_violations.append((s_idx + 1, txt))
                    for term in forbidden_terms:
                        if re.search(r'\b' + re.escape(term) + r'\b', txt, re.IGNORECASE):
                            forbidden_violations[term].append((s_idx + 1, txt))
            if shape.has_table:
                for row in shape.table.rows:
                    for cell in row.cells:
                        txt = cell.text.strip()
                        if ":" in txt:
                            colon_violations.append((s_idx + 1, txt))
                        for term in forbidden_terms:
                            if re.search(r'\b' + re.escape(term) + r'\b', txt, re.IGNORECASE):
                                forbidden_violations[term].append((s_idx + 1, txt))

    if colon_violations:
        print(f"FAILED: Found {len(colon_violations)} colon violations in PPTX!")
        for idx, t in colon_violations:
            print(f"  Slide {idx}: {t}")
        sys.exit(1)
    else:
        print("SUCCESS: Exactly 0 colons in PowerPoint deck!")

    for term, viols in forbidden_violations.items():
        if viols:
            print(f"FAILED: Found {len(viols)} occurrences of forbidden term '{term}'!")
            for idx, t in viols:
                print(f"  Slide {idx}: {t}")
            sys.exit(1)
        else:
            print(f"SUCCESS: 0 occurrences of forbidden term '{term}'!")

    print("\nALL INVARIANTS 100% VERIFIED AND PASSING!")

if __name__ == "__main__":
    main()
