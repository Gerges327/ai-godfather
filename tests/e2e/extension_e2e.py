"""Manual end-to-end test of the usage-bar extension against a mocked claude.ai.

Needs Google Chrome and Python Playwright:
    pip install playwright
    python3 tests/e2e/extension_e2e.py extension [optional_page.html]

It intercepts https://claude.ai/* and serves a fake page and fake usage API, so nothing
reaches the real site. Not run in CI."""
import json, sys, tempfile, time
from playwright.sync_api import sync_playwright
EXT = sys.argv[1]
PAGE = open(sys.argv[2]).read() if len(sys.argv) > 2 else "<fieldset><div class=\"ProseMirror\" contenteditable=\"true\"></div></fieldset>"
USAGE = {"five_hour": {"utilization": 86, "resets_at": "2030-01-01T10:00:00Z"},
         "seven_day": {"utilization": 30, "resets_at": "2030-01-05T10:00:00Z"}}
ORG = "91012d09-e48b-438e-a489-1bebfd8fa6f9"
hits = []
def handle(route):
    url = route.request.url
    hits.append(url)
    if url.endswith(f"/api/organizations/{ORG}/usage"):
        return route.fulfill(status=200, content_type="application/json", body=json.dumps(USAGE))
    if url.endswith("/api/organizations"):
        return route.fulfill(status=200, content_type="application/json", body=json.dumps([{"uuid": ORG}]))
    return route.fulfill(status=200, content_type="text/html", body=PAGE)
with sync_playwright() as p:
    ctx = p.chromium.launch_persistent_context(tempfile.mkdtemp(), headless=False,
        channel="chrome",
        args=[f"--disable-extensions-except={EXT}", f"--load-extension={EXT}", "--headless=new", "--no-sandbox"])
    ctx.route("https://claude.ai/**", handle)
    page = ctx.new_page()
    page.goto("https://claude.ai/new")
    page.wait_for_selector("#cud-usage-bar .cud-seg", timeout=15000)
    print("BAR:", page.inner_text("#cud-usage-bar"))
    print("TRAY OPEN (urgent):", page.eval_on_selector("#cud-tray", "e => e.classList.contains('cud-open')"))
    print("NOTE:", page.inner_text(".cud-note"))
    print("CHIPS:", page.eval_on_selector_all(".cud-chip", "els => els.map(e => e.textContent + (e.classList.contains('cud-urgent')?'*':''))"))
    page.click(".cud-chip.cud-urgent")
    time.sleep(0.5)
    print("COMPOSER DOM:", page.inner_text("div.ProseMirror")[:60]); print("PM STATE:", (page.evaluate("window.view ? window.view.state.doc.textContent : '(no ProseMirror on this page)'") or "")[:60])
    print("TOAST:", page.inner_text(".cud-toast"))
    page.click(".cud-bulb"); time.sleep(0.2)
    print("TRAY toggled:", page.eval_on_selector("#cud-tray", "e => e.classList.contains('cud-open')"))
    print("API hits:", [h.split('claude.ai')[1] for h in hits if '/api/' in h])
    ctx.close()
