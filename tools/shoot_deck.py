"""逐頁截圖簡報並拼成總覽圖。用法：python tools/shoot_deck.py <輸出資料夾>"""
import sys, pathlib
from playwright.sync_api import sync_playwright
from PIL import Image
ROOT = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
errs = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:/Program Files/Google/Chrome/Application/chrome.exe")
    pg = b.new_page(viewport={"width": 1600, "height": 900})
    pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto((ROOT / "index.html").as_uri()); pg.wait_for_timeout(2500)
    n = pg.evaluate("Reveal.getTotalSlides()")
    files = []
    for i in range(n):
        pg.evaluate(f"Reveal.slide({i})"); pg.wait_for_timeout(700)
        f = out / f"s{i+1:02d}.png"; pg.screenshot(path=str(f)); files.append(f)
    # 溢出檢查：內容超出 900px 的頁
    over = pg.evaluate("""[...document.querySelectorAll('.slides > section')].map((s,i)=>{
      let m=0; s.querySelectorAll('*').forEach(e=>{const r=e.offsetTop+e.offsetHeight; if(e.offsetParent===s && r>m) m=r}); return [i+1,m]}).filter(x=>x[1]>880)""")
    b.close()
print("slides", n, "errors", errs[:10], "overflow", over)
W, H = 400, 225
for k in range(0, n, 20):
    chunk = files[k:k+20]; s = Image.new("RGB", (W*4, H*5), "white")
    for j, f in enumerate(chunk):
        s.paste(Image.open(f).convert("RGB").resize((W, H)), ((j % 4)*W, (j//4)*H))
    s.save(out / f"sheet{k//20+1}.png")
