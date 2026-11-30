// Pure helpers shared by the extension and the Node tests. No DOM, no chrome.* here.
(function (root) {
  "use strict";

  const WINDOWS = [
    { key: "five_hour", label: "5h" },
    { key: "seven_day", label: "7d" },
  ];
  const THRESHOLDS = [50, 80, 95];

  function clampPct(v) {
    const n = Number(v);
    if (!Number.isFinite(n)) return null;
    return Math.max(0, Math.min(100, n));
  }

  // Accepts the claude.ai usage payload: { five_hour: { utilization, resets_at }, seven_day: {...} }
  function parseUsage(json) {
    if (!json || typeof json !== "object") return null;
    const out = [];
    for (const w of WINDOWS) {
      const entry = json[w.key];
      if (!entry || typeof entry !== "object") continue;
      const pct = clampPct(entry.utilization ?? entry.used_percentage);
      if (pct === null) continue;
      let resetsAt = null;
      if (entry.resets_at) {
        const t = typeof entry.resets_at === "number" ? entry.resets_at * 1000 : Date.parse(entry.resets_at);
        if (Number.isFinite(t)) resetsAt = t;
      }
      out.push({ key: w.key, label: w.label, pct, resetsAt });
    }
    return out.length ? out : null;
  }

  function level(pct) {
    return pct < 60 ? "ok" : pct < 85 ? "warn" : "high";
  }

  function bar(pct, width = 10) {
    const filled = Math.round((Math.max(0, Math.min(100, pct)) / 100) * width);
    return "▓".repeat(filled) + "░".repeat(width - filled);
  }

  function formatReset(resetsAt, now = Date.now()) {
    if (!resetsAt || resetsAt <= now) return "";
    const mins = Math.round((resetsAt - now) / 60000);
    if (mins < 60) return `${mins}m`;
    const h = Math.floor(mins / 60);
    if (h < 48) return `${h}h ${mins % 60}m`;
    return `${Math.floor(h / 24)}d ${h % 24}h`;
  }

  // Which threshold alerts are newly crossed. `sent` maps "key@resetsAt" -> highest threshold already sent.
  function newAlerts(windows, sent) {
    const alerts = [];
    const next = Object.assign({}, sent || {});
    for (const w of windows || []) {
      const id = `${w.key}@${w.resetsAt || "none"}`;
      const already = next[id] || 0;
      const crossed = THRESHOLDS.filter((t) => w.pct >= t && t > already);
      if (crossed.length) {
        const top = crossed[crossed.length - 1];
        alerts.push({ key: w.key, label: w.label, threshold: top, pct: w.pct, resetsAt: w.resetsAt });
        next[id] = top;
      }
    }
    return { alerts, sent: next };
  }

  // The lastActiveOrg cookie holds the org UUID, sometimes URL-encoded or quoted.
  function extractUuid(value) {
    if (!value) return null;
    let s = String(value);
    try { s = decodeURIComponent(s); } catch (_) { /* keep raw */ }
    const m = s.match(/[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}/i);
    return m ? m[0].toLowerCase() : null;
  }

  // One-click prompts. Clicking puts the text in the chat box; nothing is sent until the user presses Enter.
  const PROMPTS = {
    en: {
      coach: ["Ask the coach", "Use the ai-godfather skill. Guide me step by step and choose everything for me. I want to "],
      handoff: ["Start fresh", "Write a short handoff of this chat for a new chat: goal, decisions so far, current state, next step, files to re-attach. Under 200 words, facts only."],
      concise: ["Shorter answers", "From now on keep answers short: lead with the result, skip intros and recaps, and give full detail only when I ask. Keep code, numbers and warnings complete."],
      check: ["Check this answer", "Check your last answer. Say what you're not sure about, and for each claim quote the source or file text it rests on. Remove anything you can't support."],
      tighten: ["Improve my request", "Before I send my next request, help me make it one clear message: ask me only for what's missing (goal, audience, format, length), then write it for me."],
      near: "You're at {pct}% of your {win} limit",
    },
    ar: {
      coach: ["اسأل المدرّب", "استخدم سكيل ai-godfather. مشّيني خطوة بخطوة واختارلي كل حاجة. عايز "],
      handoff: ["ابدأ شات جديد", "اكتب ملخص قصير للشات ده عشان أكمّل في شات جديد: الهدف، والقرارات اللي اتاخدت، وإحنا وقفنا فين، والخطوة الجاية، والملفات اللي لازم أرفعها تاني. أقل من 200 كلمة، معلومات بس."],
      concise: ["ردود أقصر", "من دلوقتي خلّي ردودك قصيرة: ابدأ بالنتيجة، ومن غير مقدمات ولا ملخصات، والتفاصيل بس لما أطلبها. خلّي الكود والأرقام والتحذيرات كاملة."],
      check: ["راجع الرد", "راجع ردك الأخير. قولي إيه اللي مش متأكد منه، ولكل معلومة اقتبس المصدر أو الجملة من الملف اللي اعتمدت عليها. شيل أي حاجة مش قادر تثبتها."],
      tighten: ["حسّن طلبي", "قبل ما أبعت طلبي الجاي، ساعدني أخليه رسالة واحدة واضحة: اسألني بس عن الناقص (الهدف، والجمهور، والشكل، والطول)، وبعدين اكتبهولي."],
      near: "وصلت {pct}% من حد {win}",
    },
  };

  function lang(navLang) {
    return String(navLang || "").toLowerCase().startsWith("ar") ? "ar" : "en";
  }

  // Which chips to show. `urgent` is set when a usage window is high, so the UI can highlight it.
  function suggestions(windows, navLang) {
    const L = PROMPTS[lang(navLang)];
    const chip = (id) => ({ id, label: L[id][0], text: L[id][1] });
    const list = ["coach", "handoff", "concise", "check", "tighten"].map(chip);
    const worst = (windows || []).reduce((a, w) => (!a || w.pct > a.pct ? w : a), null);
    let urgent = null;
    if (worst && worst.pct >= 80) {
      const win = lang(navLang) === "ar" ? (worst.key === "five_hour" ? "الـ 5 ساعات" : "الأسبوع")
                                         : (worst.key === "five_hour" ? "5-hour" : "weekly");
      urgent = { id: "handoff", note: L.near.replace("{pct}", Math.round(worst.pct)).replace("{win}", win) };
    }
    return { list, urgent };
  }

  const api = { parseUsage, level, bar, formatReset, newAlerts, extractUuid, suggestions, THRESHOLDS };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.UsageCore = api;
})(typeof self !== "undefined" ? self : this);
