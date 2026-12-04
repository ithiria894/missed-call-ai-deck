"""QA: open the live deck, go to the demo slide, click Play, confirm the video actually plays."""
import sys, time
from playwright.sync_api import sync_playwright
URL = sys.argv[1] if len(sys.argv) > 1 else "https://ithiria894.github.io/missed-call-ai-deck/"
OUT = sys.argv[2] if len(sys.argv) > 2 else "/tmp/deck-video.png"
with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome", args=["--autoplay-policy=no-user-gesture-required"])
    try:
        pg = b.new_page(viewport={"width": 1600, "height": 900})
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(URL, wait_until="load")
        btn = pg.locator("button.playbtn")
        print("play buttons:", btn.count())
        for _ in range(30):  # page forward until the button is visible
            if btn.first.is_visible(): break
            pg.keyboard.press("ArrowRight"); time.sleep(0.3)
        print("button visible:", btn.first.is_visible())
        btn.first.click(); time.sleep(4)
        st = pg.evaluate("()=>{const v=document.getElementById('vid');return {open:document.getElementById('player').classList.contains('open'),paused:v.paused,t:v.currentTime,dur:v.duration,ready:v.readyState,err:v.error&&v.error.code}}")
        print("video state:", st)
        pg.screenshot(path=OUT)
        print("page errors:", errs)
    finally:
        b.close()
