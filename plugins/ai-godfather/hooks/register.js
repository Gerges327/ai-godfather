// ai-godfather mod for Claude Code (v2.1.287+). Loads by itself once the plugin is installed.
//
// - Usage bar above the prompt: 5-hour and weekly limits, context fill, prompt-cache time left.
// - Tip chips: one press puts a prompt or a command in the prompt box. You press Enter.
// - Lean: token-saving tips (suggest) or safe automatic trims (auto). Never adds text to Claude's context
//   except the trimmed tool output it replaces, which is shorter than the original.
//
// Everything shown here is interface only (band, toast, status line): Claude does not read it.

import {
  DEFAULTS, normalizeMode, pickLang, t, chips, meterSegments, meterPlain, newAlerts, worstWindow,
  snapshot, turnTips, cooled, trimText, lineCount, switchMessage,
} from './core.mjs'

const S = {
  usage: null, // last session.measure figures
  effort: null, // effort of the last main-loop request
  mode: DEFAULTS.mode,
  showBar: true,
  trayOpen: false,
  urgentShown: false,
  tips: [], // pending Lean tips, drawn as chips
  lastTip: {}, // id -> time shown (cooldown)
  alertsSent: {},
  lang: 'en',
  home: '',
  vscode: false,
  oldLean: false,
  ntfy: '',
}

function dataDir() {
  return (S.home ? S.home.replace(/[\\/]+$/, '') : '.') + '/.claude/ai-godfather'
}

async function loadSettings($) {
  try {
    S.home = (await $.env.get('HOME')) || (await $.env.get('USERPROFILE')) || ''
  } catch (_) { S.home = '' }
  try {
    // Same file the Python fallback (scripts/lean.py) reads, so both always agree on the mode.
    const lean = JSON.parse(await $.fs.read(dataDir() + '/lean.json'))
    const mode = normalizeMode(lean?.mode)
    if (mode) S.mode = mode
  } catch (_) { /* no file yet: default mode */ }
  try {
    const bar = await $.store.get('showBar')
    if (typeof bar === 'boolean') S.showBar = bar
  } catch (_) { /* default: shown */ }
  try {
    const language = await $.settings.read({ key: 'language' })
    const envLang = await $.env.get('LANG')
    S.lang = pickLang(language, envLang)
  } catch (_) { S.lang = 'en' }
  try {
    S.oldLean = await $.fs.exists(dataDir() + '/lean_hook.py')
  } catch (_) { S.oldLean = false }
  try {
    const cfg = JSON.parse(await $.fs.read(dataDir() + '/config.json'))
    if (typeof cfg?.ntfy_topic === 'string' && /^[A-Za-z0-9_-]{8,64}$/.test(cfg.ntfy_topic)) S.ntfy = cfg.ntfy_topic
  } catch (_) { S.ntfy = '' }
}

function leanActive() {
  return S.mode !== 'off' && !S.oldLean
}

async function saveMode($, mode) {
  let lean = {}
  try { lean = JSON.parse(await $.fs.read(dataDir() + '/lean.json')) || {} } catch (_) { lean = {} }
  try { await $.fs.write(dataDir() + '/lean.json', JSON.stringify({ ...lean, mode })) } catch (_) { /* kept for this session */ }
}

// Tells the optional status-line script (scripts/usage_statusline.py) that this session already has the band,
// so it doesn't draw the same meters twice.
async function markLive($) {
  if (!S.home) return
  try {
    const id = await $.session.id()
    await $.fs.write(`${dataDir()}/mod-live/${id}.json`, JSON.stringify({ at: await $.clock.now() }))
  } catch (_) { /* optional */ }
}

async function showTip($, tip, now) {
  if (!cooled(S.lastTip, tip.id, now)) return
  S.lastTip[tip.id] = now
  S.tips = [...S.tips.filter((x) => x.id !== tip.id), tip]
  $.ui.toast('Lean: ' + tip.text + (tip.command ? '  ▶ ' + tip.command : ''), { timeoutMs: 8000 })
  $.ui.invalidate('ui.render')
}

async function refreshStatus($) {
  // The band is drawn in the terminal and the desktop app. The VS Code panel has no band, so it gets a status line.
  if (!S.vscode || !S.showBar) {
    $.ui.status(undefined)
    return
  }
  const line = S.usage ? meterPlain(S.usage, await $.clock.now()) : ''
  $.ui.status(line || undefined)
}

