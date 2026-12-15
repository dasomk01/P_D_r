import { NextRequest, NextResponse } from "next/server";
import { createServiceClient, isSupabaseConfigured } from "@/lib/supabase/server";
import { ANSWERED_FILTER, fetchAllRows } from "@/lib/supabase/paginate";

function supabaseNotConfiguredResponse() {
  return NextResponse.json(
    { error: "Supabase 환경변수가 설정되지 않았습니다. .env.local을 확인하세요." },
    { status: 503 },
  );
}

/**
 * 오답노트: questions whose most recent attempt was wrong. A question that
 * was once wrong but has since been answered correctly drops off this list
 * — it tracks current standing, not history.
 */
export async function GET(_request: NextRequest, ctx: RouteContext<"/api/courses/[id]/questions/wrong">) {
  if (!isSupabaseConfigured()) return supabaseNotConfiguredResponse();
  const { id: courseId } = await ctx.params;

  const supabase = createServiceClient();

  type QuestionRow = { id: string; category: string; content_json: unknown; review_status: string; review_notes: string | null; created_at: string };
  type AttemptRow = { question_id: string; is_wrong: boolean; attempted_at: string };

  let questions: QuestionRow[];
  let attempts: AttemptRow[];
  try {
    // 가져온 기출 때문에 문제가 수천 개일 수 있어서 1000행 제한을 넘겨 끝까지 받는다.
    // 시도 기록은 question_id 목록(.in)으로 거르면 URL이 너무 길어지므로
    // questions와 inner join해서 강의 단위로 거른다.
    questions = await fetchAllRows<QuestionRow>((from, to) =>
      supabase
        .from("questions")
        .select("id, category, content_json, review_status, review_notes, created_at")
        .eq("course_id", courseId)
        .neq("review_status", "rejected")
        .or(ANSWERED_FILTER)
        .order("created_at", { ascending: true })
        .order("id", { ascending: true })
        .range(from, to),
    );
    if (questions.length === 0) return NextResponse.json({ questions: [] });

    attempts = await fetchAllRows<AttemptRow>((from, to) =>
      supabase
        .from("attempts")
        .select("question_id, is_wrong, attempted_at, questions!inner(course_id)")
        .eq("questions.course_id", courseId)
        .order("attempted_at", { ascending: true })
        .order("id", { ascending: true })
        .range(from, to),
    );
  } catch (err) {
    return NextResponse.json({ error: err instanceof Error ? err.message : "오답노트를 불러오지 못했습니다." }, { status: 500 });
  }

  const latestByQuestion = new Map<string, boolean>();
  for (const a of attempts) latestByQuestion.set(a.question_id, a.is_wrong);

  const wrong = questions.filter((q) => latestByQuestion.get(q.id) === true);
  return NextResponse.json({ questions: wrong });
}
