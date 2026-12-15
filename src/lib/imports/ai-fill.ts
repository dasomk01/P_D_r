import "server-only";

import { getProviderForRole } from "@/lib/ai";
import type { QuestionContent } from "@/lib/questions";

/**
 * 가져온 기출의 빈칸(정답 없음 / 해설 없음)을 AI로 채운다.
 *
 * 한 번 호출에 몇 문제씩만 처리한다 — Vercel 함수 60초 제한 안에서 끝나야
 * 하므로 브라우저가 라운드를 반복 호출하는 구조(정리본·문제 생성과 동일).
 */

export const AI_FILL_BATCH = 4; // 한 번의 AI 호출에 넣는 문제 수
export const AI_FILL_PARALLEL = 4; // 한 라운드에 동시에 보내는 호출 수

export interface FillTarget {
  id: string;
  content: QuestionContent;
}

export interface FillResult {
  id: string;
  answerIndex?: number;
  explanation: string;
  uncertain: boolean;
}

const SYSTEM_PROMPT = `너는 한국 의과대학 임상의학종합평가(임종평, 의사국가시험 형식) 문제를 해설하는 의대 교수다.
각 문제에 대해 근거 중심으로 정확하게 답한다.

규칙:
- mode가 "answer"면 정답 보기를 직접 고르고 해설을 쓴다. mode가 "explanation"이면 주어진 공식 정답(officialAnswer)이 맞다고 보고 그 근거를 해설한다. 공식 정답과 다르게 생각되더라도 공식 정답을 따르되, 해설 끝에 "(참고: …)"로 짧게 의견을 덧붙일 수 있다.
- 해설은 한국어 3~6문장. 정답 근거 → 오답 보기들이 왜 틀렸는지 핵심만 → 필요하면 암기 포인트 한 줄. 법규 문제는 해당 법률명을 밝힌다.
- 일부 문제는 수험생이 기억으로 복원한 것이라 지문·보기가 불완전할 수 있다. 그럴 때도 가장 그럴듯한 답을 고르되 uncertain을 true로 한다. 확신이 낮을 때도 uncertain=true.
- 출력은 오직 JSON 배열 하나. 다른 글 금지. 형식:
[{"id":"<문제 id>","answer":<정답 보기 번호(1부터), mode가 explanation이면 생략 가능>,"explanation":"<해설>","uncertain":<true|false>}]`;

function buildUserMessage(targets: FillTarget[]): string {
  const items = targets.map((t) => {
    const c = t.content;
    const base = {
      id: t.id,
      mode: c.pendingAi,
      source: c.external ? `${c.external.year} ${c.external.round} ${c.external.num}번 (${c.external.unit})` : undefined,
      stem: c.stem,
      choices: c.choices.map((ch, i) => `${i + 1}) ${ch}`),
    };
    if (c.pendingAi === "explanation") {
      const answers = c.answerIndices && c.answerIndices.length > 0 ? c.answerIndices : [c.answerIndex];
      return { ...base, officialAnswer: answers.map((a) => a + 1) };
    }
    return base;
  });
  return `다음 ${items.length}문제를 처리해줘.\n\n${JSON.stringify(items, null, 1)}`;
}

function parseResponse(text: string, targets: FillTarget[]): FillResult[] {
  const start = text.indexOf("[");
  const end = text.lastIndexOf("]");
  if (start < 0 || end <= start) throw new Error("AI 응답에서 JSON을 찾지 못했습니다.");
  const parsed: unknown = JSON.parse(text.slice(start, end + 1));
  if (!Array.isArray(parsed)) throw new Error("AI 응답 형식이 올바르지 않습니다.");

  const byId = new Map(targets.map((t) => [t.id, t]));
  const results: FillResult[] = [];
  for (const raw of parsed) {
    if (!raw || typeof raw !== "object") continue;
    const r = raw as { id?: unknown; answer?: unknown; explanation?: unknown; uncertain?: unknown };
    const target = typeof r.id === "string" ? byId.get(r.id) : undefined;
    if (!target || typeof r.explanation !== "string" || !r.explanation.trim()) continue;

    const result: FillResult = { id: target.id, explanation: r.explanation.trim(), uncertain: r.uncertain === true };
    if (target.content.pendingAi === "answer") {
      const n = typeof r.answer === "number" ? r.answer : Number(r.answer);
      if (!Number.isInteger(n) || n < 1 || n > target.content.choices.length) continue;
      result.answerIndex = n - 1;
    }
    results.push(result);
  }
  return results;
}

async function fillChunk(targets: FillTarget[]): Promise<FillResult[]> {
  const provider = getProviderForRole("explain");
  const text = await provider.complete(
    [
      { role: "system", content: SYSTEM_PROMPT },
      { role: "user", content: buildUserMessage(targets) },
    ],
    { maxTokens: 4000, temperature: 0 },
  );
  return parseResponse(text, targets);
}

/** Runs one round: up to AI_FILL_BATCH × AI_FILL_PARALLEL questions, in parallel calls. */
export async function fillRound(targets: FillTarget[]): Promise<{ results: FillResult[]; errors: string[] }> {
  const chunks: FillTarget[][] = [];
  for (let i = 0; i < targets.length; i += AI_FILL_BATCH) chunks.push(targets.slice(i, i + AI_FILL_BATCH));
  const settled = await Promise.allSettled(chunks.map(fillChunk));
  const results: FillResult[] = [];
  const errors: string[] = [];
  for (const s of settled) {
    if (s.status === "fulfilled") results.push(...s.value);
    else errors.push(s.reason instanceof Error ? s.reason.message : String(s.reason));
  }
  return { results, errors };
}

/** Applies an AI result to the stored content. */
export function applyFill(content: QuestionContent, result: FillResult): QuestionContent {
  const next: QuestionContent = { ...content, explanation: result.explanation, pendingAi: undefined };
  const aiFilled = { ...(content.aiFilled ?? {}), explanation: true, uncertain: result.uncertain || undefined };
  if (content.pendingAi === "answer" && result.answerIndex !== undefined) {
    next.answerIndex = result.answerIndex;
    next.answerIndices = undefined;
    next.unanswered = undefined;
    aiFilled.answer = true;
  }
  next.aiFilled = aiFilled;
  return next;
}