async function fillPrompt($, text) {
  const r = await $.prompt.fill({ text })
  if (!r?.isFilled) {
    // No box could take it (a dialog is open, for example): the clipboard is the fallback.
    try { await $.ui.copy({ text }) } catch (_) { /* nothing else to do */ }
    $.ui.toast(text.length > 80 ? text.slice(0, 77) + '…' : text, { timeoutMs: 6000 })
  }
}

async function saveSnapshot($, rateLimits) {
  const snap = snapshot(rateLimits, await $.clock.now())
  if (!snap || !S.home) return
  try { await $.fs.write(dataDir() + '/latest.json', JSON.stringify(snap)) } catch (_) { /* widget is optional */ }
}

async function sendAlerts($, rateLimits) {
  const { alerts, sent } = newAlerts(rateLimits, S.alertsSent)
  S.alertsSent = sent
  for (const a of alerts) {
    const win = t(S.lang, a.kind === 'five_hour' ? 'win5' : 'win7')
    const msg = t(S.lang, 'near', { pct: Math.round(a.pct), win })
    $.ui.toast(msg, { timeoutMs: 10000 })
    if (S.ntfy) {
      try {
        await $.http.fetch('https://ntfy.sh/' + S.ntfy, {
          method: 'POST',
          headers: { Title: 'Claude usage', Priority: a.threshold >= 95 ? 'high' : 'default' },
          body: msg,
        })
      } catch (_) { /* phone alert is optional */ }
    }
  }
}

async function saveFullOutput($, text, now) {
  if (!S.home) return null
  const dir = dataDir() + '/full-output'
  const path = `${dir}/bash-${now}.log`
  try {
    await $.fs.write(path, text)
  } catch (_) {
    return null
  }
  try {
    const names = (await $.fs.list(dir)).map((x) => x.name).filter((n) => /^bash-\d+\.log$/.test(n)).sort()
    for (const old of names.slice(0, Math.max(0, names.length - 50))) await $.fs.remove(`${dir}/${old}`)
  } catch (_) { /* pruning is best effort */ }
  return path
}

