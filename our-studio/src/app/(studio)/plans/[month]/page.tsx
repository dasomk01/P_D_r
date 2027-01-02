"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useState } from "react";
import { useLive } from "@/lib/live";
import { supabase } from "@/lib/supabase/client";
import { getGoals, getPlanItems } from "@/lib/queries";
import { addMonths, carryOver, isMonth, lanes, monthLabel, progress } from "@/lib/plans";
import { useStudio } from "@/components/studio-context";
import { Bar, Checklist } from "@/components/plans/parts";
import { Button, ErrorNote, Loading, PageHeader } from "@/components/ui";

export default function MonthPage() {
  const { month } = useParams<{ month: string }>();
  const { members, projects } = useStudio();
  const prev = isMonth(month) ? addMonths(month, -1) : "";
  const [msg, setMsg] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const { data, reload } = useLive(
    `month:${month}`,
    async () => {
      const [items, goals] = await Promise.all([getPlanItems([month, prev]), getGoals(Number(month.slice(0, 4)))]);
      return { items: items.filter((i) => i.month === month), prevItems: items.filter((i) => i.month === prev), goals };
    },
    ["plan_items", "goals"],
  );
  if (!isMonth(month)) return <p className="py-20 text-center text-muted">잘못된 달입니다.</p>;
  if (!data) return <Loading />;
  const ls = lanes(members, projects);
  const all = progress(data.items);
  const carry = carryOver(data.prevItems, data.items, month);

  return (
    <div>
      <PageHeader
        eyebrow="Monthly plan"
        title={
          <>
            {monthLabel(month)} <em className="text-rose-deep">계획</em>
          </>
        }
        sub="이번 달에 할 일을 각자·함께·계정별로 적고, 하면 체크해요. 둘 다 서로의 칸을 볼 수 있어요."
        actions={
          <div className="flex flex-wrap items-center gap-3 text-sm">
            <Link className="text-muted hover:text-navy" href={`/plans/${prev}`}>
              ← {monthLabel(prev)}
            </Link>
            <Link className="text-muted hover:text-navy" href={`/plans/${addMonths(month, 1)}`}>
              {monthLabel(addMonths(month, 1))} →
            </Link>
            <Link className="rounded-[3px] bg-navy px-3 py-1.5 text-xs text-ivory hover:bg-navy-soft" href={`/plans/${month}/review`}>
              이달 결산
            </Link>
          </div>
        }
      />
      <div className="mb-6 flex flex-wrap items-center gap-4">
        <span className="display text-4xl text-navy">{all.pct}%</span>
        <div className="min-w-[12rem] flex-1">
          <Bar pct={all.pct} />
          <p className="mt-1 text-xs text-muted">
            {all.total}개 중 {all.done}개 완료
          </p>
        </div>
        {carry.length > 0 && (
          <Button
            variant="outline"
            size="sm"
            onClick={async () => {
              setError(null);
              const { error } = await supabase().from("plan_items").insert(carry);
              if (error) return setError(error.message);
              setMsg(`지난달 못 끝낸 ${carry.length}개를 가져왔어요.`);
              void reload();
            }}
          >
            지난달 못 끝낸 것 {carry.length}개 가져오기
          </Button>
        )}
      </div>
      {msg && <p className="mb-4 text-sm text-ok">{msg}</p>}
      <ErrorNote error={error} />
      <div className="grid gap-5 md:grid-cols-2">
        {ls.map((lane) => (
          <Checklist key={lane.key} lane={lane} items={data.items} month={month} goals={data.goals} onChanged={reload} />
        ))}
      </div>
    </div>
  );
}
