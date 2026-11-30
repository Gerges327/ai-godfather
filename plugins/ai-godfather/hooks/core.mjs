// Pure helpers for the ai-godfather mod. No mods API here, so Node can test them directly.

export const DEFAULTS = Object.freeze({
  mode: 'suggest', // off | suggest | auto
  contextWarnTokens: 150_000,
  trimMinLines: 400,
  trimKeepHead: 40,
  trimKeepTail: 80,
  trimKeepMatches: 80,
  switchWarnTokens: 20_000,
  cooldownMs: 30 * 60_000,
  alertThresholds: [50, 80, 95],
})

export const MODES = ['off', 'suggest', 'auto']

export function normalizeMode(value) {
  const m = String(value ?? '').trim().toLowerCase()
  return MODES.includes(m) ? m : null
}

// ---------- language ----------

export function pickLang(...hints) {
  for (const h of hints) {
    const s = String(h ?? '').toLowerCase()
    if (!s) continue
    if (s.startsWith('ar') || s.includes('arabic') || s.includes('عرب')) return 'ar'
    return 'en'
  }
  return 'en'
}

// One-click prompts. Pressing a chip puts the text in the prompt box. Nothing is sent until Enter.
export const TEXT = {
  en: {
    coach: ['Ask the coach', '/ai-godfather:ai-godfather Help me step by step: I want to '],
    handoff: ['Start fresh', 'Write a short handoff of this session for a new one: goal, decisions so far, current state, next step, files that matter. Under 200 words, facts only.'],
    concise: ['Shorter answers', 'From now on keep answers short: lead with the result, skip intros and recaps, and give full detail only when I ask. Keep code, commands, numbers, errors and warnings complete.'],
    check: ['Check this answer', 'Check your last answer. Say what you are not sure about, and for each claim point to the file, test output or source it rests on. Remove anything you cannot support.'],
    tighten: ['Improve my request', 'Before I send my next request, help me make it one clear message: ask me only for what is missing (goal, files, what done looks like, how to check it), then write it for me.'],
    tips: 'Tips',
    near: 'You are at {pct}% of your {win} limit',
    win5: '5-hour',
    win7: 'weekly',
    compact: 'About {k} of history rides along with every message. Same task: /compact. New task: /clear.',
    effort: 'Effort is {level}. Keep it for hard problems; routine work is fine on medium.',
    longOut: 'That command printed {n} lines into the context. Ask for filtered output, or run /lean auto to trim it.',
    trimmed: 'Trimmed {d} routine lines from a {n}-line output (errors kept, full copy saved).',
    switch: 'Switching model now re-processes about {k}{cost}. Cheaper: finish this task first, or /clear and switch for the next one.',
    modeSet: 'Lean is now {mode}.',
    modeHelp: 'Lean is {mode}. Use /lean off, /lean suggest (tips only) or /lean auto (tips + trims huge outputs).',
    oldLean: 'Lean is also installed by the old script. Run python3 scripts/lean.py uninstall so it runs once.',
    noData: 'Usage bars appear after the first reply (5-hour and weekly bars need a Pro or Max plan).',
    barOn: 'Usage bar shown.',
    barOff: 'Usage bar hidden. Run /meter to show it again.',
  },
  ar: {
    coach: ['اسأل المدرّب', '/ai-godfather:ai-godfather ساعدني خطوة بخطوة: عايز '],
    handoff: ['ابدأ من جديد', 'اكتب ملخص قصير للجلسة دي عشان أكمّل في جلسة جديدة: الهدف، والقرارات اللي اتاخدت، وإحنا وقفنا فين، والخطوة الجاية، والملفات المهمة. أقل من 200 كلمة، معلومات بس.'],
    concise: ['ردود أقصر', 'من دلوقتي خلّي ردودك قصيرة: ابدأ بالنتيجة، ومن غير مقدمات ولا ملخصات، والتفاصيل بس لما أطلبها. خلّي الكود والأوامر والأرقام والأخطاء والتحذيرات كاملة.'],
    check: ['راجع الرد', 'راجع ردك الأخير. قولي إيه اللي مش متأكد منه، ولكل معلومة قولي الملف أو نتيجة الاختبار أو المصدر اللي اعتمدت عليه. شيل أي حاجة مش قادر تثبتها.'],
    tighten: ['حسّن طلبي', 'قبل ما أبعت طلبي الجاي، ساعدني أخليه رسالة واحدة واضحة: اسألني بس عن الناقص (الهدف، والملفات، وإمتى نعتبره خلص، وإزاي نتأكد)، وبعدين اكتبهولي.'],
    tips: 'اقتراحات',
    near: 'وصلت {pct}% من حد {win}',
    win5: 'الـ 5 ساعات',
    win7: 'الأسبوع',
    compact: 'حوالي {k} من الكلام القديم بيتبعت مع كل رسالة. نفس المهمة: /compact. مهمة جديدة: /clear.',
    effort: 'مستوى التفكير {level}. خليه للمشاكل الصعبة؛ الشغل العادي كفاية عليه medium.',
    longOut: 'الأمر ده طلّع {n} سطر دخلوا الكونتكست. اطلب نتيجة مفلترة، أو شغّل /lean auto عشان يختصرها.',
    trimmed: 'اختصرت {d} سطر عادي من نتيجة طولها {n} سطر (الأخطاء موجودة، والنسخة الكاملة اتحفظت).',
    switch: 'تغيير الموديل دلوقتي هيعيد معالجة حوالي {k}{cost}. الأوفر: خلّص المهمة دي الأول، أو /clear وغيّر للمهمة الجاية.',
    modeSet: 'Lean بقى {mode}.',
    modeHelp: 'Lean دلوقتي {mode}. استخدم /lean off أو /lean suggest (اقتراحات بس) أو /lean auto (اقتراحات + اختصار النتايج الطويلة).',
    oldLean: 'Lean متثبت كمان بالسكربت القديم. شغّل python3 scripts/lean.py uninstall عشان يشتغل مرة واحدة بس.',
    noData: 'بارات الاستهلاك بتظهر بعد أول رد (بار الـ 5 ساعات والأسبوع محتاجين اشتراك Pro أو Max).',
    barOn: 'بار الاستهلاك ظاهر.',
    barOff: 'بار الاستهلاك اتخفى. اكتب /meter عشان يرجع.',
  },
}

