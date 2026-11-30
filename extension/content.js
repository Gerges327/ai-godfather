// Runs on claude.ai. Reads your own usage with your existing session (same origin, nothing sent elsewhere)
// and shows a small always-on bar. If claude.ai changes its internal usage endpoint, the bar says so
// instead of breaking the page.
(function () {
  "use strict";
  const Core = self.UsageCore;
  const REFRESH_MS = 60 * 1000;
  let orgId = null;
  let el = null;
  let last = null;

  function getCookie(name) {
    const m = document.cookie.match(new RegExp("(?:^|; )" + name + "=([^;]*)"));
    return m ? m[1] : null; // decoded safely in Core.extractUuid
  }

  // Org ID comes from claude.ai's lastActiveOrg cookie (listed in Anthropic's cookie policy).
  // 1) readable from the page, 2) via the extension cookies API, 3) best-effort org list.
  async function findOrgId() {
    if (orgId) return orgId;
    let id = Core.extractUuid(getCookie("lastActiveOrg"));
    if (!id) {
      try {
        const r = await chrome.runtime.sendMessage({ type: "getOrg" });
        id = r && r.orgId;
      } catch (_) { /* background asleep or unavailable */ }
    }
    if (!id) {
      const res = await fetch("/api/organizations", { credentials: "include" });
      if (res.ok) {
        const orgs = await res.json();
        const first = Array.isArray(orgs) ? orgs.find((o) => o && o.uuid) : null;
        id = first ? Core.extractUuid(first.uuid) : null;
      }
    }
    if (!id) throw new Error("no org");
    return (orgId = id);
  }

  async function fetchUsage() {
    const id = await findOrgId();
    const res = await fetch(`/api/organizations/${id}/usage`, { credentials: "include" });
    if (res.status === 403 || res.status === 404) orgId = null; // stale org: retry discovery next time
    if (!res.ok) throw new Error("usage " + res.status);
    return Core.parseUsage(await res.json());
  }

  // ---------- one-click prompts ----------

  function findComposer() {
    const sel = [
      'div.ProseMirror[contenteditable="true"]',
      'fieldset [contenteditable="true"]',
      '[contenteditable="true"][role="textbox"]',
      "textarea",
    ];
    for (const s of sel) {
      const nodes = Array.from(document.querySelectorAll(s)).filter((n) => n.offsetParent !== null);
      if (nodes.length) return nodes[nodes.length - 1];
    }
    return null;
  }

  // Put text in the chat box (never sends). Falls back to the clipboard.
  async function insertIntoChat(text) {
    const box = findComposer();
    if (box) {
      box.focus();
      if (box.tagName === "TEXTAREA") {
        const setter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, "value").set;
        setter.call(box, (box.value ? box.value + "\n" : "") + text);
        box.dispatchEvent(new Event("input", { bubbles: true }));
        return "inserted";
      }
      const range = document.createRange();
      range.selectNodeContents(box);
      range.collapse(false);
      const selection = window.getSelection();
      selection.removeAllRanges();
      selection.addRange(range);
      const before = box.textContent;
      // execCommand("insertText") goes through the editor's own input handling (ProseMirror listens for it).
      document.execCommand("insertText", false, (before.trim() ? "\n" : "") + text);
      if (box.textContent !== before) return "inserted";
    }
    try {
      await navigator.clipboard.writeText(text);
      return "copied";
    } catch (_) {
      return "failed";
    }
  }

  function toast(msg) {
    const t = document.createElement("div");
    t.className = "cud-toast";
    t.textContent = msg;
    document.body.appendChild(t);
    setTimeout(() => t.remove(), 2600);
  }

  let tray = null;
  function renderTray(windows) {
    const { list, urgent } = Core.suggestions(windows, navigator.language);
    if (!tray || !document.body.contains(tray)) {
      tray = document.createElement("div");
      tray.id = "cud-tray";
      document.body.appendChild(tray);
    }
    tray.textContent = "";
    if (urgent) {
      const note = document.createElement("div");
      note.className = "cud-note";
      note.textContent = urgent.note;
      tray.appendChild(note);
    }
    for (const s of list) {
      const b = document.createElement("button");
      b.type = "button";
      b.className = "cud-chip" + (urgent && urgent.id === s.id ? " cud-urgent" : "");
      b.textContent = s.label;
      b.title = s.text;
      b.addEventListener("click", async (e) => {
        e.stopPropagation();
        const r = await insertIntoChat(s.text);
        toast(r === "inserted" ? "✓ In the chat box. Press Enter to send." :
              r === "copied" ? "Copied. Paste it in the chat box (Ctrl/Cmd+V)." :
              "Couldn't add it. Hover the chip to read the text.");
        tray.classList.remove("cud-open");
      });
      tray.appendChild(b);
    }
    // Pop the tray open once when a window crosses 80%, so the suggestion is visible without a click.
    if (urgent) {
      const key = `opened-${urgent.note}`;
      if (!sessionStorage.getItem(key)) {
        sessionStorage.setItem(key, "1");
        tray.classList.add("cud-open");
      }
    }
  }

  function ensureEl() {
    if (el && document.body.contains(el)) return el;
    el = document.createElement("div");
    el.id = "cud-usage-bar";
    el.setAttribute("role", "status");
    el.title = "Claude usage. Click 💡 for one-click prompts. Settings > Usage has the official numbers.";
    el.addEventListener("click", (e) => {
      if (e.target && e.target.classList && e.target.classList.contains("cud-bulb")) {
        if (tray) tray.classList.toggle("cud-open");
        return;
      }
      el.classList.toggle("cud-collapsed");
      chrome.storage.local.set({ collapsed: el.classList.contains("cud-collapsed") });
    });
    chrome.storage.local.get({ collapsed: false, showBar: true }, (s) => {
      if (s.collapsed) el.classList.add("cud-collapsed");
      el.style.display = s.showBar ? "" : "none";
    });
    document.body.appendChild(el);
    return el;
  }

  function addBulb(box) {
    const bulb = document.createElement("span");
    bulb.className = "cud-bulb";
    bulb.textContent = "💡";
    bulb.title = "One-click prompts";
    box.appendChild(bulb);
  }

  function render(windows, error) {
    const box = ensureEl();
    box.textContent = "";
    renderTray(error ? null : windows);
    if (error || !windows) {
      box.dataset.level = "error";
      box.textContent = windows === null && !error ? "Usage: no limits reported" : "Usage: couldn't read (open Settings > Usage)";
      addBulb(box);
      return;
    }
    const worst = Math.max(...windows.map((w) => w.pct));
    box.dataset.level = Core.level(worst);
    for (const w of windows) {
      const seg = document.createElement("span");
      seg.className = "cud-seg cud-" + Core.level(w.pct);
      const reset = Core.formatReset(w.resetsAt);
      seg.textContent = `${w.label} ${Core.bar(w.pct)} ${Math.round(w.pct)}%` + (reset ? ` · ${reset}` : "");
      box.appendChild(seg);
    }
    addBulb(box);
  }

  async function tick() {
    if (document.hidden) return;
    try {
      const windows = await fetchUsage();
      last = windows;
      render(windows, null);
      if (windows) chrome.runtime.sendMessage({ type: "usage", windows }).catch(() => {});
    } catch (e) {
      render(last, last ? null : e);
    }
  }

  chrome.storage.onChanged.addListener((changes) => {
    if (changes.showBar && el) el.style.display = changes.showBar.newValue ? "" : "none";
  });
  document.addEventListener("visibilitychange", () => !document.hidden && tick());
  tick();
  setInterval(tick, REFRESH_MS);
})();
