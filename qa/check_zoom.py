import time,sys
from playwright.sync_api import sync_playwright
url=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome")
    try:
        pg=b.new_page(viewport={"width":1600,"height":900}); errs=[]; pg.on("pageerror",lambda e:errs.append(str(e)))
        pg.goto(url,wait_until="load")
        for _ in range(13): pg.keyboard.press("ArrowRight"); time.sleep(0.15)
        cur=lambda: pg.evaluate("[...document.querySelectorAll('.slide')].findIndex(s=>s.classList.contains('active'))")
        print("slide",cur()+1)
        im=pg.locator(".slide.active img").nth(1); im.click(); time.sleep(0.4)
        st=lambda: pg.evaluate("({open:document.getElementById('lb').classList.contains('open'),t:document.getElementById('lbimg').style.transform})")
        print("after click",st(),"slide",cur()+1)
        pg.get_by_text("＋ Zoom in").click(); time.sleep(0.2); print("zoom",st()["t"])
        bx=pg.locator("#lbimg").bounding_box(); pg.mouse.move(bx['x']+bx['width']/2,bx['y']+bx['height']/2); pg.mouse.down(); pg.mouse.move(bx['x']+bx['width']/2+120,bx['y']+bx['height']/2+40,steps=5); pg.mouse.up()
        print("drag",st()["t"])
        pg.keyboard.press("Escape"); time.sleep(0.2); print("closed",not st()["open"],"slide",cur()+1,"errors",errs)
    finally: b.close()