export function t(lang, key, vars = {}) {
  const table = TEXT[lang] || TEXT.en
  let s = table[key] ?? TEXT.en[key] ?? key
  if (Array.isArray(s)) return s
  for (const [k, v] of Object.entries(vars)) s = s.split('{' + k + '}').join(String(v))
  return s
}

export function chips(lang) {
  return ['coach', 'handoff', 'concise', 'check', 'tighten'].map((id) => {
    const [label, text] = t(lang, id)
    return { id, label, text }
  })
}

// ---------- meters ----------

export function clampPct(v) {
  const n = Number(v)
  if (!Number.isFinite(n)) return null
  return Math.max(0, Math.min(100, n))
}

export function bar(pct, width = 8) {
  const p = clampPct(pct) ?? 0
  const filled = Math.round((p / 100) * width)
  return '▓'.repeat(filled) + '░'.repeat(width - filled)
}

export function levelColor(pct) {
  return pct < 60 ? 'success' : pct < 85 ? 'warning' : 'error'
}

export function untilText(resetsAtMs, now) {
  if (!Number.isFinite(resetsAtMs) || resetsAtMs <= now) return ''
  const mins = Math.round((resetsAtMs - now) / 60000)
  if (mins < 60) return `${mins}m`
  const h = Math.floor(mins / 60)
  if (h < 48) return `${h}h ${String(mins % 60).padStart(2, '0')}m`
  return `${Math.floor(h / 24)}d ${h % 24}h`
}

export function kTokens(n) {
  return `${Math.round(n / 1000)}k`
}

const LABELS = { five_hour: '5h', seven_day: '7d' }

// usage: { context, rateLimits, promptCache } as $.session.usage() / session.measure give it.
// Returns [{ text, color }] segments, empty when there is nothing to show yet.
export function meterSegments(usage, now, width = 8) {
  const segs = []
  const limits = Array.isArray(usage?.rateLimits) ? usage.rateLimits : []
  for (const key of ['five_hour', 'seven_day']) {
    const w = limits.find((r) => r && r.kind === key)
    if (!w) continue
    const pct = clampPct(w.percentUsed)
    if (pct === null) continue
    const reset = untilText(Date.parse(w.resetsAt ?? ''), now)
    segs.push({ text: `${LABELS[key]} ${bar(pct, width)} ${Math.round(pct)}%${reset ? ' ↻' + reset : ''}`, color: levelColor(pct) })
  }
  const ctx = usage?.context
  if (ctx && Number.isFinite(ctx.percent)) {
    segs.push({ text: `ctx ${Math.round(ctx.percent)}%`, color: levelColor(ctx.percent) })
  }
  const pc = usage?.promptCache
  if (pc && pc.isWarm && Number.isFinite(pc.expiresAt)) {
    const left = untilText(pc.expiresAt, now)
    if (left) segs.push({ text: `cache ${left}`, color: 'subtle' })
  }
  return segs
}

