"use client";

import Link from "next/link";
import { useLive, must } from "@/lib/live";
import { supabase } from "@/lib/supabase/client";
import { getGoals, getPlanItems } from "@/lib/queries";
import { kstToday, formatKDate } from "@/lib/dates";
import { addMonths, daysLeftInMonth, goalProgress, inLane, lanes, monthLabel, progress } from "@/lib/plans";
import type { MonthReview } from "@/lib/types";
import { useStudio } from "@/components/studio-context";
import { Bar, Checklist, LaneHeader } from "@/components/plans/parts";
import { Avatar, Loading, SectionTitle, TextLink } from "@/components/ui";

export default function PlansHome() {
  const { me, members, memberById, projects } = useStudio();
  const today = kstToday();
  const month = today.slice(0, 7);
  const year = Number(today.slice(0, 4));
  const prev = addMonths(month, -1);
  const { data, reload } = useLive(
    `home:${month}`,
    async () => {
      const [items, goals, reviews] = await Promise.all([
        getPlanItems([month]),
        getGoals(year),
        supabase()
          .from("month_reviews")
          .select("*")
          .order("month", { ascending: false })
          .limit(12)
          .then((r) => must(r) as MonthReview[]),
      ]);
      return { items, goals, reviews };
    },
    ["plan_items", "goals", "month_reviews"],
  );
  if (!data) return <Loading />;
  const ls = lanes(members, projects);
  const all = progress(data.items);
  const left = daysLeftInMonth(today);
  const letter = data.reviews.find((r) => r.author !== me.user_id && r.to_partner.trim());
  const myPrevReview = data.reviews.find((r) => r.month === prev && r.author === me.user_id);
  const dayOfMonth = Number(today.slice(8, 10));

  return (
    <div className="space-y-12">
      <header className="flex flex-col gap-3 border-b hairline pb-8 md:flex-row md:items-end md:justify-between">
        <div>
          <p className="eyebrow mb-3">{formatKDate(today)} · Asia/Seoul</p>
          <h1 className="display text-5xl leading-[1.02] text-navy md:text-6xl">
            Our <em className="text-rose-deep">{year}</em>
          </h1>
          <p className="mt-2 text-sm text-muted">
            {monthLabel(month)} · 이번 달 {left === 0 ? "마지막 날" : `${left}일 남음`}
          </p>
        </div>
        <div className="flex flex-wrap gap-2">
          <Link href={`/plans/year/${year}`} className="rounded-[3px] border border-navy/70 px-4 py-2.5 text-sm text-navy hover:bg-navy hover:text-ivory">
            {year} 신년 계획
          </Link>
          <Link href={`/plans/${month}/review`} className="rounded-[3px] bg-navy px-4 py-2.5 text-sm text-ivory hover:bg-navy-soft">
            이달 결산 쓰기
          </Link>
        </div>
      </header>

      {data.goals.length === 0 && (
        <Link href={`/plans/year/${year}`} className="card block bg-rose-wash/50 p-6 hover:border-rose-deep/50" data-testid="new-year-cta">
          <p className="eyebrow mb-1">New year</p>
          <p className="display text-3xl text-navy">{year}년 신년 계획을 세워볼까요?</p>
          <p className="mt-1 text-sm text-muted">각자 목표, 함께할 목표, 인스타 계정 목표를 적어두면 매달 계획과 결산에 연결돼요.</p>
        </Link>
      )}

      {dayOfMonth <= 5 && !myPrevReview && (
        <Link href={`/plans/${prev}/review`} className="card flex items-center justify-between gap-3 border-warn/30 bg-[#fbf3e8] p-4 text-sm text-warn">
          <span>{monthLabel(prev)} 결산을 아직 안 썼어요.</span>
          <span className="underline">지금 쓰기 →</span>
        </Link>
      )}

      {letter && (
        <section className="card relative overflow-hidden p-6" data-testid="latest-letter">
          <p className="eyebrow mb-3 flex items-center gap-1.5">
            <Avatar member={memberById(letter.author)} size={16} /> {memberById(letter.author)?.display_name} → {me.display_name} · {monthLabel(letter.month)}
          </p>
          <p className="display whitespace-pre-wrap text-3xl leading-snug text-navy">“{letter.to_partner}”</p>
          <span className="absolute -bottom-8 -right-2 text-8xl opacity-10">♥</span>
        </section>
      )}

      <section>
        <SectionTitle action={<TextLink href={`/plans/${month}`}>이달 계획 전체 →</TextLink>}>이번 달 · {all.pct}%</SectionTitle>
        <div className="mb-4">
          <Bar pct={all.pct} tone="rose" />
        </div>
        <div className="grid gap-4 md:grid-cols-2">
          {ls.map((lane) => (
            <Checklist key={lane.key} lane={lane} items={data.items} month={month} goals={data.goals} onChanged={reload} compact />
          ))}
        </div>
      </section>

      {data.goals.length > 0 && (
        <section>
          <SectionTitle action={<TextLink href={`/plans/year/${year}`}>신년 계획 →</TextLink>}>{year} 목표</SectionTitle>
          <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
            {ls.map((lane) => {
              const goals = inLane(data.goals, lane).filter((g) => g.status !== "dropped");
              return (
                <div key={lane.key} className="card p-4">
                  <LaneHeader lane={lane} />
                  <ul className="space-y-2.5">
                    {goals.slice(0, 4).map((g) => {
                      const pct = goalProgress(g, data.items);
                      return (
                        <li key={g.id} className="text-sm">
                          <p className={g.status === "done" ? "text-ok" : ""}>
                            {g.status === "done" && "✓ "}
                            {g.title}
                          </p>
                          {pct !== null && <Bar pct={pct} tone="rose" />}
                        </li>
                      );
                    })}
                    {goals.length === 0 && <li className="text-xs text-muted">목표 없음</li>}
                  </ul>
                </div>
              );
            })}
          </div>
        </section>
      )}

      <section className="grid gap-4 md:grid-cols-2">
        <Link href="/plans" className="card p-5 hover:border-navy/40">
          <p className="eyebrow mb-1">Archive</p>
          <p className="display text-2xl text-navy">지난 달 기록 보기</p>
          <p className="mt-1 text-xs text-muted">달마다 달성률, 회고, 사진, 한마디</p>
        </Link>
        <Link href="/content" className="card p-5 hover:border-navy/40">
          <p className="eyebrow mb-1">Instagram studio</p>
          <p className="display text-2xl text-navy">인스타 작업실</p>
          <p className="mt-1 text-xs text-muted">KOREA TRIP · MED SCHOOL TOON 아이디어·제작·캘린더</p>
        </Link>
      </section>
    </div>
  );
}
