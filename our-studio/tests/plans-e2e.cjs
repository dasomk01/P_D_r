// 우리 계획(신년·월간·결산) 종단 간 검증: 두 사람(토끼·곰)이 동시에 사용
// 실행: BASE=http://localhost:3100 node tests/plans-e2e.cjs  (로컬 Supabase 전용)
const { chromium } = require("playwright");
const { createClient } = require("@supabase/supabase-js");
const fs = require("fs");
const path = require("path");

const BASE = process.env.BASE || "http://localhost:3100";
const SHOTS = path.join(__dirname, ".artifacts", "plans");
fs.mkdirSync(SHOTS, { recursive: true });
let passed = 0;
function ok(cond, msg) {
  if (!cond) throw new Error("FAIL: " + msg);
  passed++;
  console.log("✓", msg);
}
const kstToday = () => new Date(Date.now() + 9 * 3600e3).toISOString().slice(0, 10);
const addMonths = (m, n) => {
  const [y, mo] = m.split("-").map(Number);
  const i = y * 12 + mo - 1 + n;
  return `${Math.floor(i / 12)}-${String((i % 12) + 1).padStart(2, "0")}`;
};

async function login(browser, email, viewport = { width: 1360, height: 900 }) {
  const ctx = await browser.newContext({ viewport, locale: "ko-KR", timezoneId: "Asia/Seoul" });
  const page = await ctx.newPage();
  page.on("pageerror", (e) => console.log(`[pageerror ${email}]`, e.message));
  page.on("dialog", (d) => d.accept());
  await page.goto(BASE + "/login");
  await page.fill('input[type="email"]', email);
  await page.fill('input[type="password"]', "test-pass-1234");
  await page.click('button[type="submit"]');
  await page.waitForURL((u) => !u.pathname.startsWith("/login"), { timeout: 30000 });
  return { ctx, page };
}
const shot = async (page, name) => {
  await page.waitForTimeout(500);
  await page.screenshot({ path: path.join(SHOTS, name + ".png"), fullPage: true });
};

