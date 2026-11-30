// Alerts when usage crosses 50% / 80% / 95%: a desktop notification, and optionally a phone push via ntfy.
importScripts("usage-core.js");

const DEFAULTS = { desktopAlerts: true, ntfyTopic: "", sent: {} };

function label(a) {
  const win = a.key === "five_hour" ? "5-hour" : "weekly";
  const reset = self.UsageCore.formatReset(a.resetsAt);
  return `Claude ${win} usage at ${Math.round(a.pct)}%` + (reset ? ` — resets in ${reset}` : "");
}

async function pushNtfy(topic, text, high) {
  try {
    await fetch(`https://ntfy.sh/${encodeURIComponent(topic)}`, {
      method: "POST",
      body: text,
      headers: { Title: "Claude usage", Priority: high ? "high" : "default", Tags: "bar_chart" },
    });
  } catch (_) {
    /* offline or blocked: ignore */
  }
}

chrome.runtime.onMessage.addListener((msg, _sender, sendResponse) => {
  if (msg && msg.type === "getOrg") {
    chrome.cookies
      .get({ url: "https://claude.ai", name: "lastActiveOrg" })
      .then((c) => sendResponse({ orgId: self.UsageCore.extractUuid(c && c.value) }))
      .catch(() => sendResponse({ orgId: null }));
    return true; // async response
  }
  if (!msg || msg.type !== "usage" || !Array.isArray(msg.windows)) return;
  chrome.storage.local.get(DEFAULTS, async (s) => {
    const { alerts, sent } = self.UsageCore.newAlerts(msg.windows, s.sent);
    if (!alerts.length) return;
    // keep the map small: only entries whose window hasn't reset
    const now = Date.now();
    for (const k of Object.keys(sent)) {
      const t = Number(k.split("@")[1]);
      if (Number.isFinite(t) && t < now) delete sent[k];
    }
    chrome.storage.local.set({ sent });
    for (const a of alerts) {
      const text = label(a);
      if (s.desktopAlerts) {
        chrome.notifications.create({ type: "basic", iconUrl: "icon128.png", title: "Claude usage", message: text });
      }
      if (s.ntfyTopic) await pushNtfy(s.ntfyTopic, text, a.threshold >= 80);
    }
  });
});
