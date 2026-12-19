"""Optional local Chromium smoke test (requires Playwright & installed browser).
Not an actual Blogger theme, and not a substitute for visual review.
"""
import argparse
import subprocess
import sys
import tempfile
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser()
ap.add_argument("episode")
ap.add_argument("--chromium",help="Path to an installed Chromium executable")
args=ap.parse_args()
with tempfile.TemporaryDirectory() as d:
    path=Path(d)/"preview.html"
    subprocess.run([sys.executable,str(ROOT/"scripts/preview_article.py"),args.episode,"--output",str(path)],check=True)
    with sync_playwright() as p:
        browser=p.chromium.launch(executable_path=args.chromium,headless=True)
        for width in (320,600,1024):
            page=browser.new_page(viewport={"width":width,"height":900})
            # The managed browser blocks file:// URLs. Feed the generated local
            # preview directly to Chromium instead.
            page.set_content(path.read_text(encoding="utf-8"))
            result=page.evaluate("""() => ({
                viewport: innerWidth, document: document.documentElement.scrollWidth,
                content: [...document.querySelectorAll('.dialogue-message, .togaf-figure')]
                  .map(x => ({client:x.clientWidth, scroll:x.scrollWidth})),
                tables: [...document.querySelectorAll('.table-scroll')]
                  .map(x => ({client:x.clientWidth, scroll:x.scrollWidth}))
            })""")
            assert result["document"]==width, result
            assert all(x["scroll"]<=x["client"]+1 for x in result["content"]),result
            for detail in page.locator("details.quiz-answer").all():
                assert not detail.evaluate("(e) => e.open")
                detail.locator("summary").click()
                assert detail.evaluate("(e) => e.open")
                detail.locator("summary").click()
                assert not detail.evaluate("(e) => e.open")
            print(f"PASS width={width}: {result['tables']}, answers open/close")
            page.close()
        browser.close()
