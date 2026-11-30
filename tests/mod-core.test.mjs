import { test } from 'node:test'
import assert from 'node:assert/strict'
import {
  bar, untilText, meterSegments, newAlerts, trimText, pickLang, snapshot, turnTips, cooled,
  normalizeMode, switchMessage, chips, lineCount,
} from '../plugins/ai-godfather-bar/hooks/core.mjs'

const NOW = Date.parse('2026-11-25T10:00:00Z')

test('bar clamps and fills', () => {
  assert.equal(bar(0, 4), '░░░░')
  assert.equal(bar(50, 4), '▓▓░░')
  assert.equal(bar(250, 4), '▓▓▓▓')
  assert.equal(bar('x', 4), '░░░░')
})

test('untilText formats minutes, hours and days', () => {
  assert.equal(untilText(NOW + 5 * 60000, NOW), '5m')
  assert.equal(untilText(NOW + 125 * 60000, NOW), '2h 05m')
  assert.equal(untilText(NOW + 50 * 3600000, NOW), '2d 2h')
  assert.equal(untilText(NOW - 1, NOW), '')
  assert.equal(untilText(NaN, NOW), '')
})

test('meterSegments shows only what exists', () => {
  assert.deepEqual(meterSegments(null, NOW), [])
  const segs = meterSegments({
    rateLimits: [{ kind: 'seven_day', percentUsed: 90 }, { kind: 'spend_limit', percentUsed: 10 }],
    context: { percent: 12.4 },
    promptCache: { isWarm: true, expiresAt: NOW + 42 * 60000 },
  }, NOW, 4)
  assert.deepEqual(segs.map((s) => s.text), ['7d ▓▓▓▓ 90%', 'ctx 12%', 'cache 42m'])
  assert.equal(segs[0].color, 'error')
})

test('newAlerts fires once per threshold per window', () => {
  const w = [{ kind: 'five_hour', percentUsed: 82, resetsAt: 'r1' }]
  const a = newAlerts(w, {})
  assert.equal(a.alerts.length, 1)
  assert.equal(newAlerts(w, a.sent).alerts.length, 0)
  const b = newAlerts([{ kind: 'five_hour', percentUsed: 96, resetsAt: 'r1' }], a.sent)
  assert.equal(b.alerts[0].threshold, 95)
  assert.equal(newAlerts([{ kind: 'five_hour', percentUsed: 82, resetsAt: 'r2' }], b.sent).alerts.length, 1)
})

test('trimText keeps head, tail and errors; leaves short output alone', () => {
  const short = Array.from({ length: 100 }, (_, i) => `l${i}`).join('\n')
  assert.equal(trimText(short).dropped, 0)
  const big = Array.from({ length: 900 }, (_, i) => (i === 300 ? 'Traceback (most recent call last)' : `l${i}`)).join('\n')
  const r = trimText(big)
  assert.ok(r.dropped > 700)
  assert.match(r.text, /Traceback/)
  assert.match(r.text, /^l0\n/)
  assert.match(r.text, /l899$/)
})

test('pickLang, normalizeMode, lineCount', () => {
  assert.equal(pickLang('arabic'), 'ar')
  assert.equal(pickLang('', 'ar_EG.UTF-8'), 'ar')
  assert.equal(pickLang(undefined, 'en_US.UTF-8'), 'en')
  assert.equal(pickLang(), 'en')
  assert.equal(normalizeMode(' AUTO '), 'auto')
  assert.equal(normalizeMode('fast'), null)
  assert.equal(lineCount(''), 0)
  assert.equal(lineCount('a\nb'), 2)
})

test('snapshot matches the desktop widget format', () => {
  const s = snapshot([{ kind: 'five_hour', percentUsed: 40, resetsAt: '2026-11-25T12:00:00Z' }], NOW)
  assert.deepEqual(s, { updated_at: NOW / 1000, source: 'ai-godfather-mod', windows: [{ key: 'five_hour', pct: 40, resets_at: Date.parse('2026-11-25T12:00:00Z') / 1000 }] })
  assert.equal(snapshot([], NOW), null)
})

test('turnTips and cooldown', () => {
  assert.deepEqual(turnTips({ contextTokens: 10_000, effort: 'medium' }, 'en'), [])
  const tips = turnTips({ contextTokens: 160_000, effort: 'max' }, 'en')
  assert.deepEqual(tips.map((x) => x.command), ['/compact', '/effort medium'])
  assert.equal(cooled({ compact: NOW - 60_000 }, 'compact', NOW), false)
  assert.equal(cooled({ compact: NOW - 31 * 60_000 }, 'compact', NOW), true)
})

test('switchMessage only for a warm, big cache', () => {
  assert.equal(switchMessage({ prompt_cache_warm: false, context_tokens: 90_000 }, 'en'), null)
  assert.equal(switchMessage({ prompt_cache_warm: true, context_tokens: 1_000 }, 'en'), null)
  assert.match(switchMessage({ prompt_cache_warm: true, context_tokens: 90_000, estimated_cache_write_usd: 0.5 }, 'en'), /90k tokens \(≈\$0\.50/)
})

test('chips exist in both languages', () => {
  for (const lang of ['en', 'ar']) {
    const c = chips(lang)
    assert.equal(c.length, 5)
    for (const x of c) assert.ok(x.label && x.text.length > 20)
  }
})
