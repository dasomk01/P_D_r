"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useLive, must } from "@/lib/live";
import { supabase } from "@/lib/supabase/client";
import { getGoals } from "@/lib/queries";
import { goalProgress, inLane, lanes } from "@/lib/plans";
import type { PlanItem } from "@/lib/types";
import { useStudio } from "@/components/studio-context";
import { Bar, GoalForm, GoalRow, LaneHeader } from "@/components/plans/parts";
import { Loading, PageHeader } from "@/components/ui";

export default function YearPage() {
  const { year: y } = useParams<{ year: string }>();
  const year = Number(y);
  const { members, projects } = useStudio();
  const { data, reload } = useLive(
    `goals:${year}`,
    async () => {
      const [goals, items] = await Promise.all([
        getGoals(year),
        supabase()
          .from("plan_items")
          .select("id,goal_id,done,month")
          .gte("month", `${year}-01`)
          .lte("month", `${year}-12`)
          .then((r) => must(r) as PlanItem[]),
      ]);
      return { goals, items };
    },
    ["goals", "plan_items"],
  );
  if (!Number.isInteger(year)) return <p className="py-20 text-center text-muted">잘못된 연도입니다.</p>;
  if (!data) return <Loading />;
  const ls = lanes(members, projects);
  const active = data.goals.filter((g) => g.status !== "dropped");
  const pcts = active.map((g) => goalProgress(g, data.items)).filter((p): p is number => p !== null);
  const overall = pcts.length ? Math.round(pcts.reduce((a, b) => a + b, 0) / pcts.length) : 0;

  return (
    <div>
      <PageHeader
        eyebrow="Our year"
        title={
          <>
            {year} <em className="text-rose-deep">신년 계획</em>
          </>
        }
        sub="각자의 목표, 둘이 함께할 목표, 인스타 계정 목표를 세우고 서로 볼 수 있어요. 숫자 목표는 진행 값을 적으면, 그 외에는 월간 할 일을 연결하면 진행률이 올라가요."
        actions={
          <div className="flex items-center gap-3 text-sm">
            <Link className="text-muted hover:text-navy" href={`/plans/year/${year - 1}`}>
              ← {year - 1}
            </Link>
            <Link className="text-muted hover:text-navy" href={`/plans/year/${year + 1}`}>
              {year + 1} →
            </Link>
          </div>
        }
      />
      <div className="mb-8 flex items-center gap-4">
        <span className="display text-4xl text-navy">{overall}%</span>
        <div className="flex-1">
          <Bar pct={overall} tone="rose" />
          <p className="mt-1 text-xs text-muted">
            목표 {active.length}개 중 달성 {active.filter((g) => g.status === "done").length}개
          </p>
        </div>
      </div>
      <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-4">
        {ls.map((lane) => {
          const goals = inLane(data.goals, lane);
          return (
            <section key={lane.key} className="card p-4" data-testid={`year-lane-${lane.key}`}>
              <LaneHeader lane={lane} right={<span className="text-xs text-muted">{goals.filter((g) => g.status !== "dropped").length}개</span>} />
              <ul className="space-y-2">
                {goals.map((g) => (
                  <GoalRow key={g.id + g.updated_at} goal={g} items={data.items} onChanged={reload} />
                ))}
              </ul>
              {goals.length === 0 && <p className="py-3 text-center text-xs text-muted">아직 목표가 없어요</p>}
              <GoalForm lane={lane} year={year} onSaved={reload} />
            </section>
          );
        })}
      </div>
    </div>
  );
}
