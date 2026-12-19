"""Check all local article previews with Playwright and an installed Chromium."""
from pathlib import Path
import argparse
import subprocess
import sys
import tempfile
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
ap=argparse.ArgumentParser()
ap.add_argument('--chromium',default='/usr/bin/chromium',help='Path to an installed Chromium executable')
args=ap.parse_args()
with tempfile.TemporaryDirectory() as td:
    temp=Path(td)
    with sync_playwright() as pw:
        browser=pw.chromium.launch(executable_path=args.chromium,headless=True)
        failures=[]
        for episode in range(1,61):
            ep=f'{episode:03}'
            preview=temp/f'{ep}.html'
            try:
                subprocess.run([sys.executable,str(ROOT/'scripts/preview_article.py'),ep,'--output',str(preview)],check=True,capture_output=True,text=True)
                source=preview.read_text(encoding='utf-8')
                page=browser.new_page(viewport={'width':320,'height':900})
                page.set_content(source)
                answer_count=page.locator('details.quiz-answer').count()
                assert answer_count > 0, (ep,'no quiz answers')
                assert page.locator('details.quiz-answer[open]').count()==0, (ep,'answer initially open')
                first=page.locator('details.quiz-answer').first
                first.locator('summary').click()
                assert first.evaluate('(e)=>e.open'), (ep,'answer did not open')
                first.locator('summary').click()
                assert not first.evaluate('(e)=>e.open'), (ep,'answer did not close')
                for width in (320,600,1024):
                    page.set_viewport_size({'width':width,'height':900})
                    result=page.evaluate("""() => ({
                      document: document.documentElement.scrollWidth,
                      overflowing: [...document.querySelectorAll('.dialogue-message, .togaf-figure')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className),
                      tableWrappers: [...document.querySelectorAll('.table-scroll')].map(e=>({client:e.clientWidth,scroll:e.scrollWidth})),
                      flowArrows: [...document.querySelectorAll('.togaf-flow')].map(flow=>[...flow.children].map(li=>getComputedStyle(li,'::after').content)),
                      answers: document.querySelectorAll('details.quiz-answer').length
                    })""")
                    assert result['document']==width, (ep,width,result)
                    assert not result['overflowing'], (ep,width,result)
                    assert all(t['client']<=width for t in result['tableWrappers']), (ep,width,result)
                    for arrows in result['flowArrows']:
                        expected=[('"↓"' if width<=600 else ('none' if (i+1)%3==0 else '"→"')) if i<len(arrows)-1 else 'none' for i in range(len(arrows))]
                        assert arrows==expected, (ep,width,arrows,expected)
                assert result['answers']==answer_count, (ep,'answer count changed')
                page.close()
                print(f'PASS {ep}: 320/600/1024px; dialogue/figure overflow; answer toggle; {answer_count} answers; local table scroll')
            except Exception as exc:
                failures.append((ep,str(exc)))
                print(f'FAIL {ep}: {exc}')
        browser.close()
    print(f'RESULT: {60-len(failures)}/60 passed')
    if failures:
        raise SystemExit(1)
