"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useRef, useState } from "react";
import { useLive, must } from "@/lib/live";
import { supabase } from "@/lib/supabase/client";
import { deleteMonthPhoto, uploadMonthPhoto } from "@/lib/storage";
import { getMonthPhotos, getPlanItems, getReviews } from "@/lib/queries";
import { addMonths, inLane, isMonth, lanes, monthLabel, progress } from "@/lib/plans";
import type { MonthPhoto, MonthReview } from "@/lib/types";
import { useStudio } from "@/components/studio-context";
import { Bar, LaneHeader, PhotoImg } from "@/components/plans/parts";
import { Avatar, Button, ErrorNote, Field, Loading, PageHeader, SectionTitle } from "@/components/ui";

const MOODS = ["😫", "😕", "🙂", "😊", "🥰"];
const FIELDS: [keyof MonthReview, string, string][] = [
  ["good", "잘한 점", "이번 달에 뿌듯했던 것"],
  ["regret", "아쉬운 점", "다음엔 이렇게 해보고 싶은 것"],
  ["next", "다음 달 다짐", "다음 달에 꼭 할 것 한 가지"],
  ["memory", "기억에 남는 일", "이번 달의 한 장면"],
];

export default function ReviewPage() {
  const { month } = useParams<{ month: string }>();
  const { me, members, memberById, projects } = useStudio();
  const { data, reload } = useLive(
    `review:${month}`,
    async () => {
      const [items, reviews, photos, approvals] = await Promise.all([
        getPlanItems([month]),
        getReviews(month),
        getMonthPhotos(month),
        supabase()
          .from("approvals")
          .select("content_id, approved_at, contents(project_id, title)")
          .gte("approved_at", `${month}-01T00:00:00+09:00`)
          .lt("approved_at", `${addMonths(month, 1)}-01T00:00:00+09:00`)
          .then((r) => must(r) as unknown as { content_id: string; contents: { project_id: string; title: string } | null }[]),
      ]);
      return { items, reviews, photos, approvals };
    },
    ["plan_items", "month_reviews", "month_photos", "approvals"],
  );
  if (!isMonth(month)) return <p className="py-20 text-center text-muted">잘못된 달입니다.</p>;
  if (!data) return <Loading />;
  const ls = lanes(members, projects);
  const all = progress(data.items);
  const partner = members.find((m) => m.user_id !== me.user_id);
  const mine = data.reviews.find((r) => r.author === me.user_id);
  const theirs = partner ? data.reviews.find((r) => r.author === partner.user_id) : undefined;
  const made = new Map<string, Set<string>>();
  for (const a of data.approvals) {
    if (!a.contents) continue;
    if (!made.has(a.contents.project_id)) made.set(a.contents.project_id, new Set());
    made.get(a.contents.project_id)!.add(a.content_id);
  }
  const cover = data.photos.find((p) => p.is_cover) ?? data.photos[0];

  return (
    <div className="space-y-12">
      <PageHeader
        eyebrow="Monthly review"
        title={
          <>
            {monthLabel(month)} <em className="text-rose-deep">결산</em>
          </>
        }
        actions={
          <div className="flex flex-wrap items-center gap-3 text-sm">
            <Link className="text-muted hover:text-navy" href={`/plans/${addMonths(month, -1)}/review`}>
              ← 지난달
            </Link>
            <Link className="text-muted hover:text-navy" href={`/plans/${addMonths(month, 1)}/review`}>
              다음 달 →
            </Link>
            <Link className="rounded-[3px] border border-navy/70 px-3 py-1.5 text-xs text-navy hover:bg-navy hover:text-ivory" href={`/plans/${month}`}>
              이달 계획 보기
            </Link>
          </div>
        }
      />

      {cover && (
        <div className="relative overflow-hidden rounded-[4px]">
          <PhotoImg photo={cover} className="aspect-[21/9] w-full" />
          <div className="absolute inset-x-0 bottom-0 bg-gradient-to-t from-navy/70 to-transparent p-5 text-ivory">
            <p className="eyebrow !text-ivory/70">Photo of the month</p>
            {cover.caption && <p className="display text-2xl">{cover.caption}</p>}
          </div>
        </div>
      )}

      <section>
        <SectionTitle>목표 달성</SectionTitle>
        <div className="mb-5 flex items-center gap-4">
          <span className="display text-5xl text-navy" data-testid="review-total">
            {all.pct}%
          </span>
          <div className="flex-1">
            <Bar pct={all.pct} tone="rose" />
            <p className="mt-1 text-xs text-muted">
              할 일 {all.total}개 중 {all.done}개 완료
            </p>
          </div>
        </div>
        <div className="grid gap-3 md:grid-cols-2 xl:grid-cols-4">
          {ls.map((lane) => {
            const li = inLane(data.items, lane);
            const p = progress(li);
            return (
              <div key={lane.key} className="card p-4">
                <LaneHeader lane={lane} right={<span className="text-xs text-muted">{p.total ? `${p.pct}%` : "—"}</span>} />
                <Bar pct={p.pct} tone={lane.scope === "personal" ? "navy" : "rose"} />
                <ul className="mt-3 space-y-1 text-xs">
                  {li.map((i) => (
                    <li key={i.id} className={i.done ? "text-ok" : "text-muted"}>
                      {i.done ? "✓" : "·"} {i.title}
                    </li>
                  ))}
                </ul>
                {lane.scope === "account" && (
                  <p className="mt-2 text-xs text-navy">이달 승인한 콘텐츠 {made.get(lane.project_id!)?.size ?? 0}개</p>
                )}
              </div>
            );
          })}
        </div>
      </section>

      <section>
        <SectionTitle>한 줄 회고</SectionTitle>
        <div className="grid gap-5 md:grid-cols-2">
          <ReviewForm key={month} month={month} review={mine} onSaved={reload} />
          {partner && <ReviewCard review={theirs} name={partner.display_name} member={partner} />}
        </div>
      </section>

      <section>
        <SectionTitle>서로에게 한마디</SectionTitle>
        <div className="grid gap-5 md:grid-cols-2" data-testid="letters">
          {[mine, theirs].map((r, i) => {
            const from = i === 0 ? me : partner;
            const to = i === 0 ? partner : me;
            if (!from || !to) return null;
            return (
              <div key={from.user_id} className="card relative overflow-hidden p-6">
                <p className="eyebrow mb-3 flex items-center gap-1.5">
                  <Avatar member={memberById(from.user_id)} size={16} /> {from.display_name} → {to.display_name}
                </p>
                {r?.to_partner ? (
                  <p className="display whitespace-pre-wrap text-2xl leading-snug text-navy">“{r.to_partner}”</p>
                ) : (
                  <p className="text-sm text-muted">{i === 0 ? "위 회고에서 한마디를 남겨보세요." : "아직 안 남겼어요."}</p>
                )}
                <span className="absolute -bottom-6 -right-2 text-7xl opacity-10">♥</span>
              </div>
            );
          })}
        </div>
      </section>

      <PhotoSection month={month} photos={data.photos} onChanged={reload} />
    </div>
  );
}

