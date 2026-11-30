// Run: node --test tests/
const test = require("node:test");
const assert = require("node:assert");
const Core = require("../extension/usage-core.js");

const sample = {
  five_hour: { utilization: 42.4, resets_at: "2030-01-01T10:00:00Z" },
  seven_day: { utilization: 91, resets_at: "2030-01-05T10:00:00Z" },
  seven_day_opus: { utilization: 10 },
};

test("parseUsage reads both windows and ignores others", () => {
  const w = Core.parseUsage(sample);
  assert.deepStrictEqual(w.map((x) => x.key), ["five_hour", "seven_day"]);
  assert.strictEqual(w[0].pct, 42.4);
  assert.strictEqual(w[0].resetsAt, Date.parse("2030-01-01T10:00:00Z"));
});

test("parseUsage handles missing, null and garbage", () => {
  assert.strictEqual(Core.parseUsage(null), null);
  assert.strictEqual(Core.parseUsage({}), null);
  assert.strictEqual(Core.parseUsage({ five_hour: null }), null);
  assert.strictEqual(Core.parseUsage({ five_hour: { utilization: "x" } }), null);
  const w = Core.parseUsage({ five_hour: { utilization: 150, resets_at: "nope" } });
  assert.strictEqual(w[0].pct, 100);
  assert.strictEqual(w[0].resetsAt, null);
});

test("parseUsage accepts epoch seconds and used_percentage", () => {
  const w = Core.parseUsage({ seven_day: { used_percentage: 5, resets_at: 1900000000 } });
  assert.strictEqual(w[0].resetsAt, 1900000000 * 1000);
});

test("extractUuid handles raw, encoded and quoted cookie values", () => {
  const u = "91012d09-e48b-438e-a489-1bebfd8fa6f9";
  assert.strictEqual(Core.extractUuid(u), u);
  assert.strictEqual(Core.extractUuid(encodeURIComponent(`"${u}"`)), u);
  assert.strictEqual(Core.extractUuid(u.toUpperCase()), u);
  assert.strictEqual(Core.extractUuid("nope"), null);
  assert.strictEqual(Core.extractUuid(null), null);
  assert.strictEqual(Core.extractUuid("%E0%A4%A"), null); // bad encoding doesn't throw
});

test("suggestions: five chips (coach first), urgent only at 80%+, Arabic when browser is Arabic", () => {
  let s = Core.suggestions([{ key: "five_hour", pct: 40 }], "en-US");
  assert.deepStrictEqual(s.list.map((c) => c.id), ["coach", "handoff", "concise", "check", "tighten"]);
  assert.strictEqual(s.urgent, null);
  s = Core.suggestions([{ key: "five_hour", pct: 40 }, { key: "seven_day", pct: 91.4 }], "en");
  assert.strictEqual(s.urgent.id, "handoff");
  assert.match(s.urgent.note, /91% of your weekly limit/);
  s = Core.suggestions([{ key: "five_hour", pct: 85 }], "ar-EG");
  assert.strictEqual(s.list[1].label, "ابدأ شات جديد");
  assert.match(s.urgent.note, /85%/);
  assert.strictEqual(Core.suggestions(null, "en").urgent, null);
});

test("bar and level", () => {
  assert.strictEqual(Core.bar(0), "░".repeat(10));
  assert.strictEqual(Core.bar(100), "▓".repeat(10));
  assert.strictEqual(Core.level(10), "ok");
  assert.strictEqual(Core.level(70), "warn");
  assert.strictEqual(Core.level(90), "high");
});

test("formatReset", () => {
  const now = 0;
  assert.strictEqual(Core.formatReset(30 * 60000, now), "30m");
  assert.strictEqual(Core.formatReset(125 * 60000, now), "2h 5m");
  assert.strictEqual(Core.formatReset(3 * 86400000 + 3600000, now), "3d 1h");
  assert.strictEqual(Core.formatReset(null, now), "");
  assert.strictEqual(Core.formatReset(-1, now), "");
});

test("newAlerts fires once per threshold per window period", () => {
  const w = [{ key: "five_hour", label: "5h", pct: 82, resetsAt: 1000 }];
  let r = Core.newAlerts(w, {});
  assert.strictEqual(r.alerts.length, 1);
  assert.strictEqual(r.alerts[0].threshold, 80);
  r = Core.newAlerts(w, r.sent);
  assert.strictEqual(r.alerts.length, 0);
  r = Core.newAlerts([{ ...w[0], pct: 96 }], r.sent);
  assert.strictEqual(r.alerts[0].threshold, 95);
  // new window period (different reset) starts over
  r = Core.newAlerts([{ ...w[0], pct: 55, resetsAt: 9999 }], r.sent);
  assert.strictEqual(r.alerts[0].threshold, 50);
});
