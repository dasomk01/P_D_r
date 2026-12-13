# 내분비-대사학 문풀 – 인수인계

- 앱 주소(같은 주소로 계속 publish): https://claude.ai/artifact/UfVc7AysU7Hjp9HhyQ98GA (slug `e006a2be-00d5-444c-b704-94447ccab01b`)
  - 다시 publish: `publish_files(slug, base_version, files=[{as:'index.html', path:'…/quiz-app/endo/endo-app.html'}])` – capabilities 는 생략하면 그대로 유지.
  - 저장: 기록 `st/<UID>`, 메모 `memo/<UID>` + `~1..~3`, 진단 로그 `st/<UID>~log`. capabilities: db 규칙 st·memo(owner), st/{self}·memo/{self}(interact) + user (손주술과 같음).
  - 16MB 한도: 빌드가 그림을 폭 1000px·JPEG 품질 62로 줄이고 같은 그림은 한 번만 넣음. 빌드 끝 줄 `(문항 수, 바이트)` 확인.
- 템플릿: 손주술 `claude/sonju-quiz-app-7neqye:quiz-app/sonju/` (app.html·mk.py·build·lessons·crop·terms·SPEC). 손주술 전용 기능(정연준 4주제 칩, 두아람 함정 변형 칩, 유희철 한글 뜻, 정태오 R형, 교수별 🧭 노트, 강상율 범위 판정 줄, 🏥국시)은 앱·빌드 모두에서 뺌.

## 파일
| 파일 | 내용 |
|---|---|
| `app.html` | 앱 템플릿(빌드가 __DATA__ 등 채움) |
| `mk.py` | 카드 → 앱 HTML |
| `build_endo.py` | 빌드. `python3 build_endo.py` → `endo-app.html`; `ONLY=코드1,코드2` → `test-app.html`(점검), `ONLY=… PUB=1` → endo-app.html |
| `lessons.py` | 수업 순서·야마 구역 배치(L_*.py 모음), 학습지 이름 W |
| `SPEC.md` | 서브에이전트 작업 규칙(수업 한 묶음) |
| `terms.py` | STT 음차어 → 「한글(영어)」 (티야·탈야·형성평가 문제/선지, 모든 근거·해설·메모) – 내분비 용어 나오면 추가 |
| `crop.py` | 학습지 쪽 이미지에서 그림 자르기 |
| `yrep_*.py` | RG={카드키:같은 문제 이름} – 묶음이 주제 단위일 때 킹야를 같은 문제끼리만 셈 |
| `memo_check.py` | 💬 메모 답 대상 찾기(새 메모 + 답 뒤 다시 쓴 메모) |

