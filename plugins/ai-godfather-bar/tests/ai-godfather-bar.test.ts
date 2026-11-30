import { expect, mock, test } from 'claude-code/testing'

const BAND = {
  plugin: 'ai-godfather-bar',
  component: 'AbovePrompt',
  viewport: { columns: 120, rows: 40 },
  props: {
    hasSurvey: false,
    isCollapsed: false,
    isWorking: false,
    maxRows: 6,
    bodyColumns: 110,
    scroll: { offset: 0, bodyRows: 6 },
    view: {},
  },
} as const

const NOW = Date.parse('2026-11-25T10:00:00Z')

function measure(fiveHour: number, contextTokens = 50_000) {
  return {
    context: { tokens: contextTokens, window: 200_000, percent: (contextTokens / 200_000) * 100 },
    rateLimits: [
      { kind: 'five_hour', percentUsed: fiveHour, resetsAt: '2026-11-25T12:30:00Z' },
      { kind: 'seven_day', percentUsed: 12, resetsAt: '2026-11-29T09:30:00Z' },
    ],
    changed: ['context', 'rateLimits'],
  }
}

function quiet(on, toasts: string[] = []) {
  mock.clock(on, { now: NOW })
  on('ui.toast', ($, e) => { toasts.push(String(e.text)); return { value: undefined } })
  on('ui.status', () => ({ value: undefined }))
  on('fs.write', () => ({ value: undefined }))
  on('session.measure', ($, e) => ({ changed: e.changed }))
}

test('the band shows the 5-hour, weekly and context meters', async ($, on) => {
  quiet(on)
  await $.session.measure(measure(32))
  const ui = await $.ui.mount({ ...BAND, surface: 'terminal' })
  expect(await ui.find({ type: 'Text', text: /^5h .* 32% ↻2h 30m$/ })).toBeDefined()
  expect(await ui.find({ type: 'Text', text: /^7d .* 12%/ })).toBeDefined()
  expect(await ui.find({ type: 'Text', text: 'ctx 25%' })).toBeDefined()
})

test('pressing a tip chip puts its text in the prompt box, without sending it', async ($, on) => {
  quiet(on)
  const filled: string[] = []
  on('prompt.fill', ($, e) => { filled.push(e.text); return { isFilled: true } })
  on('prompt.submit', () => { throw new Error('must not send') })
  const ui = await $.ui.mount({ ...BAND, surface: 'desktop' })
  await ui.press({ key: 'ud-tips' })
  await ui.press({ key: 'ud-chip-handoff' })
  expect(filled.length).toBe(1)
  expect(filled[0]).toMatch(/handoff/)
})

test('the tips tray opens by itself once a limit passes 80%', async ($, on) => {
  const toasts: string[] = []
  quiet(on, toasts)
  await $.session.measure(measure(86))
  const ui = await $.ui.mount({ ...BAND, surface: 'terminal' })
  expect(await ui.find({ key: 'ud-chip-handoff' })).toBeDefined()
  expect(toasts.some((x) => x.includes('80%') || x.includes('86%'))).toBe(true)
})

test('a big context after a turn gives a /compact chip', async ($, on) => {
  const toasts: string[] = []
  quiet(on, toasts)
  const filled: string[] = []
  on('prompt.fill', ($, e) => { filled.push(e.text); return { isFilled: true } })
  on('turn.complete', () => ({ text: '' }))
  await $.session.measure(measure(20, 160_000))
  await $.turn.complete({ turnId: 't1', answer: 'ok', durationMs: 10, isAborted: false, usage: null })
  expect(toasts.some((x) => x.includes('/compact'))).toBe(true)
  const ui = await $.ui.mount({ ...BAND, surface: 'terminal' })
  await ui.press({ key: 'ud-lean-compact' })
  expect(filled).toEqual(['/compact'])
})

const BIG = Array.from({ length: 900 }, (_, i) => (i === 450 ? 'FAIL test_login' : `ok line ${i}`)).join('\n')

test('suggest mode leaves long Bash output alone', async ($, on) => {
  quiet(on)
  on('store.set', () => ({ value: undefined }))
  on('classic.PostToolUse', () => ({}))
  await $.command.run({ command: 'lean', args: 'suggest' })
  const r = await $.classic.PostToolUse({ tool_name: 'Bash', tool_response: { stdout: BIG, stderr: '', interrupted: false, isImage: false } })
  expect(r.updatedToolOutput).toBeUndefined()
})

test('auto mode trims long Bash output, keeps the failure and saves the full copy', async ($, on) => {
  const writes: string[] = []
  mock.clock(on, { now: NOW })
  on('ui.toast', () => ({ value: undefined }))
  on('ui.status', () => ({ value: undefined }))
  on('store.set', () => ({ value: undefined }))
  on('fs.write', ($, e) => { writes.push(e.path); return { value: undefined } })
  on('fs.list', () => ({ value: [] }))
  on('classic.PostToolUse', () => ({}))
  await $.command.run({ command: 'lean', args: 'auto' })
  const r = await $.classic.PostToolUse({ tool_name: 'Bash', tool_response: { stdout: BIG, stderr: 'warn: x', interrupted: false, isImage: false, extraField: 1 } })
  const out = r.updatedToolOutput.stdout as string
  expect(out).toContain('FAIL test_login')
  expect(out).toContain('routine lines hidden')
  expect(out.split('\n').length < 200).toBe(true)
  expect(r.updatedToolOutput.interrupted).toBe(false)
  expect(Object.keys(r.updatedToolOutput).sort()).toEqual(['interrupted', 'isImage', 'stderr', 'stdout'])
  expect(r.updatedToolOutput.stderr).toBe('warn: x')
})

test('/lean with no mode explains the modes and prints nothing for Claude', async ($, on) => {
  const toasts: string[] = []
  quiet(on, toasts)
  const r = await $.command.run({ command: 'lean', args: '' })
  expect(r).toEqual({})
  expect(toasts[0]).toMatch(/suggest/)
})

test('the coach chip opens the skill with a ready start in the prompt box', async ($, on) => {
  quiet(on)
  const filled: string[] = []
  on('prompt.fill', ($, e) => { filled.push(e.text); return { isFilled: true } })
  const ui = await $.ui.mount({ ...BAND, surface: 'terminal' })
  await ui.press({ key: 'ud-tips' })
  await ui.press({ key: 'ud-chip-coach' })
  expect(filled[0]).toMatch(/^\/ai-godfather:ai-godfather /)
})