export function meterPlain(usage, now) {
  return meterSegments(usage, now, 6).map((s) => s.text).join(' · ')
}

// Threshold alerts, once per window period. `sent` maps "kind@resetsAt" -> highest threshold sent.
export function newAlerts(rateLimits, sent, thresholds = DEFAULTS.alertThresholds) {
  const next = { ...(sent || {}) }
  const alerts = []
  for (const w of rateLimits || []) {
    if (!w || !LABELS[w.kind]) continue
    const pct = clampPct(w.percentUsed)
    if (pct === null) continue
    const id = `${w.kind}@${w.resetsAt || 'none'}`
    const already = next[id] || 0
    const crossed = thresholds.filter((x) => pct >= x && x > already)
    if (crossed.length) {
      const top = crossed[crossed.length - 1]
      alerts.push({ kind: w.kind, threshold: top, pct })
      next[id] = top
    }
  }
  return { alerts, sent: next }
}

export function worstWindow(rateLimits) {
  let worst = null
  for (const w of rateLimits || []) {
    if (!w || !LABELS[w.kind]) continue
    const pct = clampPct(w.percentUsed)
    if (pct !== null && (!worst || pct > worst.pct)) worst = { kind: w.kind, pct }
  }
  return worst
}

// For the desktop widget: the same file the status-line script writes.
export function snapshot(rateLimits, nowMs) {
  const windows = []
  for (const w of rateLimits || []) {
    if (!w || !LABELS[w.kind]) continue
    const pct = clampPct(w.percentUsed)
    if (pct === null) continue
    const r = Date.parse(w.resetsAt ?? '')
    windows.push({ key: w.kind, pct, resets_at: Number.isFinite(r) ? Math.round(r / 1000) : null })
  }
  return windows.length ? { updated_at: Math.round(nowMs / 1000), source: 'ai-godfather-mod', windows } : null
}

// ---------- Lean ----------

// Which tips apply after a turn. Each tip: { id, text, command }.
export function turnTips({ contextTokens, effort }, lang, cfg = DEFAULTS) {
  const tips = []
  if (Number.isFinite(contextTokens) && contextTokens >= cfg.contextWarnTokens) {
    tips.push({ id: 'compact', text: t(lang, 'compact', { k: kTokens(contextTokens) }), command: '/compact' })
  }
  const level = String(effort ?? '').toLowerCase()
  if (level === 'xhigh' || level === 'max') {
    tips.push({ id: 'effort', text: t(lang, 'effort', { level }), command: '/effort medium' })
  }
  return tips
}

export function cooled(last, id, now, cooldownMs = DEFAULTS.cooldownMs) {
  const at = last?.[id]
  return !(Number.isFinite(at) && now - at < cooldownMs)
}

const IMPORTANT = /(error|fail|failed|failure|exception|traceback|panic|fatal|warn|warning|assert|✗|✘)/i

export function lineCount(text) {
  if (typeof text !== 'string' || text === '') return 0
  return text.split('\n').length
}

// Keeps the head, the tail and every error/warning line in between. Returns { text, dropped }.
export function trimText(text, cfg = DEFAULTS) {
  const lines = String(text).split('\n')
  const n = lines.length
  const head = cfg.trimKeepHead
  const tail = cfg.trimKeepTail
  if (n <= Math.max(cfg.trimMinLines, head + tail)) return { text, dropped: 0 }
  const middle = lines.slice(head, n - tail)
  const keep = middle.filter((l) => IMPORTANT.test(l)).slice(0, cfg.trimKeepMatches)
  const dropped = middle.length - keep.length
  const out = [
    ...lines.slice(0, head),
    `… [lean: ${dropped} routine lines hidden; ${keep.length} error/warning lines kept below] …`,
    ...keep,
    '… [lean: end of kept lines] …',
    ...lines.slice(n - tail),
  ]
  return { text: out.join('\n'), dropped }
}

export function switchMessage(e, lang, cfg = DEFAULTS) {
  const ctx = Number(e?.context_tokens) || 0
  if (!e?.prompt_cache_warm || ctx < cfg.switchWarnTokens) return null
  const usd = e.estimated_cache_write_usd
  const cost = typeof usd === 'number' && Number.isFinite(usd) ? ` (≈$${usd.toFixed(2)} at API rates)` : ''
  return t(lang, 'switch', { k: kTokens(ctx) + ' tokens', cost })
}