(async () => {
  if (!/127\.0\.0\.1|localhost/.test(process.env.NEXT_PUBLIC_SUPABASE_URL)) throw new Error("로컬 Supabase 에서만 실행하세요");
  const admin = createClient(process.env.NEXT_PUBLIC_SUPABASE_URL, process.env.SUPABASE_SERVICE_ROLE_KEY, { auth: { persistSession: false } });
  // 로컬 테스트 DB 정리
  for (const t of ["month_photos", "month_reviews", "plan_items", "goals"]) await admin.from(t).delete().not("id", "is", null);
  const { data: mem } = await admin.from("members").select("user_id,display_name");
  const bunny = mem.find((m) => m.display_name === "토끼").user_id;
  const bear = mem.find((m) => m.display_name === "곰").user_id;
  const month = kstToday().slice(0, 7);
  const year = Number(month.slice(0, 4));
  const prev = addMonths(month, -1);

  const browser = await chromium.launch();
  try {
    const A = await login(browser, "bunny@ourstudio.test");
    const B = await login(browser, "bear@ourstudio.test");

    // 1. 홈 = 우리 계획
    await A.page.goto(BASE + "/");
    await A.page.waitForSelector('[data-testid="new-year-cta"]');
    ok(await A.page.isVisible(`text=${year}년 신년 계획을 세워볼까요?`), "첫 화면이 '우리 계획' — 목표가 없으면 신년 계획 안내");

    // 2. 신년 계획: 각자 / 함께 / 계정 목표
    await A.page.goto(`${BASE}/plans/year/${year}`);
    await B.page.goto(`${BASE}/plans/year/${year}`);
    const addGoal = async (page, laneKey, { title, category = "", target = "", unit = "" }) => {
      const lane = page.locator(`[data-testid="year-lane-${laneKey}"]`);
      await lane.locator('button:has-text("+ 목표 추가")').click();
      await lane.locator('input[aria-label="목표"]').fill(title);
      if (category) await lane.locator('input[aria-label="분야"]').fill(category);
      if (target) await lane.locator('input[aria-label="숫자 목표"]').fill(target);
      if (unit) await lane.locator('input[aria-label="단위"]').fill(unit);
      await lane.locator('button:has-text("저장")').click();
      await lane.locator(`[data-testid="goal"]:has-text("${title}")`).waitFor();
    };
    await addGoal(A.page, `p:${bunny}`, { title: "해부학 A 받기", category: "공부" });
    await addGoal(B.page, `p:${bear}`, { title: "매주 운동 3번", category: "건강" });
    await addGoal(A.page, "shared", { title: "제주도 여행 가기", category: "여행" });
    await addGoal(A.page, "a:med-toon", { title: "팔로워 1000명", target: "1000", unit: "명" });
    ok(true, "각자·함께·계정 목표 추가");
    await B.page.locator(`[data-testid="year-lane-p:${bunny}"] >> text=해부학 A 받기`).waitFor({ timeout: 15000 });
    await A.page.locator(`[data-testid="year-lane-p:${bear}"] >> text=매주 운동 3번`).waitFor({ timeout: 15000 });
    ok(true, "서로의 목표가 실시간으로 보임");
    const acct = A.page.locator('[data-testid="year-lane-a:med-toon"] [data-testid="goal"]');
    await acct.locator("text=지금 0 / 1000").click();
    await acct.locator('input[aria-label="현재 값"]').fill("250");
    await acct.locator('button:has-text("저장")').click();
    await acct.locator("text=25%").waitFor();
    ok(true, "숫자 목표 진행 값 입력 → 25%");
    await shot(A.page, "01-year");

    // 3. 이달 계획
    await admin.from("plan_items").insert({ month: prev, scope: "personal", owner: bunny, title: "지난달 못 한 독서", created_by: bunny });
    await A.page.goto(`${BASE}/plans/${month}`);
    await B.page.goto(`${BASE}/plans/${month}`);
    const addItem = async (page, laneKey, title, goal) => {
      const lane = page.locator(`[data-testid="lane-${laneKey}"]`);
      await lane.locator("input[placeholder='+ 할 일 추가']").fill(title);
      if (goal) await lane.locator('select[aria-label="연결할 목표"]').selectOption({ label: goal });
      await lane.locator('button:has-text("추가")').click();
      await lane.locator(`text=${title}`).waitFor();
    };
    await addItem(A.page, `p:${bunny}`, "해부학 1회독", "해부학 A 받기");
    await addItem(A.page, `p:${bunny}`, "기출 풀기");
    await addItem(B.page, "shared", "제주 숙소 예약", "제주도 여행 가기");
    ok(true, "이달 할 일 추가 (목표 연결 포함)");
    await A.page.locator('[data-testid="lane-shared"] >> text=제주 숙소 예약').waitFor({ timeout: 15000 });
    await B.page.locator('[data-testid="lane-shared"] input[aria-label="제주 숙소 예약"]').check();
    await A.page.waitForFunction(() => document.querySelector('[data-testid="lane-shared"] input[aria-label="제주 숙소 예약"]')?.checked, null, { timeout: 15000 });
    ok(true, "곰이 체크한 함께 할 일이 토끼 화면에 실시간 반영");
    await A.page.locator(`[data-testid="lane-p:${bunny}"] input[aria-label="해부학 1회독"]`).check();
    await A.page.locator(`[data-testid="lane-p:${bunny}"] >> text=1/2 · 50%`).waitFor();
    ok(true, "칸별 달성률 표시 (1/2 · 50%)");
    await A.page.click('button:has-text("지난달 못 끝낸 것 1개 가져오기")');
    await A.page.locator(`[data-testid="lane-p:${bunny}"] >> text=지난달 못 한 독서`).waitFor();
    ok(true, "지난달 못 끝낸 할 일 이월");
    const { data: doneRow } = await admin.from("plan_items").select("done_by,done_at").eq("title", "제주 숙소 예약").single();
    ok(doneRow.done_by === bear && doneRow.done_at, "누가 언제 완료했는지 기록");
    await A.page.goto(`${BASE}/plans/year/${year}`);
    await A.page.locator('[data-testid="year-lane-shared"] [data-testid="goal"] >> text=100%').waitFor();
    ok(true, "연결된 할 일 완료 → 신년 목표 진행률 반영");
    await A.page.goto(`${BASE}/plans/${month}`);
    await shot(A.page, "02-month");

    // 4. 월말 결산
    await A.page.goto(`${BASE}/plans/${month}/review`);
    await B.page.goto(`${BASE}/plans/${month}/review`);
    const form = A.page.locator('[data-testid="my-review"]');
    await form.locator('[role="radio"]').nth(4).click();
    await form.locator('input[aria-label="잘한 점"]').fill("해부학 1회독 끝!");
    await form.locator('input[aria-label="다음 달 다짐"]').fill("기출 2회독");
    await form.locator('textarea[aria-label="서로에게 한마디"]').fill("시험기간에 같이 공부해줘서 고마워 🐻");
    await form.locator('button:has-text("회고 저장")').click();
    await form.locator("text=저장했어요").waitFor();
    ok(true, "한 줄 회고 + 기분 + 서로에게 한마디 저장");
    await B.page.locator('[data-testid="partner-review"] >> text=해부학 1회독 끝!').waitFor({ timeout: 15000 });
    await B.page.locator('[data-testid="letters"] >> text=시험기간에 같이 공부해줘서 고마워').waitFor();
    ok(true, "곰 화면에 토끼의 회고와 한마디가 실시간으로 보임");
    const bsb = createClient(process.env.NEXT_PUBLIC_SUPABASE_URL, process.env.NEXT_PUBLIC_SUPABASE_ANON_KEY, { auth: { persistSession: false } });
    await bsb.auth.signInWithPassword({ email: "bear@ourstudio.test", password: "test-pass-1234" });
    const tamper = await bsb.from("month_reviews").update({ good: "조작" }).eq("author", bunny).eq("month", month).select();
    ok((tamper.data ?? []).length === 0, "RLS: 상대방 회고는 고칠 수 없음");
    const bf = B.page.locator('[data-testid="my-review"]');
    await bf.locator('textarea[aria-label="서로에게 한마디"]').fill("토끼 덕분에 한 달 잘 버텼어");
    await bf.locator('button:has-text("회고 저장")').click();
    await bf.locator("text=저장했어요").waitFor();
    ok((await A.page.locator('[data-testid="review-total"]').innerText()).includes("%"), "결산 달성률 표시");

    // 사진
    const pic = path.join(SHOTS, "memory.jpg");
    const pp = await browser.newPage({ viewport: { width: 1200, height: 800 } });
    await pp.setContent('<div style="width:1200px;height:800px;background:linear-gradient(135deg,#d8aeb0,#1b2540);display:flex;align-items:flex-end;padding:50px;box-sizing:border-box;font:600 64px Georgia;color:#fff">Jeju 🌊</div>');
    await pp.screenshot({ path: pic, type: "jpeg" });
    await pp.close();
    await A.page.setInputFiles('[data-testid="photo-input"]', [pic, pic]);
    await A.page.waitForFunction(() => document.querySelectorAll('[data-testid="month-photos"] figure').length === 2, null, { timeout: 30000 });
    ok(true, "이달의 사진 여러 장 올리기");
    await A.page.locator('[data-testid="month-photos"] figure').nth(1).locator('button:has-text("대표로")').click();
    await A.page.locator("text=Photo of the month").waitFor();
    ok(true, "대표 사진 지정 → 결산 맨 위에 표시");
    await A.page.reload();
    await A.page.locator('[data-testid="letters"] >> text=토끼 덕분에 한 달 잘 버텼어').waitFor();
    await shot(A.page, "03-review");

    // 5. 홈 · 기록 · 작업실
    await A.page.goto(BASE + "/");
    await A.page.locator('[data-testid="latest-letter"] >> text=토끼 덕분에 한 달 잘 버텼어').waitFor();
    ok(true, "홈에 상대방이 남긴 최신 한마디 표시");
    ok(!(await A.page.isVisible('[data-testid="new-year-cta"]')), "목표가 생기면 신년 계획 안내는 사라짐");
    await shot(A.page, "04-home");
    await A.page.goto(BASE + "/plans");
    await A.page.locator('[data-testid="archive-month"]').first().waitFor();
    ok((await A.page.locator('[data-testid="archive-month"]').count()) >= 2, "지난 기록: 이번 달·지난달 카드");
    await A.page.goto(BASE + "/plans/review");
    await A.page.waitForURL(new RegExp(`/plans/${month}/review$`));
    ok(true, "메뉴 '월말 결산' → 이번 달 결산으로 이동");
    await A.page.goto(BASE + "/content");
    await A.page.locator("text=Next up · 다음 제작 추천").first().waitFor();
    ok(true, "기존 인스타 대시보드는 '인스타 작업실'(/content)로 이동, 그대로 동작");

    // 6. 모바일
    const M = await login(browser, "bunny@ourstudio.test", { width: 390, height: 844 });
    await M.page.goto(BASE + "/");
    await M.page.waitForSelector("text=이번 달");
    await shot(M.page, "m1-home");
    const sw = await M.page.evaluate(() => document.documentElement.scrollWidth);
    ok(sw <= 391, `모바일 홈 가로 스크롤 없음 (${sw})`);
    await M.page.goto(`${BASE}/plans/${month}/review`);
    await M.page.waitForSelector('[data-testid="my-review"]');
    await shot(M.page, "m2-review");
    ok((await M.page.evaluate(() => document.documentElement.scrollWidth)) <= 391, "모바일 결산 가로 스크롤 없음");

    console.log(`\nALL PASSED (${passed})`);
  } catch (e) {
    console.error(e);
    process.exitCode = 1;
  } finally {
    await browser.close();
  }
})();
