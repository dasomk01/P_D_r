"use client";

import Link from "next/link";
import { useLive, must } from "@/lib/live";
import { supabase } from "@/lib/supabase/client";
import { kstToday } from "@/lib/dates";
import { monthLabel, progress } from "@/lib/plans";
import type { MonthPhoto, MonthReview, PlanItem } from "@/lib/types";
import { useStudio } from "@/components/studio-context";
import { Bar, PhotoImg } from "@/components/plans/parts";
import { Avatar, Empty, Loading, PageHeader } from "@/components/ui";

export default function PlansArchive() {
  const { members, memberById } = useStudio();
  const thisMonth = kstToday().slice(0, 7);
  const { data } = useLive(
    "plans-archive",
    async () => {
      const [items, reviews, photos] = await Promise.all([
        supabase().from("plan_items").select("month,done").then((r) => must(r) as Pick<PlanItem, "month" | "done">[]),
        supabase().from("month_reviews").select("month,author,mood").then((r) => must(r) as Pick<MonthReview, "month" | "author" | "mood">[]),
        supabase().from("month_photos").select("*").then((r) => must(r) as MonthPhoto[]),
      ]);
      return { items, reviews, photos };
    },
    ["plan_items", "month_reviews", "month_photos"],
  );
  if (!data) return <Loading />;
  const months = [...new Set([thisMonth, ...data.items.map((i) => i.month), ...data.reviews.map((r) => r.month), ...data.photos.map((p) => p.month)])].sort().reverse();

  return (
    <div>
      <PageHeader eyebrow="Archive" title="지난 기록" sub="달마다 세운 계획과 결산이 쌓여요." />
      {months.length === 0 ? (
        <Empty title="아직 기록이 없어요">이번 달 계획부터 세워보세요.</Empty>
      ) : (
        <ul className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {months.map((m) => {
            const p = progress(data.items.filter((i) => i.month === m));
            const rv = data.reviews.filter((r) => r.month === m);
            const ph = data.photos.filter((x) => x.month === m);
            const cover = ph.find((x) => x.is_cover) ?? ph[0];
            return (
              <li key={m}>
                <Link href={`/plans/${m}/review`} className="card block overflow-hidden hover:border-navy/40" data-testid="archive-month">
                  {cover ? <PhotoImg photo={cover} className="aspect-[16/9] w-full" /> : <div className="aspect-[16/9] w-full bg-cream" />}
                  <div className="space-y-2 p-4">
                    <div className="flex items-baseline justify-between">
                      <p className="display text-2xl text-navy">{monthLabel(m)}</p>
                      <span className="text-sm text-muted">{p.total ? `${p.pct}%` : "—"}</span>
                    </div>
                    <Bar pct={p.pct} tone="rose" />
                    <p className="flex items-center gap-1.5 text-xs text-muted">
                      회고
                      {members.map((mem) => (
                        <span key={mem.user_id} className={rv.some((r) => r.author === mem.user_id) ? "" : "opacity-30"}>
                          <Avatar member={memberById(mem.user_id)} size={16} />
                        </span>
                      ))}
                      · 사진 {ph.length}
                    </p>
                  </div>
                </Link>
              </li>
            );
          })}
        </ul>
      )}
    </div>
  );
}