function ReviewForm({ month, review, onSaved }: { month: string; review?: MonthReview; onSaved: () => void }) {
  const { me } = useStudio();
  const [r, setR] = useState({
    good: review?.good ?? "",
    regret: review?.regret ?? "",
    next: review?.next ?? "",
    memory: review?.memory ?? "",
    to_partner: review?.to_partner ?? "",
    mood: review?.mood ?? null,
  });
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [saved, setSaved] = useState(false);
  return (
    <form
      className="card space-y-3 p-5"
      data-testid="my-review"
      onSubmit={async (e) => {
        e.preventDefault();
        setBusy(true);
        setError(null);
        const { error } = await supabase().from("month_reviews").upsert({ month, author: me.user_id, ...r }, { onConflict: "month,author" });
        setBusy(false);
        if (error) return setError(error.message);
        setSaved(true);
        onSaved();
      }}
    >
      <p className="eyebrow">{me.display_name}의 회고</p>
      <div className="flex gap-1.5" role="radiogroup" aria-label="이번 달 기분">
        {MOODS.map((m, i) => (
          <button
            key={m}
            type="button"
            role="radio"
            aria-checked={r.mood === i + 1}
            onClick={() => setR({ ...r, mood: i + 1 })}
            className={`rounded-full px-2 py-1 text-xl ${r.mood === i + 1 ? "bg-rose-wash ring-1 ring-rose-deep" : "opacity-50 hover:opacity-100"}`}
          >
            {m}
          </button>
        ))}
      </div>
      {FIELDS.map(([k, label, ph]) => (
        <Field key={k} label={label}>
          <input className="input" value={String(r[k as keyof typeof r] ?? "")} placeholder={ph} onChange={(e) => setR({ ...r, [k]: e.target.value })} aria-label={label} />
        </Field>
      ))}
      <Field label="서로에게 한마디">
        <textarea className="input" rows={2} value={r.to_partner} placeholder="고마웠던 것, 응원하고 싶은 것" onChange={(e) => setR({ ...r, to_partner: e.target.value })} aria-label="서로에게 한마디" />
      </Field>
      <ErrorNote error={error} />
      <div className="flex items-center justify-end gap-3">
        {saved && <span className="text-xs text-ok">저장했어요</span>}
        <Button type="submit" busy={busy}>
          {review ? "회고 수정" : "회고 저장"}
        </Button>
      </div>
    </form>
  );
}

