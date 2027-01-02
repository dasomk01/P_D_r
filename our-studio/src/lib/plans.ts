import type { Goal, PlanItem } from "./types";

/** 'YYYY-MM' 달 계산 (시간대와 무관한 순수 문자열 계산) */
export function monthOf(isoDate: string): string {
  return isoDate.slice(0, 7);
}

export function addMonths(month: string, n: number): string {
  const [y, m] = month.split("-").map(Number);
  const idx = y * 12 + (m - 1) + n;
  return `${Math.floor(idx / 12)}-${String((idx % 12) + 1).padStart(2, "0")}`;
}

export function isMonth(s: string | undefined | null): s is string {
  return !!s && /^\d{4}-(0[1-9]|1[0-2])$/.test(s);
}

export function monthLabel(month: string): string {
  const [y, m] = month.split("-").map(Number);
  return `${y}년 ${m}월`;
}

export function daysLeftInMonth(todayIso: string): number {
  const [y, m, d] = todayIso.split("-").map(Number);
  const last = new Date(Date.UTC(y, m, 0)).getUTCDate();
  return last - d;
}

export interface Progress {
  done: number;
  total: number;
  pct: number;
}

export function progress(items: Pick<PlanItem, "done">[]): Progress {
  const total = items.length;
  const done = items.filter((i) => i.done).length;
  return { done, total, pct: total ? Math.round((done / total) * 100) : 0 };
}

/** 목표 진행률: 숫자 목표면 current/target, 아니면 연결된 월간 항목 달성률, 완료 표시면 100 */
export function goalProgress(goal: Goal, items: PlanItem[]): number | null {
  if (goal.status === "done") return 100;
  if (goal.target_value && goal.target_value > 0 && goal.current_value != null) {
    return Math.max(0, Math.min(100, Math.round((goal.current_value / goal.target_value) * 100)));
  }
  const linked = items.filter((i) => i.goal_id === goal.id);
  return linked.length ? progress(linked).pct : null;
}

export type Lane = { key: string; scope: Goal["scope"]; owner: string | null; project_id: string | null; label: string };

/** 화면에 그릴 칸: 각자(멤버 수만큼) → 함께 → 계정(프로젝트별) */
export function lanes(members: { user_id: string; display_name: string }[], projects: { id: string; name: string }[]): Lane[] {
  return [
    ...members.map((m) => ({ key: `p:${m.user_id}`, scope: "personal" as const, owner: m.user_id, project_id: null, label: m.display_name })),
    { key: "shared", scope: "shared" as const, owner: null, project_id: null, label: "함께" },
    ...projects.map((p) => ({ key: `a:${p.id}`, scope: "account" as const, owner: null, project_id: p.id, label: p.name })),
  ];
}

export function inLane<T extends { scope: string; owner: string | null; project_id: string | null }>(rows: T[], lane: Lane): T[] {
  return rows.filter(
    (r) =>
      r.scope === lane.scope &&
      (lane.scope !== "personal" || r.owner === lane.owner) &&
      (lane.scope !== "account" || r.project_id === lane.project_id),
  );
}

/** 지난달에 못 끝낸 항목을 이번 달로 가져올 때 만들 행 (중복 제목은 건너뜀) */
export function carryOver(prev: PlanItem[], current: PlanItem[], month: string) {
  const key = (i: Pick<PlanItem, "scope" | "owner" | "project_id" | "title">) => `${i.scope}|${i.owner}|${i.project_id}|${i.title.trim()}`;
  const have = new Set(current.map(key));
  return prev
    .filter((i) => !i.done && !have.has(key(i)))
    .map((i) => ({ month, scope: i.scope, owner: i.owner, project_id: i.project_id, goal_id: i.goal_id, title: i.title }));
}
