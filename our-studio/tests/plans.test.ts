import { test } from "node:test";
import assert from "node:assert/strict";
import { addMonths, carryOver, daysLeftInMonth, goalProgress, inLane, isMonth, lanes, progress } from "../src/lib/plans.ts";

test("달 계산", () => {
  assert.equal(addMonths("2026-12", 1), "2027-01");
  assert.equal(addMonths("2027-01", -1), "2026-12");
  assert.equal(addMonths("2027-03", -14), "2026-01");
  assert.ok(isMonth("2027-01") && !isMonth("2027-13") && !isMonth("2027-1"));
  assert.equal(daysLeftInMonth("2027-02-26"), 2);
});

test("달성률", () => {
  assert.deepEqual(progress([{ done: true }, { done: false }, { done: true }]), { done: 2, total: 3, pct: 67 });
  assert.deepEqual(progress([]), { done: 0, total: 0, pct: 0 });
});

test("목표 진행률: 숫자 목표 / 연결 항목 / 완료", () => {
  const g = { id: "g", status: "active", target_value: 1000, current_value: 250 } as never;
  assert.equal(goalProgress(g, []), 25);
  const g2 = { id: "g2", status: "active", target_value: null, current_value: null } as never;
  assert.equal(goalProgress(g2, [{ goal_id: "g2", done: true }, { goal_id: "g2", done: false }] as never), 50);
  assert.equal(goalProgress(g2, []), null);
  assert.equal(goalProgress({ ...(g2 as object), status: "done" } as never, []), 100);
});

test("칸 나누기: 각자 · 함께 · 계정", () => {
  const ls = lanes([{ user_id: "a", display_name: "토끼" }, { user_id: "b", display_name: "곰" }], [{ id: "med-toon", name: "TOON" }]);
  assert.deepEqual(ls.map((l) => l.key), ["p:a", "p:b", "shared", "a:med-toon"]);
  const rows = [
    { scope: "personal", owner: "a", project_id: null },
    { scope: "personal", owner: "b", project_id: null },
    { scope: "shared", owner: null, project_id: null },
    { scope: "account", owner: null, project_id: "med-toon" },
  ];
  assert.equal(inLane(rows, ls[0]).length, 1);
  assert.equal(inLane(rows, ls[3]).length, 1);
});

test("못 끝낸 항목 이월 (중복 제외)", () => {
  const prev = [
    { scope: "shared", owner: null, project_id: null, goal_id: null, title: "여행 예약", done: false },
    { scope: "shared", owner: null, project_id: null, goal_id: null, title: "끝난 것", done: true },
    { scope: "personal", owner: "a", project_id: null, goal_id: "g", title: "운동 12회", done: false },
  ] as never[];
  const cur = [{ scope: "shared", owner: null, project_id: null, title: "여행 예약" }] as never[];
  const out = carryOver(prev, cur, "2027-02");
  assert.deepEqual(out.map((o) => o.title), ["운동 12회"]);
  assert.equal(out[0].month, "2027-02");
});
