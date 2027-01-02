"use client";

import { useEffect, useState } from "react";
import { supabase } from "@/lib/supabase/client";
import { signedUrl } from "@/lib/storage";
import { goalProgress, inLane, progress, type Lane } from "@/lib/plans";
import type { Goal, MonthPhoto, PlanItem } from "@/lib/types";
import { Avatar, Button, ErrorNote } from "../ui";
import { useStudio } from "../studio-context";

export function Bar({ pct, tone = "navy" }: { pct: number | null; tone?: "navy" | "rose" }) {
  return (
    <div className="h-1.5 w-full overflow-hidden rounded-full bg-cream" role="progressbar" aria-valuenow={pct ?? 0} aria-valuemin={0} aria-valuemax={100}>
      <div className={`h-full rounded-full ${tone === "rose" ? "bg-rose-deep" : "bg-navy"} transition-all`} style={{ width: `${pct ?? 0}%` }} />
    </div>
  );
}

export function LaneHeader({ lane, right }: { lane: Lane; right?: React.ReactNode }) {
  const { memberById } = useStudio();
  return (
    <div className="mb-3 flex items-center justify-between gap-2">
      <p className="flex items-center gap-2 text-sm font-medium text-navy">
        {lane.owner ? <Avatar member={memberById(lane.owner)} size={20} /> : <span className="text-base">{lane.scope === "shared" ? "💞" : "📷"}</span>}
        {lane.label}
      </p>
      {right}
    </div>
  );
}

/** 한 칸(각자/함께/계정)의 월간 체크리스트 */
export function Checklist({
  lane,
  items,
  month,
  goals,
  onChanged,
  compact,
}: {
  lane: Lane;
  items: PlanItem[];
  month: string;
  goals: Goal[];
  onChanged: () => void;
  compact?: boolean;
}) {
  const { memberById } = useStudio();
  // 누르는 즉시 체크되도록 (저장·동기화가 끝나면 서버 값으로 맞춰짐)
  const [optimistic, setOptimistic] = useState<Record<string, boolean>>({});
  const mine = inLane(items, lane).map((i) => (i.id in optimistic && optimistic[i.id] !== i.done ? { ...i, done: optimistic[i.id] } : i));
  const laneGoals = inLane(goals, lane).filter((g) => g.status !== "dropped");
  const [title, setTitle] = useState("");
  const [goalId, setGoalId] = useState("");
  const [error, setError] = useState<string | null>(null);
  const p = progress(mine);

  async function add() {
    if (!title.trim()) return;
    setError(null);
    const { error } = await supabase()
      .from("plan_items")
      .insert({ month, scope: lane.scope, owner: lane.owner, project_id: lane.project_id, goal_id: goalId || null, title: title.trim() });
    if (error) return setError(error.message);
    setTitle("");
    onChanged();
  }

  return (
    <div className="card p-4" data-testid={`lane-${lane.key}`}>
      <LaneHeader lane={lane} right={<span className="text-xs text-muted">{p.total ? `${p.done}/${p.total} · ${p.pct}%` : "비어 있음"}</span>} />
      <Bar pct={p.pct} tone={lane.scope === "personal" ? "navy" : "rose"} />
      <ul className="mt-3 space-y-1.5">
        {mine.map((i) => (
          <li key={i.id} className="group flex items-start gap-2 text-sm">
            <input
              type="checkbox"
              className="mt-1 h-4 w-4 accent-[var(--navy)]"
              checked={i.done}
              aria-label={i.title}
              onChange={async () => {
                const next = !i.done;
                setOptimistic((o) => ({ ...o, [i.id]: next }));
                const { error } = await supabase().from("plan_items").update({ done: next }).eq("id", i.id);
                if (error) {
                  setError(error.message);
                  setOptimistic((o) => ({ ...o, [i.id]: !next }));
                }
                onChanged();
              }}
            />
            <span className={`flex-1 ${i.done ? "text-muted line-through" : ""}`}>
              {i.title}
              {i.goal_id && !compact && <span className="ml-1.5 text-[0.68rem] text-rose-deep">↳ {goals.find((g) => g.id === i.goal_id)?.title}</span>}
              {i.done && i.done_by && lane.scope !== "personal" && !compact && (
                <span className="ml-1.5 inline-flex translate-y-0.5">
                  <Avatar member={memberById(i.done_by)} size={14} />
                </span>
              )}
            </span>
            {!compact && (
              <button
                className="text-xs text-muted opacity-0 hover:text-danger group-hover:opacity-100 focus:opacity-100"
                aria-label="삭제"
                onClick={async () => {
                  await supabase().from("plan_items").delete().eq("id", i.id);
                  onChanged();
                }}
              >
                ×
              </button>
            )}
          </li>
        ))}
      </ul>
      <form
        className="mt-3 flex gap-1.5"
        onSubmit={(e) => {
          e.preventDefault();
          void add();
        }}
      >
        <input className="input !py-1.5 !text-sm" placeholder="+ 할 일 추가" value={title} onChange={(e) => setTitle(e.target.value)} aria-label={`${lane.label} 할 일`} />
        {!compact && laneGoals.length > 0 && (
          <select className="input !w-28 !py-1.5 !text-xs" value={goalId} onChange={(e) => setGoalId(e.target.value)} aria-label="연결할 목표">
            <option value="">목표 없음</option>
            {laneGoals.map((g) => (
              <option key={g.id} value={g.id}>
                {g.title}
              </option>
            ))}
          </select>
        )}
        <Button size="sm" type="submit" disabled={!title.trim()}>
          추가
        </Button>
      </form>
      <ErrorNote error={error} />
    </div>
  );
}

