import "server-only";

/**
 * Supabase(PostgREST)는 한 번에 최대 1000행까지만 돌려준다. 가져온 기출처럼
 * 한 강의에 문제가 수천 개가 될 수 있는 쿼리는 이걸로 끝까지 받아온다.
 * `build`는 매번 새 쿼리를 만들어야 한다(같은 빌더에 range를 두 번 걸 수 없음).
 */
export async function fetchAllRows<T>(
  build: (from: number, to: number) => PromiseLike<{ data: T[] | null; error: { message: string } | null }>,
  pageSize = 1000,
): Promise<T[]> {
  const rows: T[] = [];
  for (let from = 0; ; from += pageSize) {
    const { data, error } = await build(from, from + pageSize - 1);
    if (error) throw new Error(error.message);
    rows.push(...(data ?? []));
    if (!data || data.length < pageSize) return rows;
  }
}

/**
 * `.or(ANSWERED_FILTER)` — 정답이 아직 없는 가져온 기출(content_json.unanswered)을
 * 풀이 목록·개수에서 뺀다. 일반 문항엔 그 키가 없어서(null) 그대로 포함된다.
 */
export const ANSWERED_FILTER = "content_json->>unanswered.is.null,content_json->>unanswered.neq.true";
