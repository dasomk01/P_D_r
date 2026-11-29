# 손상과 주술기의학(손주술) 문풀 – 인수인계

- 앱 주소(같은 주소로 계속 업데이트): https://claude.ai/artifact/64SCt6sGVD95SEdN8Ps3bM
  - 앱 키 `sonju-app` (문제 키 `sj-…`). **이과 앱(`quiz-app/ent`, 브랜치 claude/ent-quiz-app-7995rr)과 같은 템플릿·기능**.
  - 저장 경로: 기록 `st/<UID>`, 메모 `memo/<UID>` + `~1..~3`. capabilities: db 규칙 st/memo(owner), st/{self}/memo/{self}(interact) + user. 다시 publish 할 때 생략하면 그대로 유지.
  - 이과 앱과 다른 점: 🔥 칩 = 「출제경향 예상문제」(영역 `출제경향`), 👀 localStorage 키 `sonju-rv`.
- 빌드: `python3 build_sonju.py` → `sonju-app.html` (errs·dup·구역누락·answer-much-longer 모두 비어야 함)
- 브랜치: `claude/sonju-quiz-app-7neqye` (이 세션 지정 브랜치)

## 파일
| 파일 | 역할 |
|---|---|
| `app.html`, `mk.py` | 이과 앱 템플릿·빌더 |
| `lessons.py` | MODS(티야 수업 순서)·YMODS(야마)·YSEC(구역→수업)·YSRC(근거)·PRE·PREFAM |
| `build_sonju.py` | 빌드. 선택 모듈은 있으면 읽음: tq_tyb(TQ)·fq_fh(FQ)·fix_choices*(FIX)·yexp_*(EXP/CLS)·tyb(TYB)·yimg_*(IMG/NOTE)·yx_*(X)·ansfix(F)·memo_ans(A)·audit/g*.json |
| `q*.py` | 티야 `(영역, 키, 문제, [선지5], 정답번호(1), 해설, [선지별해설5], 근거)` |
| `y_*.py` | 야마 `(구역, 묶음, 연도, 번호, 문제, [선지], [정답], 학습지 해설 요약, [메모], 출제교수)` – 이과와 동일 규칙 |
| `crop.py`, `img/` | 학습지 쪽 이미지에서 그림 자르기 |
| `NOTES_src.md` | 수업별 자료 fileId·빠진 자료 |
| `출제경향.md` | 교수별 출제 방식 발언(STT 원문·시각) |

## 학습지 구조 (확인함)
- 학습지 661쪽. **기출은 단원마다 안에 섞여 있음**(단원 표지 쪽 = 연도별 출제 교수 표, 이어서 2025→2023→2022→…→2010 순). 따로 모인 3개년 기출 단원 없음.
- 목차 오류 확인(11/29, 페이지 이미지): 외과 감염 = **615–640**(615 표지, 616–640 「임상의학입문2 – 수술 부위 감염」 2020→2008, 그림 없음). 혈관 질환·인터벤션(한영민) = **641–661**(641 「한영민 교수님」 간지, 642 표지, 643–661 문제 2025→2011, 그림 많음 – ABI·CTA·혈관조영). 616–661에 **신현백 교수 단원 없음**. → Somed 목차는 사용자 확인 전 그대로(저장 안 함).

## 지금 상태
- 11/29: 빈 앱 publish. 수업 채우기 시작 전.

## 남은 일
- 지난 수업(11/23 5교시 ~ 11/27 4교시) 티야·야마 채우기 → 이후 수업 매번 추가.