export function register(on) {
  on('session.start', async ($, e, next) => {
    await loadSettings($)
    try { S.vscode = (await $.session.surfaces()).includes('vscode') } catch (_) { S.vscode = false }
    if (S.oldLean) $.ui.toast(t(S.lang, 'oldLean'), { timeoutMs: 10000 })
    await markLive($)
    // Commands last: a taken name throws, and the rest of this hook must still run.
    try {
      await $.command.register({ name: 'lean', description: 'Lean token saving: off, suggest (tips) or auto', argumentHint: '[off|suggest|auto]', immediate: true })
    } catch (_) { /* another plugin owns /lean */ }
    try {
      await $.command.register({ name: 'meter', description: 'Show or hide the usage bar above the prompt', immediate: true })
    } catch (_) { /* another plugin owns /meter */ }
    return next(e)
  })

  // Usage figures: after each turn and whenever a limit moves a whole point. Free, no model call.
  on('session.measure', async ($, e, next) => {
    S.usage = { context: e.context, rateLimits: e.rateLimits, promptCache: e.promptCache }
    if (e.changed.includes('rateLimits')) {
      await saveSnapshot($, e.rateLimits)
      await sendAlerts($, e.rateLimits)
      const worst = worstWindow(e.rateLimits)
      if (worst && worst.pct >= 80 && !S.urgentShown) {
        S.urgentShown = true
        S.trayOpen = true
      }
    }
    await refreshStatus($)
    $.ui.invalidate('ui.render')
    return next(e)
  })

  on('turn.step', async function* ($, e, next) {
    if (!e.agentId && e.effort !== undefined) S.effort = e.effort
    return yield* next(e)
  })

  on('turn.complete', async ($, e, next) => {
    const r = await next(e)
    if (leanActive()) {
      const now = await $.clock.now()
      const contextTokens = S.usage?.context?.tokens
      for (const tip of turnTips({ contextTokens, effort: S.effort }, S.lang)) await showTip($, tip, now)
    }
    return r
  })

  // Lean: very long Bash output. suggest -> a tip. auto -> trim it, keep errors, save the full copy.
  on('classic.PostToolUse', async ($, e, next) => {
    const r = await next(e)
    if (!leanActive() || e.tool_name !== 'Bash') return r
    const resp = e.tool_response
    if (!resp || typeof resp !== 'object' || resp.isImage || resp.interrupted || typeof resp.stdout !== 'string') return r
    const n = lineCount(resp.stdout)
    if (n < DEFAULTS.trimMinLines) return r
    const now = await $.clock.now()
    if (S.mode !== 'auto') {
      await showTip($, { id: 'long-output', text: t(S.lang, 'longOut', { n }), command: '/lean auto' }, now)
      return r
    }
    if (r?.updatedToolOutput) return r // another hook already rewrote it
    const { text, dropped } = trimText(resp.stdout)
    if (!dropped) return r
    const saved = await saveFullOutput($, resp.stdout, now)
    const note = saved ? `\n[lean: full output saved to ${saved} — read it if you need the hidden lines]` : ''
    $.ui.toast('Lean: ' + t(S.lang, 'trimmed', { d: dropped, n }), { timeoutMs: 5000 })
    // Documented Bash shape: exactly these four fields.
    const stderr = typeof resp.stderr === 'string' ? resp.stderr : ''
    return { ...r, updatedToolOutput: { stdout: text + note, stderr, interrupted: false, isImage: false } }
  })

  // Lean: a model switch with a warm cache re-processes the whole context.
  on('classic.PreModelSwitch', async ($, e, next) => {
    const r = await next(e)
    if (!leanActive() || r?.permissionDecision) return r
    const msg = switchMessage(e, S.lang)
    if (!msg) return r
    // "ask" works only for an interactive /model; anywhere else it would count as a refusal.
    if (S.mode === 'auto' && e.source === 'command') {
      return { ...r, permissionDecision: 'ask', permissionDecisionReason: msg }
    }
    $.ui.toast('Lean: ' + msg, { timeoutMs: 10000 })
    return r
  })

  on('command.run', { command: 'lean' }, async ($, e) => {
    const mode = normalizeMode(e.args)
    if (mode) {
      S.mode = mode
      if (mode === 'off') S.tips = []
      await saveMode($, mode)
      $.ui.toast(t(S.lang, 'modeSet', { mode }))
      $.ui.invalidate('ui.render')
    } else {
      $.ui.toast(t(S.lang, 'modeHelp', { mode: S.mode }), { timeoutMs: 8000 })
    }
    return {} // nothing in the transcript, so nothing for Claude to read
  })

  on('command.run', { command: 'meter' }, async ($) => {
    S.showBar = !S.showBar
    try { await $.store.set('showBar', S.showBar) } catch (_) { /* kept for this session */ }
    $.ui.toast(t(S.lang, S.showBar ? 'barOn' : 'barOff'))
    await refreshStatus($)
    $.ui.invalidate('ui.render')
    return {}
  })

  // The band above the prompt (terminal and desktop app).
  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    if (!S.showBar || e.props.hasSurvey) return next(e)
    const { Box, Text, Button } = $.ui.resolve(e)
    const now = await $.clock.now()
    const width = e.props.bodyColumns < 90 ? 5 : 8
    const segs = S.usage ? meterSegments(S.usage, now, width) : []
    const redraw = () => $.ui.invalidate('ui.render')

    const row1 = []
    if (segs.length) {
      segs.forEach((s, i) => {
        if (i) row1.push(Text({ dimColor: true, children: ['·'] }))
        row1.push(Text({ color: s.color, wrap: 'truncate', children: [s.text] }))
      })
    } else {
      row1.push(Text({ dimColor: true, wrap: 'truncate', children: [t(S.lang, 'noData')] }))
    }
    row1.push(Button({
      key: 'ud-tips',
      label: (S.trayOpen ? '▾ ' : '💡 ') + t(S.lang, 'tips'),
      plain: true,
      onPress: () => { S.trayOpen = !S.trayOpen; redraw() },
    }))

    const rows = [Box({ key: 'ud-meters', flexDirection: 'row', columnGap: 1, children: row1 })]

    const leanChips = S.tips.map((tip) => Button({
      key: 'ud-lean-' + tip.id,
      label: '▶ ' + tip.command,
      onPress: async () => {
        S.tips = S.tips.filter((x) => x.id !== tip.id)
        await fillPrompt($, tip.command)
        redraw()
      },
    }))

    const promptChips = S.trayOpen
      ? chips(S.lang).map((c) => Button({
        key: 'ud-chip-' + c.id,
        label: c.label,
        onPress: async () => {
          S.trayOpen = false
          await fillPrompt($, c.text)
          redraw()
        },
      }))
      : []

    if (leanChips.length || promptChips.length) {
      rows.push(Box({ key: 'ud-chips', flexDirection: 'row', columnGap: 1, flexWrap: 'wrap', children: [...leanChips, ...promptChips] }))
    }
    if (rows.length > e.props.maxRows) rows.length = Math.max(1, e.props.maxRows)
    return Box({ flexDirection: 'column', children: rows })
  })
}
