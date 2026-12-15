import "server-only";

import type { QuestionContent } from "@/lib/questions";

/**
 * 동기(숭🐵)가 공개 배포한 "숭야마" 사이트의 임종평 기출 문제은행을 가져온다.
 *
 * 그 사이트는 문제 데이터를 별도 API가 아니라 Next.js 정적 청크 안에
 * `JSON.parse('[...]')` 형태로 번들해 둔다. 청크 파일명은 배포할 때마다
 * 바뀌므로 고정 URL을 쓰지 않고, 페이지 HTML → 그 페이지가 불러오는
 * 청크들 → 청크 안에 적힌 다른 청크 경로 순으로 따라가며
 * `"id":"imjongpyeong:` 문자열이 든 청크를 찾는다.
 *
 * 데이터는 우리 저장소(공개)에 커밋하지 않고, 가져오기를 누를 때마다
 * 원본 사이트에서 최신본을 받아 온다 — 동기가 정답·해설을 채우면
 * 다시 가져오기만 해도 반영된다.
 */

export const IMJONGPYEONG_SITE = "https://suoong-yama.vercel.app";
export const IMJONGPYEONG_PAGE = `${IMJONGPYEONG_SITE}/imjongpyeong`;
const ID_MARKER = '"id":"imjongpyeong:';

/** Shape of one question in the source site's bundle (only the fields we use). */
export interface ImjongpyeongSourceQuestion {
  id: string;
  kind: string;
  num: number;
  stem: string;
  choices: string[];
  year: number;
  round: string;
  answer: number[];
  answerRaw: string;
  explanation: string;
  explanationSource?: string;
  incomplete: boolean;
  topic: string;
  unit2026: string;
}

async function fetchText(url: string): Promise<string> {
  const res = await fetch(url, { cache: "no-store" });
  if (!res.ok) throw new Error(`${url} 를 불러오지 못했습니다 (HTTP ${res.status}).`);
  return res.text();
}

/** Decodes the body of a single-quoted JS string literal. */
function decodeJsSingleQuoted(body: string): string {
  let out = "";
  for (let i = 0; i < body.length; i++) {
    const ch = body[i];
    if (ch !== "\\") {
      out += ch;
      continue;
    }
    const next = body[++i];
    switch (next) {
      case "n": out += "\n"; break;
      case "r": out += "\r"; break;
      case "t": out += "\t"; break;
      case "b": out += "\b"; break;
      case "f": out += "\f"; break;
      case "v": out += "\v"; break;
      case "0": out += "\0"; break;
      case "x":
        out += String.fromCharCode(parseInt(body.slice(i + 1, i + 3), 16));
        i += 2;
        break;
      case "u":
        if (body[i + 1] === "{") {
          const end = body.indexOf("}", i);
          out += String.fromCodePoint(parseInt(body.slice(i + 2, end), 16));
          i = end;
        } else {
          out += String.fromCharCode(parseInt(body.slice(i + 1, i + 5), 16));
          i += 4;
        }
        break;
      case "\n": break; // line continuation
      default: out += next; // \\  \'  \"  etc.
    }
  }
  return out;
}

/** Pulls every `JSON.parse('...')` array out of a chunk and keeps the 임종평 questions. */
function extractQuestions(chunk: string): ImjongpyeongSourceQuestion[] {
  const result: ImjongpyeongSourceQuestion[] = [];
  const re = /JSON\.parse\('((?:[^'\\]|\\[\s\S])*)'\)/g;
  for (const match of chunk.matchAll(re)) {
    if (!match[1].includes(ID_MARKER)) continue;
    const parsed: unknown = JSON.parse(decodeJsSingleQuoted(match[1]));
    if (!Array.isArray(parsed)) continue;
    for (const item of parsed) {
      if (item && typeof item === "object" && typeof item.id === "string" && item.id.startsWith("imjongpyeong:")) {
        result.push(item as ImjongpyeongSourceQuestion);
      }
    }
  }
  return result;
}

const CHUNK_PATH_RE = /(?:\/_next\/)?static\/[\w./-]*?chunks\/[\w.-]+\.js/g;

function chunkUrl(path: string): string {
  const clean = path.startsWith("/_next/") ? path : `/_next/${path}`;
  return `${IMJONGPYEONG_SITE}${clean}`;
}

