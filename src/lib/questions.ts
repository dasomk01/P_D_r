export const QUESTION_CATEGORIES = ["야마그대로", "야마변형", "티야", "탈야"] as const;
export type QuestionCategory = (typeof QUESTION_CATEGORIES)[number];

export function isQuestionCategory(value: unknown): value is QuestionCategory {
  return typeof value === "string" && (QUESTION_CATEGORIES as readonly string[]).includes(value);
}

export interface QuestionContent {
  stem: string;
  choices: string[];
  /** 0-based index into choices. */
  answerIndex: number;
  explanation: string;
  sourceNote: string | null;
  /** true if this item (a 야마 item, typically) doesn't actually match the selected lecture session(s)' scope. */
  outOfScope: boolean;
  /**
   * 복수정답 문항(협회가 여러 보기를 정답 처리)일 때만 존재 — 이 중 하나를
   * 고르면 정답. 없으면 answerIndex 하나만 정답.
   */
  answerIndices?: number[];
  /**
   * 가져온 기출 중 아직 정답이 없는 문항(복원 중) — answerIndex가 -1이고
   * 풀이 목록에서 빠진다. AI가 정답을 채우거나 원본에 정답이 생기면 사라진다.
   */
  unanswered?: boolean;
  /** AI가 채워야 할 것: 정답+해설("answer") 또는 해설만("explanation"). 없으면 할 일 없음. */
  pendingAi?: "answer" | "explanation";
  /** AI가 채운 부분 — 풀이 화면에서 배지로 구분하고, 공식 정답이 생기면 덮어쓴다. */
  aiFilled?: { answer?: boolean; explanation?: boolean; uncertain?: boolean };
  /** AI 채우기가 이 문항에서 실패한 횟수 — 한도를 넘으면 더 시도하지 않는다. */
  aiFillFailures?: number;
  /** 외부 기출(예: 숭야마 임종평)에서 가져온 문항의 출처 정보. AI 생성 문항에는 없다. */
  external?: {
    externalId: string;
    year: number;
    round: string;
    num: number;
    unit: string;
  };
}

/** All accepted answers for a question (handles 복수정답). */
export function acceptedAnswers(content: QuestionContent): number[] {
  return content.answerIndices && content.answerIndices.length > 0 ? content.answerIndices : [content.answerIndex];
}

export type QuestionReviewStatus = "pending" | "approved" | "rejected";

export interface Question {
  id: string;
  course_id: string;
  category: QuestionCategory;
  content_json: QuestionContent;
  review_status: QuestionReviewStatus;
  review_notes: string | null;
  study_material_mapping_id: string | null;
  question_batch_id: string | null;
  created_at: string;
}

export type QuestionBatchStatus = "generating" | "done" | "error";

export interface QuestionBatch {
  id: string;
  course_id: string;
  status: QuestionBatchStatus;
  round: number;
  error_message: string | null;
  created_at: string;
}

export interface Attempt {
  id: string;
  question_id: string;
  selected: number[];
  correct: boolean;
  is_wrong: boolean;
  attempted_at: string;
}
