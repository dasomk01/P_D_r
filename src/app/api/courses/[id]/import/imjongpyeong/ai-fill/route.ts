import { NextRequest, NextResponse } from "next/server";
import { createServiceClient, isSupabaseConfigured } from "@/lib/supabase/server";
import { fetchAllRows } from "@/lib/supabase/paginate";
import { AI_FILL_BATCH, AI_FILL_PARALLEL, applyFill, fillRound } from "@/lib/imports/ai-fill";
import type { QuestionContent } from "@/lib/questions";

export const maxDuration = 60;

const MAX_FAILURES = 2;

function supabaseNotConfiguredResponse() {
  return NextResponse.json(
    { error: "Supabase 환경변수가 설정되지 않았습니다. .env.local을 확인하세요." },
    { status: 503 },
  );
}

type Row = { id: string; content_json: QuestionContent };

async function loadPending(courseId: string): Promise<Row[]> {
  const supabase = createServiceClient();
  return fetchAllRows<Row>((from, to) =>
    supabase
      .from("questions")
      .select("id, content_json")
      .eq("course_id", courseId)
      .not("content_json->>pendingAi", "is", null)
      .order("created_at", { ascending: true })
      .order("id", { ascending: true })
      .range(from, to),
  );
}

function summarize(rows: Row[]) {
  const active = rows.filter((r) => (r.content_json.aiFillFailures ?? 0) < MAX_FAILURES);
  return {
    remainingAnswer: active.filter((r) => r.content_json.pendingAi === "answer").length,
    remainingExplanation: active.filter((r) => r.content_json.pendingAi === "explanation").length,
    failed: rows.length - active.length,
  };
}

/** 남은 AI 작업 수 (정답+해설 / 해설만 / 실패해서 포기한 것). */
export async function GET(_request: NextRequest, ctx: RouteContext<"/api/courses/[id]/import/imjongpyeong/ai-fill">) {
  if (!isSupabaseConfigured()) return supabaseNotConfiguredResponse();
  const { id: courseId } = await ctx.params;
  try {
    return NextResponse.json(summarize(await loadPending(courseId)));
  } catch (err) {
    return NextResponse.json({ error: err instanceof Error ? err.message : "상태를 불러오지 못했습니다." }, { status: 500 });
  }
}

/**
 * 한 라운드: 남은 문항 중 최대 AI_FILL_BATCH × AI_FILL_PARALLEL개를 AI로 채운다.
 * 브라우저가 remaining이 0이 될 때까지 반복 호출한다.
 */
export async function POST(_request: NextRequest, ctx: RouteContext<"/api/courses/[id]/import/imjongpyeong/ai-fill">) {
  if (!isSupabaseConfigured()) return supabaseNotConfiguredResponse();
  const { id: courseId } = await ctx.params;
  if (!process.env.ANTHROPIC_API_KEY && (process.env.EXPLAIN_PROVIDER ?? "claude") === "claude") {
    return NextResponse.json({ error: "ANTHROPIC_API_KEY가 설정되지 않아 AI로 채울 수 없습니다." }, { status: 503 });
  }

  let pending: Row[];
  try {
    pending = await loadPending(courseId);
  } catch (err) {
    return NextResponse.json({ error: err instanceof Error ? err.message : "문항을 불러오지 못했습니다." }, { status: 500 });
  }

  // 정답부터 없는 문항을 먼저 처리한다 — 그래야 풀 수 있는 문제가 빨리 늘어난다.
  const targets = pending
    .filter((r) => (r.content_json.aiFillFailures ?? 0) < MAX_FAILURES)
    .sort((a, b) => (a.content_json.pendingAi === "answer" ? 0 : 1) - (b.content_json.pendingAi === "answer" ? 0 : 1))
    .slice(0, AI_FILL_BATCH * AI_FILL_PARALLEL)
    .map((r) => ({ id: r.id, content: r.content_json }));

  if (targets.length === 0) {
    return NextResponse.json({ processed: 0, ...summarize(pending), errors: [] });
  }

  const { results, errors } = await fillRound(targets);
  const resultById = new Map(results.map((r) => [r.id, r]));

  const supabase = createServiceClient();
  const updates = targets.map((t) => {
    const result = resultById.get(t.id);
    const content = result
      ? applyFill(t.content, result)
      : { ...t.content, aiFillFailures: (t.content.aiFillFailures ?? 0) + 1 };
    return supabase.from("questions").update({ content_json: content }).eq("id", t.id);
  });
  const updateResults = await Promise.all(updates);
  const updateError = updateResults.find((r) => r.error)?.error;
  if (updateError) return NextResponse.json({ error: updateError.message }, { status: 500 });

  const after = await loadPending(courseId).catch(() => null);
  return NextResponse.json({
    processed: results.length,
    ...(after ? summarize(after) : { remainingAnswer: -1, remainingExplanation: -1, failed: 0 }),
    errors,
  });
}