export function GoalRow({ goal, items, onChanged }: { goal: Goal; items: PlanItem[]; onChanged: () => void }) {
  const pct = goalProgress(goal, items);
  const [editing, setEditing] = useState(false);
  const [cur, setCur] = useState(goal.current_value?.toString() ?? "");
  return (
    <li className={`rounded-[3px] border hairline p-3 ${goal.status === "dropped" ? "opacity-50" : ""}`} data-testid="goal">
      <div className="flex items-start justify-between gap-2">
        <div className="min-w-0">
          <p className={`text-sm font-medium ${goal.status === "done" ? "text-ok" : "text-navy"}`}>
            {goal.status === "done" && "✓ "}
            {goal.title}
          </p>
          {goal.category && <span className="text-[0.68rem] text-rose-deep">#{goal.category}</span>}
          {goal.description && <p className="mt-0.5 text-xs text-muted">{goal.description}</p>}
        </div>
        <div className="flex shrink-0 gap-2 text-[0.7rem] text-muted">
          <button
            className="hover:text-ok"
            onClick={async () => {
              await supabase().from("goals").update({ status: goal.status === "done" ? "active" : "done" }).eq("id", goal.id);
              onChanged();
            }}
          >
            {goal.status === "done" ? "되돌리기" : "달성!"}
          </button>
          <button
            className="hover:text-danger"
            onClick={async () => {
              if (!confirm(`'${goal.title}' 목표를 삭제할까요? 연결된 월간 할 일은 남아요.`)) return;
              await supabase().from("goals").delete().eq("id", goal.id);
              onChanged();
            }}
          >
            삭제
          </button>
        </div>
      </div>
      {pct !== null && (
        <div className="mt-2 flex items-center gap-2">
          <Bar pct={pct} tone="rose" />
          <span className="w-9 text-right text-[0.7rem] text-muted">{pct}%</span>
        </div>
      )}
      {goal.target_value ? (
        <div className="mt-1.5 flex items-center gap-1.5 text-xs text-muted">
          {editing ? (
            <form
              className="flex items-center gap-1.5"
              onSubmit={async (e) => {
                e.preventDefault();
                await supabase().from("goals").update({ current_value: cur === "" ? null : Number(cur) }).eq("id", goal.id);
                setEditing(false);
                onChanged();
              }}
            >
              <input className="input !w-24 !py-1 !text-xs" type="number" value={cur} onChange={(e) => setCur(e.target.value)} autoFocus aria-label="현재 값" />
              <span>
                / {goal.target_value} {goal.unit}
              </span>
              <button className="text-navy underline" type="submit">
                저장
              </button>
            </form>
          ) : (
            <button className="hover:text-navy" onClick={() => setEditing(true)}>
              지금 {goal.current_value ?? 0} / {goal.target_value} {goal.unit} · 수정
            </button>
          )}
        </div>
      ) : null}
    </li>
  );
}

export function GoalForm({ lane, year, onSaved }: { lane: Lane; year: number; onSaved: () => void }) {
  const [open, setOpen] = useState(false);
  const [t, setT] = useState({ title: "", category: "", description: "", target: "", unit: "" });
  const [error, setError] = useState<string | null>(null);
  if (!open)
    return (
      <button className="mt-2 w-full rounded-[3px] border border-dashed border-muted/40 py-2 text-xs text-muted hover:border-navy hover:text-navy" onClick={() => setOpen(true)}>
        + 목표 추가
      </button>
    );
  return (
    <form
      className="mt-2 space-y-2 rounded-[3px] bg-cream/50 p-3"
      onSubmit={async (e) => {
        e.preventDefault();
        setError(null);
        const { error } = await supabase()
          .from("goals")
          .insert({
            year,
            scope: lane.scope,
            owner: lane.owner,
            project_id: lane.project_id,
            title: t.title.trim(),
            category: t.category.trim(),
            description: t.description.trim(),
            target_value: t.target ? Number(t.target) : null,
            current_value: t.target ? 0 : null,
            unit: t.unit.trim(),
          });
        if (error) return setError(error.message);
        setT({ title: "", category: "", description: "", target: "", unit: "" });
        setOpen(false);
        onSaved();
      }}
    >
      <input className="input !text-sm" required placeholder="목표 (예: 해부학 A 받기)" value={t.title} onChange={(e) => setT({ ...t, title: e.target.value })} autoFocus aria-label="목표" />
      <input className="input !text-sm" placeholder="분야 (공부·건강·돈·여행…)" value={t.category} onChange={(e) => setT({ ...t, category: e.target.value })} aria-label="분야" />
      <textarea className="input !text-sm" rows={2} placeholder="메모 (선택)" value={t.description} onChange={(e) => setT({ ...t, description: e.target.value })} aria-label="메모" />
      <div className="flex gap-2">
        <input className="input !text-sm" type="number" placeholder="숫자 목표 (선택)" value={t.target} onChange={(e) => setT({ ...t, target: e.target.value })} aria-label="숫자 목표" />
        <input className="input !w-24 !text-sm" placeholder="단위" value={t.unit} onChange={(e) => setT({ ...t, unit: e.target.value })} aria-label="단위" />
      </div>
      <ErrorNote error={error} />
      <div className="flex justify-end gap-2">
        <Button size="sm" variant="ghost" type="button" onClick={() => setOpen(false)}>
          취소
        </Button>
        <Button size="sm" type="submit" disabled={!t.title.trim()}>
          저장
        </Button>
      </div>
    </form>
  );
}

export function PhotoImg({ photo, className = "" }: { photo: MonthPhoto; className?: string }) {
  const [url, setUrl] = useState<string | null>(null);
  const path = photo.thumb_path ?? photo.storage_path;
  useEffect(() => {
    let alive = true;
    signedUrl(path)
      .then((u) => alive && setUrl(u))
      .catch(() => alive && setUrl(null));
    return () => {
      alive = false;
    };
  }, [path]);
  // eslint-disable-next-line @next/next/no-img-element -- signed private URLs
  return url ? <img src={url} alt={photo.caption || "이달의 사진"} className={`bg-cream object-cover ${className}`} /> : <div className={`animate-pulse bg-cream ${className}`} />;
}
