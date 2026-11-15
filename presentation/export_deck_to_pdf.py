import os
import sys
from playwright.sync_api import sync_playwright
import pypdf

HTML_PATH = os.path.abspath("e:/mankeu/TUGAS4/presentation/index.html")
PREVIEWS_DIR = os.path.abspath("e:/mankeu/TUGAS4/presentation/previews")
PDF_PATH = os.path.abspath("e:/mankeu/TUGAS4/presentation/BREN_Hamiding_10_Slides_Master_Presentation.pdf")

os.makedirs(PREVIEWS_DIR, exist_ok=True)

def main():
    print(f"Loading HTML Deck from: {HTML_PATH}")
    file_url = f"file:///{HTML_PATH.replace(os.sep, '/')}"
    
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Create page with exact 1920x1080 viewport and 2.0 device scale factor for crisp rendering
        context = browser.new_context(
            viewport={"width": 1920, "height": 1080},
            device_scale_factor=1.0
        )
        page = context.new_page()
        
        # Navigate to the HTML page and wait for fonts/network idle
        print(f"Navigating to {file_url}...")
        page.goto(file_url, wait_until="networkidle")
        page.wait_for_timeout(1000)
        
        # 1. Capture Slide Previews (10 Slides)
        print("\nCapturing high-resolution PNG slide previews (1920x1080)...")
        # Hide the floating control bar during screenshot capture
        page.evaluate("document.getElementById('deck-controls').style.display = 'none';")
        
        for slide_idx in range(10):
            slide_num = slide_idx + 1
            print(f"  Capturing Slide {slide_num:02d} / 10...")
            page.evaluate(f"goToSlide({slide_idx});")
            page.wait_for_timeout(400)
            
            preview_file = os.path.join(PREVIEWS_DIR, f"slide_{slide_num:02d}.png")
            # Capture the stage container directly
            stage_element = page.query_selector("#stage-container")
            if stage_element:
                stage_element.screenshot(path=preview_file)
            else:
                page.screenshot(path=preview_file)
            print(f"    Saved: {preview_file} ({os.path.getsize(preview_file):,} bytes)")
        
        # 2. Export Master Vector PDF (Print Mode)
        print("\nExporting Master Vector PDF (10 Pages, 1920x1080)...")
        page.emulate_media(media="print")
        page.wait_for_timeout(500)
        
        page.pdf(
            path=PDF_PATH,
            width="1920px",
            height="1080px",
            print_background=True,
            margin={"top": "0px", "right": "0px", "bottom": "0px", "left": "0px"},
            prefer_css_page_size=True
        )
        print(f"Vector PDF generated: {PDF_PATH} ({os.path.getsize(PDF_PATH):,} bytes)")
        
        browser.close()

    # 3. Verify PDF Page Count
    reader = pypdf.PdfReader(PDF_PATH)
    page_count = len(reader.pages)
    print(f"\nVerification: Exported PDF has {page_count} pages.")
    if page_count != 10:
        print(f"ERROR: Expected exactly 10 pages, got {page_count}!")
        sys.exit(1)
    else:
        print("SUCCESS: Exactly 10 pages verified in Master PDF!")

if __name__ == "__main__":
    main()
