import { NextRequest, NextResponse } from "next/server";
import { createServiceClient, isSupabaseConfigured } from "@/lib/supabase/server";
import { isQuestionCategory } from "@/lib/questions";
import { ANSWERED_FILTER, fetchAllRows } from "@/lib/supabase/paginate";

function supabaseNotConfiguredResponse() {
  return NextResponse.json(
    { error: "Supabase 환경변수가 설정되지 않았습니다. .env.local을 확인하세요." },
    { status: 503 },
  );
}

/**
 * Lists generated questions for a course, optionally filtered by category
 * (?category=야마그대로 등). Excludes rejected questions; pending ones
 * (flagged by Gemini as needing review — see review_notes) are still
 * included so the pool isn't blocked on a manual moderation step, but the
 * UI shows them with a visible badge.
 */
export async function GET(request: NextRequest, ctx: RouteContext<"/api/courses/[id]/questions">) {
  if (!isSupabaseConfigured()) return supabaseNotConfiguredResponse();
  const { id: courseId } = await ctx.params;

  const categoryParam = request.nextUrl.searchParams.get("category");
  if (categoryParam && !isQuestionCategory(categoryParam)) {
    return NextResponse.json({ error: "알 수 없는 카테고리입니다." }, { status: 400 });
  }

  const supabase = createServiceClient();

  // ?count=1 — 카테고리 카드의 문제 수만 필요할 때. 가져온 기출은 수천 문제라
  // 본문까지 다 내려보내면 무겁다.
  if (request.nextUrl.searchParams.get("count") === "1") {
    let countQuery = supabase
      .from("questions")
      .select("id", { count: "exact", head: true })
      .eq("course_id", courseId)
      .neq("review_status", "rejected")
      .or(ANSWERED_FILTER);
    if (categoryParam) countQuery = countQuery.eq("category", categoryParam);
    const { count, error } = await countQuery;
    if (error) return NextResponse.json({ error: error.message }, { status: 500 });
    return NextResponse.json({ count: count ?? 0 });
  }

  try {
    const data = await fetchAllRows((from, to) => {
      let query = supabase
        .from("questions")
        .select("id, category, content_json, review_status, review_notes, created_at")
        .eq("course_id", courseId)
        .neq("review_status", "rejected")
        .or(ANSWERED_FILTER)
        .order("created_at", { ascending: true })
        .order("id", { ascending: true })
        .range(from, to);
      if (categoryParam) query = query.eq("category", categoryParam);
      return query;
    });
    return NextResponse.json({ questions: data });
  } catch (err) {
    return NextResponse.json({ error: err instanceof Error ? err.message : "문제를 불러오지 못했습니다." }, { status: 500 });
  }
}