/** Finds the data chunk by walking the page's chunk graph (bounded). */
export async function fetchImjongpyeongQuestions(): Promise<ImjongpyeongSourceQuestion[]> {
  const html = await fetchText(IMJONGPYEONG_PAGE);

  const queue: string[] = [];
  const seen = new Set<string>();
  const enqueue = (text: string) => {
    for (const m of text.matchAll(CHUNK_PATH_RE)) {
      const url = chunkUrl(m[0]);
      if (!seen.has(url)) {
        seen.add(url);
        queue.push(url);
      }
    }
  };
  enqueue(html);

  const MAX_CHUNKS = 120;
  let fetched = 0;
  while (queue.length > 0 && fetched < MAX_CHUNKS) {
    // A few at a time keeps this quick without hammering the friend's site.
    const batch = queue.splice(0, 6);
    fetched += batch.length;
    const texts = await Promise.all(batch.map((u) => fetchText(u).catch(() => "")));
    for (const text of texts) {
      if (text.includes(ID_MARKER)) {
        const questions = extractQuestions(text);
        if (questions.length > 0) return questions;
      }
      enqueue(text);
    }
  }
  throw new Error("숭야마 사이트에서 임종평 문제 데이터를 찾지 못했습니다. 사이트 구조가 바뀌었을 수 있어요.");
}

/** 협회가 '정답 없음'으로 처리한 문항 — 채점할 수 없으니 가져오지 않는다. */
export function isNoAnswerByBoard(q: ImjongpyeongSourceQuestion): boolean {
  return q.answer.length === 0 && q.answerRaw.replace(/\s/g, "").includes("정답없음");
}

function hasValidAnswer(q: ImjongpyeongSourceQuestion): boolean {
  return q.answer.length > 0 && q.answer.every((a) => Number.isInteger(a) && a >= 0 && a < q.choices.length);
}

/**
 * 원본 문항 + (있으면) 이전에 저장해 둔 content_json → 새 content_json.
 *
 * - 원본에 정답이 있으면 그게 공식 정답 — 예전에 AI가 골라 둔 정답은 덮어쓴다.
 * - 원본에 정답이 없으면 예전에 AI가 채운 정답을 유지하고, 그것도 없으면
 *   unanswered로 두고 AI 작업(pendingAi="answer")을 건다.
 * - 해설은 원본 해설 > 예전 AI 해설 순. 둘 다 없으면 AI가 쓰게 한다. 단,
 *   공식 정답이 AI 정답과 달라졌다면 예전 AI 해설은 틀린 근거이므로 버린다.
 */
export function toQuestionContent(q: ImjongpyeongSourceQuestion, prev?: QuestionContent | null): QuestionContent {
  const external = {
    externalId: q.id,
    year: q.year,
    round: q.round,
    num: q.num,
    unit: q.unit2026 || q.topic || "분류 전",
  };
  const sourceNote = `${q.year} 임종평 ${q.round} ${q.num}번 · 숭야마`;
  const sourceExplanation = q.explanation?.trim() ?? "";
  const prevAiAnswerKept = prev?.aiFilled?.answer && !prev.unanswered;

  let answerIndex: number;
  let answerIndices: number[] | undefined;
  let aiAnswer = false;
  let uncertain = false;
  let unanswered = false;
  if (hasValidAnswer(q)) {
    answerIndex = q.answer[0];
    answerIndices = q.answer.length > 1 ? q.answer : undefined;
  } else if (prevAiAnswerKept && prev.answerIndex >= 0 && prev.answerIndex < q.choices.length) {
    answerIndex = prev.answerIndex;
    aiAnswer = true;
    uncertain = Boolean(prev.aiFilled?.uncertain);
  } else {
    answerIndex = -1;
    unanswered = true;
  }

  let explanation = "";
  let aiExplanation = false;
  if (sourceExplanation) {
    explanation = sourceExplanation;
  } else if (prev?.aiFilled?.explanation && prev.explanation) {
    const officialChanged = !aiAnswer && !unanswered && prev.aiFilled.answer && prev.answerIndex !== answerIndex;
    if (!officialChanged) {
      explanation = prev.explanation;
      aiExplanation = true;
    }
  }

  const pendingAi: QuestionContent["pendingAi"] = unanswered ? "answer" : explanation ? undefined : "explanation";
  const aiFilled = aiAnswer || aiExplanation ? { answer: aiAnswer || undefined, explanation: aiExplanation || undefined, uncertain: uncertain || undefined } : undefined;

  return {
    stem: q.stem,
    choices: q.choices,
    answerIndex,
    answerIndices,
    explanation: explanation || "아직 해설이 없어요.",
    sourceNote: q.explanationSource === "AI" && sourceExplanation ? `${sourceNote} · 해설: 숭야마 AI 작성` : sourceNote,
    outOfScope: false,
    unanswered: unanswered || undefined,
    pendingAi,
    aiFilled,
    external,
  };
}
