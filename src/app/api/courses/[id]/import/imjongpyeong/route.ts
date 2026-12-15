import { NextRequest, NextResponse } from "next/server";
import { createServiceClient, isSupabaseConfigured } from "@/lib/supabase/server";
import { fetchAllRows } from "@/lib/supabase/paginate";
import { fetchImjongpyeongQuestions, isNoAnswerByBoard, toQuestionContent } from "@/lib/imports/imjongpyeong";
import type { QuestionContent } from "@/lib/questions";

export const maxDuration = 60;

function supabaseNotConfiguredResponse() {
  return NextResponse.json(
    { error: "Supabase 환경변수가 설정되지 않았습니다. .env.local을 확인하세요." },
    { status: 503 },
  );
}

/**
 * 숭야마(동기가 공개 배포한 기출 사이트)의 임종평 기출을 이 강의의
 * '야마그대로' 문제로 가져온다. 다시 호출하면 이미 가져온 문항은
 * 같은 행을 갱신하므로(풀이 기록 유지) 원본에 새로 채워진 정답·해설이
 * 반영되고, 새로 정답이 생긴 문항은 추가된다.
 *
 * 정답이 아직 없는 문항(복원 중인 최신 연도)도 가져오되 unanswered로
 * 두어 풀이 목록에서는 빠지고, "AI로 빈칸 채우기"(ai-fill)가 정답·해설을
 * 채운다. 원본에 공식 정답이 생기면 다시 가져올 때 AI 정답을 덮어쓴다.
 * 협회가 '정답 없음'으로 처리한 문항만 건너뛴다.
 */
export async function POST(_request: NextRequest, ctx: RouteContext<"/api/courses/[id]/import/imjongpyeong">) {
  if (!isSupabaseConfigured()) return supabaseNotConfiguredResponse();
  const { id: courseId } = await ctx.params;

  const supabase = createServiceClient();
  const { data: course, error: courseError } = await supabase
    .from("courses")
    .select("id")
    .eq("id", courseId)
    .maybeSingle();
  if (courseError) return NextResponse.json({ error: courseError.message }, { status: 500 });
  if (!course) return NextResponse.json({ error: "강의를 찾을 수 없습니다." }, { status: 404 });

  let source;
  try {
    source = await fetchImjongpyeongQuestions();
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "숭야마 사이트에서 문제를 받아오지 못했습니다." },
      { status: 502 },
    );
  }

  const usable = source.filter((q) => q.choices.length > 0 && !isNoAnswerByBoard(q));
  const skippedNoAnswer = source.length - usable.length;

  let existing: { id: string; review_status: string; content_json: QuestionContent; ext: string | null }[];
  try {
    existing = await fetchAllRows((from, to) =>
      supabase
        .from("questions")
        .select("id, review_status, content_json, ext:content_json->external->>externalId")
        .eq("course_id", courseId)
        .like("content_json->external->>externalId", "imjongpyeong:%")
        .order("id", { ascending: true })
        .range(from, to),
    );
  } catch (err) {
    return NextResponse.json({ error: err instanceof Error ? err.message : "기존 문제를 확인하지 못했습니다." }, { status: 500 });
  }
  const existingByExtId = new Map(existing.filter((e) => e.ext).map((e) => [e.ext as string, e]));

  const toInsert: Record<string, unknown>[] = [];
  const toUpdate: Record<string, unknown>[] = [];
  for (const q of usable) {
    const prev = existingByExtId.get(q.id);
    const content = toQuestionContent(q, prev?.content_json);
    // 복원 미완성 문항은 풀 수는 있게 두되 배지로 표시한다.
    const reviewStatus = q.incomplete ? "pending" : "approved";
    const reviewNotes = q.incomplete ? "복원 미완성 문항이라 지문·보기가 원본과 다를 수 있어요" : null;
    if (prev) {
      toUpdate.push({
        id: prev.id,
        course_id: courseId,
        category: "야마그대로",
        content_json: content,
        // 직접 숨긴(rejected) 문항은 다시 살리지 않는다.
        review_status: prev.review_status === "rejected" ? "rejected" : reviewStatus,
        review_notes: reviewNotes,
      });
    } else {
      toInsert.push({
        course_id: courseId,
        category: "야마그대로",
        content_json: content,
        review_status: reviewStatus,
        review_notes: reviewNotes,
      });
    }
  }

  const CHUNK = 500;
  for (let i = 0; i < toUpdate.length; i += CHUNK) {
    const { error } = await supabase.from("questions").upsert(toUpdate.slice(i, i + CHUNK), { onConflict: "id" });
    if (error) return NextResponse.json({ error: `갱신 중 오류: ${error.message}` }, { status: 500 });
  }
  for (let i = 0; i < toInsert.length; i += CHUNK) {
    const { error } = await supabase.from("questions").insert(toInsert.slice(i, i + CHUNK));
    if (error) {
      return NextResponse.json(
        { error: `추가 중 오류 (${i}개까지 추가됨, 다시 누르면 이어서 가져옵니다): ${error.message}` },
        { status: 500 },
      );
    }
  }

  const all = [...toInsert, ...toUpdate].map((r) => r.content_json as QuestionContent);
  return NextResponse.json({
    total: source.length,
    added: toInsert.length,
    updated: toUpdate.length,
    skippedNoAnswer,
    pendingAnswer: all.filter((c) => c.pendingAi === "answer").length,
    pendingExplanation: all.filter((c) => c.pendingAi === "explanation").length,
  });
}