function ReviewCard({ review, name, member }: { review?: MonthReview; name: string; member: { user_id: string; display_name: string; color: string; created_at: string } }) {
  return (
    <div className="card space-y-3 p-5" data-testid="partner-review">
      <p className="eyebrow flex items-center gap-1.5">
        <Avatar member={member} size={16} /> {name}의 회고 {review?.mood ? MOODS[review.mood - 1] : ""}
      </p>
      {review && !FIELDS.some(([k]) => review[k]) ? (
        <p className="text-sm text-muted">회고 칸은 아직 비어 있어요{review.to_partner ? " (한마디는 아래에 있어요)" : ""}.</p>
      ) : review ? (
        FIELDS.map(([k, label]) =>
          review[k] ? (
            <div key={k}>
              <p className="text-[0.72rem] tracking-wider text-muted">{label}</p>
              <p className="text-sm">{String(review[k])}</p>
            </div>
          ) : null,
        )
      ) : (
        <p className="text-sm text-muted">아직 회고를 안 썼어요.</p>
      )}
    </div>
  );
}

function PhotoSection({ month, photos, onChanged }: { month: string; photos: MonthPhoto[]; onChanged: () => void }) {
  const input = useRef<HTMLInputElement>(null);
  const [busy, setBusy] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  return (
    <section>
      <SectionTitle
        action={
          <>
            <input
              ref={input}
              type="file"
              accept="image/*"
              multiple
              className="hidden"
              data-testid="photo-input"
              onChange={async (e) => {
                const files = Array.from(e.target.files ?? []);
                setError(null);
                for (let i = 0; i < files.length; i++) {
                  setBusy(`${i + 1}/${files.length}`);
                  try {
                    await uploadMonthPhoto(files[i], month);
                  } catch (err) {
                    setError(err instanceof Error ? err.message : String(err));
                  }
                }
                setBusy(null);
                if (input.current) input.current.value = "";
                onChanged();
              }}
            />
            <Button size="sm" variant="outline" busy={!!busy} onClick={() => input.current?.click()}>
              {busy ? `올리는 중 ${busy}` : "사진 올리기"}
            </Button>
          </>
        }
      >
        이달의 사진 · 추억
      </SectionTitle>
      <ErrorNote error={error} />
      {photos.length === 0 ? (
        <p className="card p-8 text-center text-sm text-muted">이번 달 사진을 올려보세요. 갤러리에서 여러 장 한 번에 고를 수 있어요.</p>
      ) : (
        <div className="grid grid-cols-2 gap-3 sm:grid-cols-3 md:grid-cols-4" data-testid="month-photos">
          {photos.map((p) => (
            <figure key={p.id} className="space-y-1">
              <div className="relative">
                <PhotoImg photo={p} className="aspect-square w-full" />
                {p.is_cover && <span className="absolute left-1.5 top-1.5 rounded-full bg-ivory/90 px-1.5 text-[0.62rem] text-rose-deep">대표</span>}
              </div>
              <input
                className="input !py-1 !text-xs"
                defaultValue={p.caption}
                placeholder="한 줄 설명"
                aria-label="사진 설명"
                onBlur={async (e) => {
                  if (e.target.value !== p.caption) await supabase().from("month_photos").update({ caption: e.target.value }).eq("id", p.id);
                }}
              />
              <figcaption className="flex gap-3 text-[0.68rem] text-muted">
                <button
                  className="hover:text-rose-deep"
                  onClick={async () => {
                    await supabase().from("month_photos").update({ is_cover: false }).eq("month", month);
                    await supabase().from("month_photos").update({ is_cover: true }).eq("id", p.id);
                    onChanged();
                  }}
                >
                  대표로
                </button>
                <button
                  className="hover:text-danger"
                  onClick={async () => {
                    if (!confirm("이 사진을 삭제할까요?")) return;
                    try {
                      await deleteMonthPhoto(p);
                    } catch (err) {
                      setError(err instanceof Error ? err.message : String(err));
                    }
                    onChanged();
                  }}
                >
                  삭제
                </button>
              </figcaption>
            </figure>
          ))}
        </div>
      )}
    </section>
  );
}
