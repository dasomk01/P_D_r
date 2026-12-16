"use client";

import { useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { QuestionSolver, type SolvableQuestion } from "@/components/question-solver";
import { isQuestionCategory } from "@/lib/questions";

export default function QuestionCategoryPage() {
  const { courseId, category } = useParams<{ courseId: string; category: string }>();
  const decodedCategory = decodeURIComponent(category);
  const categoryValid = isQuestionCategory(decodedCategory);

  const [questions, setQuestions] = useState<SolvableQuestion[] | null>(null);
  const [error, setError] = useState<string | null>(null);

  // 가져온 기출(수천 문제)은 연도·교시 / 과목으로 골라 풀 수 있게 한다.
  const [examFilter, setExamFilter] = useState("all");
  const [unitFilter, setUnitFilter] = useState("all");
  const [shuffleSeed, setShuffleSeed] = useState<number | null>(null);

  const imported = useMemo(() => (questions ?? []).filter((q) => q.content_json.external), [questions]);
  const examOptions = useMemo(() => {
    const set = new Map<string, { year: number; round: string }>();
    for (const q of imported) {
      const e = q.content_json.external!;
      set.set(`${e.year} ${e.round}`, { year: e.year, round: e.round });
    }
    return [...set.entries()]
      .sort(([, a], [, b]) => b.year - a.year || a.round.localeCompare(b.round, "ko"))
      .map(([key]) => key);
  }, [imported]);
  const unitOptions = useMemo(() => {
    const counts = new Map<string, number>();
    for (const q of imported) {
      const u = q.content_json.external!.unit;
      counts.set(u, (counts.get(u) ?? 0) + 1);
    }
    return [...counts.entries()].sort((a, b) => b[1] - a[1]);
  }, [imported]);

  const filtered = useMemo(() => {
    if (!questions) return null;
    let list = questions.filter((q) => {
      const e = q.content_json.external;
      if (examFilter !== "all") {
        if (examFilter === "generated") return !e;
        if (!e || `${e.year} ${e.round}` !== examFilter) return false;
      }
      if (unitFilter !== "all" && (!e || e.unit !== unitFilter)) return false;
      return true;
    });
    if (examFilter === "all" && unitFilter === "all") {
      // 아무 필터 없이 전체를 풀 땐 AI 생성 문제를 먼저, 가져온 기출은 최신 연도부터.
      list = [...list].sort((a, b) => {
        const ea = a.content_json.external;
        const eb = b.content_json.external;
        if (!ea || !eb) return (ea ? 1 : 0) - (eb ? 1 : 0);
        return eb.year - ea.year || ea.round.localeCompare(eb.round, "ko") || ea.num - eb.num;
      });
    }
    if (shuffleSeed !== null) {
      let seed = shuffleSeed;
      const rand = () => {
        seed = (seed * 1664525 + 1013904223) % 4294967296;
        return seed / 4294967296;
      };
      list = [...list];
      for (let i = list.length - 1; i > 0; i--) {
        const j = Math.floor(rand() * (i + 1));
        [list[i], list[j]] = [list[j], list[i]];
      }
    }
    return list;
  }, [questions, examFilter, unitFilter, shuffleSeed]);

  useEffect(() => {
    if (!categoryValid) return;
    fetch(`/api/courses/${courseId}/questions?category=${encodeURIComponent(decodedCategory)}`)
      .then(async (res) => {
        const body = await res.json();
        if (!res.ok) throw new Error(body.error ?? "문제를 불러오지 못했습니다.");
        return body as { questions: SolvableQuestion[] };
      })
      .then((body) => setQuestions(body.questions))
      .catch((err) => setError(err instanceof Error ? err.message : "문제를 불러오지 못했습니다."));
  }, [courseId, decodedCategory, categoryValid]);

  return (
    <div className="mx-auto flex w-full max-w-2xl flex-1 flex-col gap-6 px-6 py-12">
      <div>
        <Link href={`/courses/${courseId}/questions`} className="text-sm text-zinc-500 hover:text-zinc-700 dark:text-zinc-400">
          ← 문제풀이
        </Link>
        <h1 className="mt-2 text-xl font-bold text-zinc-900 dark:text-zinc-50">{decodedCategory}</h1>
      </div>

      {!categoryValid && (
        <p className="rounded-lg bg-amber-50 px-3 py-2 text-sm text-amber-700 dark:bg-amber-950 dark:text-amber-300">
          알 수 없는 카테고리입니다.
        </p>
      )}
      {categoryValid && error && (
        <p className="rounded-lg bg-amber-50 px-3 py-2 text-sm text-amber-700 dark:bg-amber-950 dark:text-amber-300">{error}</p>
      )}

      {categoryValid && !error && questions === null && <p className="text-sm text-zinc-400">불러오는 중...</p>}
      {categoryValid && !error && imported.length > 0 && (
        <div className="flex flex-wrap items-center gap-2 text-sm">
          <select
            value={examFilter}
            onChange={(e) => setExamFilter(e.target.value)}
            className="rounded-full border border-zinc-200 bg-white px-3 py-1.5 dark:border-zinc-700 dark:bg-zinc-900"
          >
            <option value="all">전체 연도·교시</option>
            {imported.length < (questions?.length ?? 0) && <option value="generated">AI 생성 문제만</option>}
            {examOptions.map((k) => (
              <option key={k} value={k}>
                {k}
              </option>
            ))}
          </select>
          <select
            value={unitFilter}
            onChange={(e) => setUnitFilter(e.target.value)}
            className="rounded-full border border-zinc-200 bg-white px-3 py-1.5 dark:border-zinc-700 dark:bg-zinc-900"
          >
            <option value="all">전체 과목</option>
            {unitOptions.map(([u, n]) => (
              <option key={u} value={u}>
                {u} ({n})
              </option>
            ))}
          </select>
          <button
            type="button"
            onClick={() => setShuffleSeed(shuffleSeed === null ? Date.now() % 4294967296 : null)}
            className={`rounded-full border px-3 py-1.5 ${
              shuffleSeed !== null
                ? "border-zinc-900 bg-zinc-900 text-white dark:border-zinc-100 dark:bg-zinc-100 dark:text-zinc-900"
                : "border-zinc-200 bg-white dark:border-zinc-700 dark:bg-zinc-900"
            }`}
          >
            🔀 섞기
          </button>
        </div>
      )}

      {categoryValid && !error && filtered !== null && (
        <QuestionSolver key={`${examFilter}|${unitFilter}|${shuffleSeed}`} questions={filtered} />
      )}
    </div>
  );
}