빌드가 읽는 선택 파일: q*_*.py(티야/탈야)·area_*(OVR)·y_*·yx_*·yexp_*(EXP/CLS)·yimg_*(IMG/NOTE)·ansfix*(F/DROP/NOINH)·fq_*(FQ)·tq_*(TQ)·tyb.py(TYB)·fix_choices*(FIX)·stemfix_*(STEMX)·sg_*/sgb_*/subj_*·memo_ans_*(A)·audit/oos/*.json·audit/trim/drop*.json·audit/g*.json.

## 💬 메모 답 절차
1. `db_list`/`db_get` 으로 `memo/<UID>`, `memo/<UID>~1..~3` 읽어 JSON 저장 → `python3 memo_check.py m0.json m1.json …`
2. 나온 카드마다 답을 `memo_ans_<MMDD>_<HHMM>.py`(KST, 새 파일) 에 `A={'카드키(en- 뺀 것)':'답'}` – 파일 이름순 = 시각순이라 같은 카드 답은 이어 붙고 최신이 아래.
3. 앱에선 메모 단 사람에게만 「💬 내 메모에 대한 답」으로 보임. 커밋하면 그 시각이 「답한 시각」이 되어 다음 점검 때 이후 메모만 다시 잡힘.

## 티야방
- 구글 문서 「6. 내분비대사학」 id `1SqjfzbNAUzV4Xow-AoPPp-vuflnnYliDVwjdbsUoGMk` – 교수별 탭(1차_N/2차_N), 표: 페이지 | 슬라이드 캡처 | 교수님 멘트. 그림까지 보려면 Drive download_file_content(exportMimeType application/pdf) → pdftoppm.
- 반영 파일: tyb.py(TYB 기존 문항 연결), tq_tyb.py(티야방 새 문항). 동기 이름은 쓰지 않음(교시·쪽만).
- 진도표 탭: **12/21 1·2교시 1차 시험, 12/29 1·2교시 2차 시험**(Somed 시간표엔 해당 칸이 수업으로, 시험은 12/30으로 나옴 – 사용자 확인 필요).
- 진흥용 2교시 강의록 노란 별 = 교수님이 배포본엔 빼고 수업 화면에만 띄운 별표를 사용자가 개수까지 맞춰 옮긴 것(12/13 사용자) → [필기] 티야.

## 진행 기록
- 학습지: 「2026 내분비대사학 학습지_최종」 id `95753b77-cb6c-4c73-b14f-cf00df21515c`(741쪽, 목차 확정 – 12/13 확인).
- 12/11(금) 1–4교시 내분비 수업 있음(시간표에 12/13 추가됨): 1 박지현 소개·2 진흥용 역사·3 박지현 구조·작용기전·4 이경애 분비조절·진단 – 강의록·STT 있음.
- 12/14: 메모 4개 답(memo_ans_1214_0345.py) → publish v5.
- 12/13: 티야방 12/11 반영(tyb.py TYB 64·tq_tyb.py 7) + hist 별표 [필기] 재판정(탈야→티야 5, 새 s02-51–56) + 1차/2차 시험 필터 → publish v4 (255문항: 티야 97·탈야 85·야마 70·형성평가 3). s02-34(p.18 별표 쪽인데 STT 22:57 「이번엔 몰라도 돼요」)는 사용자 결정으로 티야 유지(별표 우선). 사용자 티야방 담당: 12/17 6교시 선천 대사질환(김진규), 마감 12/18 자정.
- 12/13: 총론 7–37쪽 야마(gen) 72문제→67장(쪽별 대조 빠진 0, 정답 수정 0, 채점제외 8, oos 1·읽기 20) → publish v3 (242문항: 티야 60·탈야 109·야마 70·형성평가 3). 묶음(fam)은 주제 단위라 킹야는 yrep_gen.py RG(같은 문제끼리)로 계산 – build 에 RG 지원 추가. gen 야마 수업 배치: intro 2·hist 20·mech 6·reg 39.
- 12/13: 12/11 수업 4개 → publish v2 (175문항: 티야 60·탈야 109·야마 3·형성평가 3). intro 티야10·탈야27, hist 티야23·탈야27·야마3(recomb-2022 채점제외·oos), mech 티야7·탈야30, reg 티야20·탈야25·형성평가3(원문1·변형2, p.12 「inappropriately normal」 정정 반영). 총론 7–37 야마(gen) 진행 중. reg p.4 빨간 손글씨, intro 13:08 「시범 문제」.
- 12/12: 템플릿 세팅, 빈 앱 publish(v1). 시간표 확인 – 12/14–12/29 내분비 수업, 12/30 시험. Somed 자료 아직 없음(12/14 1교시 강의록·STT·학습지 모두 missing), 내분비 학습지 미등록. 티야방 링크 대기.

## 시간표 (Somed get_week_schedule)
| 날짜 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| 12/11 금 | 박지현 | 진흥용 | 박지현 | 이경애 | | |
| 12/14 월 | 김민선 | 박지현 | 이경애 | 박지현 | 진흥용 | 이종명 |
| 12/15 화 | 진흥용 | 김민선 | 진흥용 | 윤현조 | | |
| 12/16 수 | 윤현조 | 진흥용 | 진흥용 | 박지현 | 박지현 | 윤현조 |
| 12/17 목 | 이경애 | 이경애 | 박지현 | 박지현 | 김진규 | 김진규 |
| 12/18 금 | 이경애 | 이경애 | 박지현 | 진흥용 | | |
| 12/21 월 | 박지현 | 진흥용 | 이경애 | | | |
| 12/22 화 | 박지현 | 진흥용 | 이경애 | 이경애 | | |
| 12/23 수 | 이경애 | 박지현 | 박지현 | 진흥용 | 진흥용 | 김민선 |
| 12/24 목 | 이경애 | 신유섭 | 신유섭 | 김경민 | 김경민 | |
| 12/28 월 | 황승배 | 황승배 | 임석태 | | | |
| 12/29 화 | 박지현 | 진흥용 | 박지현 | | | |
