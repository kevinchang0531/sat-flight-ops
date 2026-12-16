"""把 infographics/infoNN.html 截成 1600x900 PNG。
用法：python tools/shoot.py [01 02 ...]   （不給編號 = 全部）"""
import sys, pathlib
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = ROOT / "infographics"
ids = sys.argv[1:] or sorted(p.stem[4:] for p in D.glob("info*.html"))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:/Program Files/Google/Chrome/Application/chrome.exe")
    pg = b.new_page(viewport={"width": 1600, "height": 900}, device_scale_factor=1.5)
    for i in ids:
        f = D / f"info{i}.html"
        pg.goto(f.as_uri()); pg.wait_for_timeout(400)
        pg.screenshot(path=str(D / f"info{i}.png"), clip={"x": 0, "y": 0, "width": 1600, "height": 900})
        print("ok", f.name)
    b.close()
