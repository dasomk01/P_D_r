# 🎓 올해 수업 기준 점검(11/26 강상율) – 창상 치유·PoOS·외과 감염 야마 전부. 묶음별.
# 올해 자료: 강의록 PDF 2개(12/9 사용자 업로드 – 「Wound Healing-1」 81쪽 · 「Principle of Operative Surgery」 118쪽, 쪽 번호는 PDF 실제 쪽) + STT 2개(7교시 약 53분 = PoOS·소독·멸균, 「1126 창상치유」 00:10–35:47).
# 외과 감염(SSI) 원인균·외과적/내과적 감염 비교·발열 시기는 강상율 강의록·STT 어디에도 없음(8교시 「소독과 멸균, 수술부위 감염 및 예방」 강의록·STT는 Somed에 없음). 발열 시기는 12/9 양재도, 술 전 금연·항생제 시점은 12/9 정연준 강의록에 있음. 묶음별 범위 판정·근거: audit/mv/rv_wound.json
_NR='🔎 올해 창상치유 STT엔 없지만 강의록 「Wound Healing-1」에 있음(쪽 근거: ✅ 범위 판정 줄) – 학습지 정답 그대로.'
_SSI='🔎 외과 감염(원인균·외과적/내과적 감염 비교·SSI 분류)은 올해 강상율 강의록 2개(WH 81쪽·PoOS 118쪽)·STT 2개 어디에도 없음 – 김종훈 교수님 옛 강의록 기준 학습지 해설로 판정.'
CLS = {
 'wound-infl': '🔎 STT 11/26 창상치유(사용자 업로드) 약 16:24–17:18: 「인플라메이터리 페이스 아주 초창기에 가장 중요한 것은 플래틀레트와 뉴트로필」, 혈소판이 지혈하고 neutrophil이 세균 증식을 직접 억제. angiogenesis·세포 증식은 증식기(20:47). → ② 그대로.',
 'wound-chronic': '🔎 STT 11/26 창상치유(사용자 업로드) 약 02:03: 「통상 3개월을 기준으로 해서 3개월이 넘어서도 운드가 힐링이 되지 않는다 – 크로닉 운드」, 기저질환(DM, venous ulcer = 판막 부전, pressure sore = 예방이 최선, 03:00–04:41). → 2025 ③ 그대로. 2012 객34(틀린 것)는 ②의 「6개월」이 틀린 설명 → ②로 정답 확정(ansfix).',
 'wound-clean': '🔎 STT 11/26 창상치유(사용자 업로드) 약 07:31–09:16 ⭐: 클린 운드는 수술실의 계획된 수술로 장·호흡기 등이 노출되지 않는 것(breast, thyroid, hernia), 수술 전·후 항생제 필요 없음, 「시험에 가장 많이 내는 거는 클린운드 … 항생제를 쓴다고 하면 오답」. dirty 대표 = colon perforation. → 갑상선 절제 그대로.',
 'wound-prolif': '🔎 STT 11/26 창상치유(사용자 업로드) 약 19:57–22:40: 증식기 = 세포 증식, collagen type 1·3로 scar, angiogenesis(DM·흡연이 방해) / remodeling(성숙기)은 MMP로 콜라겐 분해·합성. → ⑤ scar remodeling 그대로.',
 'wound-skinprep': '🔎 STT 약 12:07–12:44: 「클로르헥시딘은 포타딘에 비해 굉장히 우수 … 거의 모든 경우를 쓰고」, 약 18:57: 알코올이 1–2분 마르기 전 Bovie를 쓰면 불이 나 skin burn → ③ 클로르헥시딘-알코올이 우수가 정답, ⑤(즉시 절개) 틀림. 학습지 정답 그대로.',
 'wound-steril': '🔎 STT 약 04:05–04:57: 「멸균은 모든 미생물과 진균을 없애는 거」, 「소독은 인간에 유해한 미생물만」, 수술은 asepsis 상태 유지. 약 08:24: 청진기·혈압계는 소독만. → 2025 ③, 2023 ④ 학습지 정답 그대로.',
 'wound-mono': '🔎 STT 약 38:23–39:38: multifilament는 마찰력 커서 knot security 좋음, monofilament는 미끄러워 여러 번 매듭, 틈새 없어 세균에 유리, foreign body reaction 적어 쌍꺼풀 수술에. → ④ 그대로.',
 'wound-nonabs': '🔎 STT 약 40:33: 비흡수성 예로 실크, 내부 장기는 흡수성. Vicryl(흡수성)은 학습지 해설 근거. → ④ 그대로.',
 'wound-hts': '🔎 STT 11/26 창상치유(사용자 업로드) 약 24:32–27:33: 비후성 반흔은 「충분히 우리가 막을 수 있는」(열 손상, 과도한 장력·retraction), 「원래 있던 스카의 범위를 넘어가지 절대 않습니다」 / 켈로이드는 막을 수 없는 체질, 범위를 넘어 옆으로. 퇴행·4주·인종·호발 부위는 학습지 근거. → 학습지 정답 그대로.',
 'wound-htsen': '🔎 STT 11/26 창상치유(사용자 업로드) 약 24:32: 비후성 반흔은 막을 수 있음(④), 범위를 넘는 건 켈로이드(27:33). → ④ 그대로.',
 'wound-keloid': '🔎 STT 11/26 창상치유(사용자 업로드) 약 27:33–29:29: 켈로이드는 막을 수 없는 congenital 체질, 원래 흉터 범위를 넘어 옆으로, 수술 전 예전 수술 흉터를 보여 달라고 해 체질 확인, 레이저·MTX로 예방·완화. 「켈로이드 vs 비후성 구별이 가장 시험에 많이」(29:38). 호발 부위·인종·발생 시기는 학습지 근거. → 학습지 정답 그대로.',
 'wound-lac': '🔎 STT 11/26 창상치유(사용자 업로드) 약 04:41–06:39: abrasion(찰과상)·avulsion은 비틀림·끌림, 진피 안 넘으면 찰과상·넘으면 avulsion, 뾰족한 것이 관통하면 penetrating – 「잘 기술할 수 있어야」. 사진(칼에 베임)은 학습지. → Laceration 그대로.',
 'wound-lactx': '🔎 STT 약 33:20–34:19·37:25: 너무 촘촘하게(3 mm) 봉합하면 blood supply가 나빠 치유 방해, not too loose not too tight. 약 40:33: 피부는 stitch out 가능하니 비흡수성. 약 43:25: trunk는 2주 정도에 발사. → 2023 ③, 2021 ① 학습지 정답 그대로.',
 'wound-macro': '🔎 STT 11/26 창상치유(사용자 업로드) 약 15:25 ⭐: 「운드 실링 전 과정에서 가장 중요한 셀은 매크로파지」, 19:04 성장인자·사이토카인 분비로 증식·neovascularization·콜라겐 합성 전부 관여, 19:57 「이걸 가장 많이 물어보는」, 스테로이드가 억제. → macrophage 그대로.',
 'wound-phinfl': '🔎 STT 11/26 창상치유(사용자 업로드) 약 14:37: 첫 단계는 피가 멈추는 것(지혈), 그다음 세균 억제(neutrophil) – 염증기. 화학주성·상피세포 이동은 학습지 근거. → 학습지 정답 그대로.',
 'wound-phmat': '🔎 STT 11/26 창상치유 약 20:47 증식기에 흉터(콜라겐 1·3)가 「생기고」, 22:40 성숙기에 MMP로 「다듬음」. 2019 객1(반흔이 일어나는 시기)은 갈려 채점 제외, 2016 객1(수축)은 STT 밖, 2014 객1(성숙기 일 = 반흔)은 확인.',
 'wound-contract': _NR,
 'wound-perfcls': '🔎 STT 11/26 창상치유(사용자 업로드) 약 08:28–09:16: 「더티 운드는 가장 대표적인 게 콜론 퍼포레이션」(cancer obstruction, 닭뼈). → 불결 창상 그대로.',
 'wound-divcls': '🔎 STT 11/26 창상치유(사용자 업로드) 약 08:28: dirty 대표 = colon perforation(녹취 「게셀 …」 = 게실 추정). → 불결 그대로.', 'wound-gascls': '🔎 STT 11/26 창상치유(사용자 업로드) 약 07:31: clean-contaminated·contaminated는 이름만 – 위절제 = 청결-오염은 학습지 근거. → ② 그대로.', 'wound-cbd': '🔎 STT 11/26 창상치유(사용자 업로드) 약 07:31: 청결-오염은 이름만 – 담도 수술 분류는 학습지 근거. → ② 그대로.', 'wound-thycls': '🔎 STT 11/26 창상치유(사용자 업로드) 약 07:31: thyroid = clean wound, 항생제 불필요(09:16 ⭐). → ① 그대로.',
 'wound-rate': _NR, 'wound-intent': _NR, 'wound-principle': '🔎 STT 11/26 창상치유(사용자 업로드) 약 07:31–09:16: 항생제는 오염도에 따라 필요할 때만. 세척액·변연절제는 STT에 없음(학습지). → ② 그대로.', 'wound-irrig': _NR,
 'wound-submuc': _NR+' 2023 해설: 「위장관 봉합 시 점막하층을 반드시 포함」이라고 말씀.',
 'wound-or': '🔎 STT 약 06:48: 「수술실을 positive pressure … 양압으로 항상 하고 있고 헤파 필터」, 온도·습도(녹취 「18도에서 (2)4도, 30에서 60」), 약 07:29: 너무 건조하면 결막이 마르고 불꽃에 화재. → ③(음압) 틀린 설명, 학습지 정답 그대로. ①의 「16~24도」는 녹취상 18–24도와 조금 다르지만 학습지는 맞는 선지로 처리.',
 'wound-scrub': '🔎 STT 약 10:13–11:07: 밖에서 입었으면 수술실에 들어와 반드시 갈아입고, 상의는 하의 속에(「한 명도 거의 안 지켜요」). 손 씻기 시간은 7교시 녹음에 없음(2021 해설: 「가이드라인상 3분」). → ② 그대로.',
 'wound-thyprep': '🔎 STT 7교시 약 13:52–14:41: 절개 부위 중심에서 바깥으로 넓게, 약 18:57: 알코올은 마른 뒤. STT 11/26 창상치유(사용자 업로드) 약 07:31–09:16 ⭐: clean wound는 수술 전 항생제 불필요(쓴다고 하면 오답). → ① 그대로.',
 'wound-heal': '🔎 STT 11/26 창상치유(사용자 업로드) 약 14:37 첫 단계 지혈, 16:24 아스피린(수술 1주 전 중단), 19:04 macrophage 전 과정, 20:47 콜라겐 type 1·3, 22:40 「6주 정도 돼야 스킨 텐션이 80% … 100%가 되진 않지만」. → ④ 그대로.',
 'wound-factor': '🔎 STT 11/26 창상치유(사용자 업로드) 약 29:38: 창상 치유 인자 중 가장 중요한 것 DM·smoking·장기 스테로이드(+chemo 30:47). 흡연은 혈관 수축으로 blood supply 저하. → ④ 그대로.',
 'wound-nsaid': '🔎 STT 11/26 창상치유(사용자 업로드) 약 29:38: STT가 꼽은 인자는 DM·흡연·스테로이드·chemo(아스피린 16:24). NSAID는 학습지 근거. → ⑤ 그대로.', 'wound-htn': '🔎 STT 11/26 창상치유(사용자 업로드) 약 29:38: DM·흡연은 STT에서 인자로 언급, 고혈압은 언급 없음. → 고혈압 그대로.', 'wound-tensile': '⚖️ 올해 STT 11/26 창상치유 약 22:40: 6주에 80%, 「6주 동안 무리한 운동 말라」, 100%는 안 됨 → 학습지 ③(3주 일상생활)도 ①(완벽 회복)도 올해 기준 틀림 → 채점 제외.', 'wound-3wk': '⚖️ 올해 STT 11/26 창상치유 약 21:41–22:40 「6주 정도는 안정 … 6주가 지나야 80%」 – 선지(1–5주)에 6주가 없어 학습지 3주(옛 강의록)와 갈림 → 채점 제외(audit/wound_2026.md).', 'wound-neut': '🔎 STT 11/26 창상치유(사용자 업로드) 약 16:24–18:12: 염증기 초창기 neutrophil·platelet, chemo로 neutrophil 억제 시 치유 안 됨(항암 종료 3주 뒤 수술). 24–48시간 수치는 학습지. → 호중구 그대로.', 'wound-pcell': '⚖️ 올해 STT 11/26 창상치유 약 15:25: 「증식기에서 가장 중요한 셀은 macrophage, 성숙기는 fibroblast」 vs 학습지 「증식기에 가장 많은 세포 = 섬유아세포」 → 객관식은 채점 제외.', 'wound-tgf': _NR, 'wound-primary': '🔎 STT 11/26 창상치유(사용자 업로드) 약 07:31–08:28: clean은 계획된 수술의 상처, 천공 복막염은 dirty. 암 의심 생검 즉시 봉합은 학습지 근거. → ① 그대로.', 'wound-perfclose': _NR,
 'wound-ssiprev': '🔎 STT 약 12:07–12:44: 요즘은 클로르헥시딘이 포비돈을 대체(④ 틀림). 샤워·제모·손씻기 시간은 7교시 녹음에 없음. → ② 그대로.',
 'wound-bovie': '🔎 STT 약 26:27–28:08: Bovie는 cutting+hemostasis지만 지혈력이 크지 않아 눈에 보이는 혈관은 결찰, postop bleeding 주의, epidermis는 반드시 scalpel(화상 → scar). → ④ 그대로.',
 'wound-forcep': '🔎 STT 약 25:27: DeBakey는 혈관을 atraumatic하게 잡는 forceps. Adson(가장 작고 피부)은 학습지 해설 근거. → ① 그대로.',
 'wound-babcock': '🔎 STT엔 DeBakey만 언급 – Babcock은 학습지 해설 근거. → ② 그대로.',
 'wound-abxtime': _NR+' (예방적 항생제 – 절개 직전)',
 'wound-dirtysut': '🔎 STT 약 39:13: 「모노필라멘트는 서로 틈새가 없기 때문에 이물질이 끼지를 않아요 – 미세한 세균감염에 굉장히 유리 … 복막염 수술엔 거의 모노필라멘트」. → 오염 상처엔 monofilament·비흡수성(Prolene). 2019 객8은 학습지 정답 상자 ①(chromic)이 해설(Prolene)과 어긋나 ③으로 고침.',
 'wound-stitch': '🔎 STT 약 41:33–43:25 ⭐「이건 아마 시험에 자꾸 나온 것 같아요」: eyelid 2–3일로 가장 빠름(blood supply 좋음), trunk 약 2주, DM·흡연·항암이면 늘림. 부위별 일수 표는 학습지. → 2020 ③ 경부, 2019 ③ 관절 그대로.',
 'wound-saureus': _SSI,
 'wound-debr': _NR,
 'wound-prevent': '🔎 윤현조 교수님 문제(손씻기 5분 표준). 올해 STT엔 손씻기 시간 언급 없음, 강상율 시기 해설(2021 객9·2023 객72)은 「3분 허용」 – 그래도 정답 ④(빠른 경구식)는 확실해 그대로.',
 'wound-ssi-prev': _SSI+' STT 약 06:48 수술실 양압은 올해 수업 내용(2008 객79 「음압」이 틀림).',
 'wound-ssi-surg': _SSI+' 2019 객15는 학습지 답 ④(내인성)가 강의록 「endogenous origin 기회감염이 많다」와 어긋나 채점 제외.',
 'wound-ssi-surg2': _SSI+' 2008 객80은 정답 상자가 없어 채점 제외.',
 'wound-ssi-fever': _SSI, 'wound-ssi-def': _SSI,
 'wound-ssi-ok': _SSI+' 2012 객5 학습지 복수정답 ③④ 중 ③이 강의록과 어긋나 채점 제외.',
 'wound-ssi-prep': _SSI, 'wound-ssi-abxtime': _SSI, 'wound-ssi-risk': _SSI, 'wound-ssi-sa': _SSI,
 'wound-ssi-abxno': _SSI+' 2013 객11은 학습지 답 ②가 다른 해(①)와 다르고 해설자도 확신 없음 → 채점 제외.',
 'wound-ssi-abxno2': _SSI+' 2014 객49는 ②(유방절제·청결)·④(이미 감염 → 치료적) 해석이 갈려 채점 제외.',
 'wound-ssi-risk2': _SSI, 'wound-ssi-seroma': _SSI, 'wound-ssi-local': _SSI+' monofilament가 감염에 유리하다는 점은 올해 STT 약 39:13과 일치.',
 'wound-ssi-abscess': _SSI, 'wound-ssi-strep': _SSI, 'wound-ssi-clean': _SSI, 'wound-ssi-endo': _SSI, 'wound-ssi-turn': _SSI, 'wound-ssi-preop': _SSI, 'wound-ssi-dpc': _SSI,
}
# ── 12/5 카드별 재점검(올해 자료만: STT 11/26 7교시 강상율 + 사용자 업로드 STT 「1126 창상치유」). 표: audit/wound_2026.md
# 판정 a 올해 STT로 정답 확인 / b 올해 STT 기준 정답 다름(ansfix) / c 해석 갈림·맞는 답 없음(채점 제외) / d 올해 수업 범위 밖(학습지 기준) / e 학습지 정답 칸 오류
_P={'a':'✅ 판정 a(올해 STT로 정답 확인) · ','b':'✏️ 판정 b(올해 STT 기준 정답 바뀜) · ','c':'⚖️ 판정 c(올해 STT와 학습지 해석이 갈려 채점 제외) · ',
    'd':'📚 판정 d · 올해 수업 범위 밖(학습지 기준) – ','e':'✏️ 판정 e(학습지 정답 칸 오류 → 고침) · '}
_D='정답의 근거가 올해 강의록 2개·STT 2개에 없음 – 학습지 해설 기준 정답 유지.'
_DS='외과 감염(SSI) 원인균·분류·외과적/내과적 감염 비교는 올해 강상율 강의록 2개·STT 2개 모두 없음 – 학습지 해설(옛 김종훈·정연준·윤현조 강의록) 기준 정답 유지.'
_CONTR=(' ※ 「수축」 구분: 증식기 후반 myofibroblast가 상처 가장자리를 끌어당기는 wound contraction(2025 객52 ④처럼 증식기로 봄)과,'
        ' 성숙기에 흉터 자체가 줄어드는 scar contraction(성숙기)은 다른 개념 – 학습지는 「scar contraction·반흔 수축 = 성숙기」. 올해 STT엔 수축 언급 없음.')
V = {
 # 2025
 'y-wound-infl-2025':('a',None),
 'y-wound-chronic-2025':('a',None), 'y-wound-chronic-2025-객53':('a',None),
 'y-wound-clean-2025':('a',None), 'y-wound-clean-2025-객54':('a',None),
 'y-wound-prolif-2025':('a','🔎 STT 11/26 창상치유 약 20:47 「Proliferate(증식기)에서 제일 중요한 것은 스카가 생기는 건데 … 콜라겐 타입 1, 3」, 약 22:40 「Maturation 리모델링 … MMP에 의해서 콜라겐이 Breakdown과 Synthesis가 동시에 … 쭉 다듬는」. → 흉터가 「생기는」 것(콜라겐 침착)은 증식기지만, 흉터를 「다듬는」 scar remodeling은 성숙기 → ⑤가 증식기 기전이 아님. ④ myofibroblast의 wound contraction은 STT엔 없고 학습지(2025 해설)가 증식기로 봄 – 같은 학습지의 「반흔 수축 = 성숙기」(2016 객1·2013 객16)는 scar contraction이라 다른 개념.'+_CONTR),
 'y-wound-skinprep-2025':('a','🔎 STT 7교시 약 12:07–12:44 「클로렉시딘은 포타딘에 비해 … 굉장히 우수」「Chlorhexidine이 과거의 포타딘을 대체해서 거의 모든 경우를 쓰고」, 약 18:57 알코올이 마르기 전 Bovie를 쓰면 불이 붙어 skin burn(⑤ 틀림). ④ 제모 시점은 STT에 없음 – 학습지: 수술 당일(직전) clipper. → ③.'),
 'y-wound-steril-2025':('a',None),
 'y-wound-mono-2025':('a','🔎 STT 7교시 약 38:23 「멀티필라멘트실은 … 마찰력이 강해서 … 시큐어리티가 좋아요」(②는 multi), 약 39:13 「모노필라멘트는 … 틈새가 없기 때문에 이물질이 끼지를 않아요」, 약 39:13–39:38 「주변 조직과 리액션이 없기 때문에 … 포름바디 리액션이 적어서 … 쌍꺼풀 수술」. ④ foreign body reaction = 몸이 실을 이물질로 보고 일으키는 염증 반응 – mono는 적음. → ④.'),
 'y-wound-nonabs-2025':('d','STT 7교시 약 40:33은 비흡수성 예로 「실크」만, 내부 장기엔 흡수성 – Vicryl이 흡수성(polyglactin)이라는 건 학습지. → ④ 유지.'),
 'y-wound-hts-2025':('a','🔎 STT 11/26 창상치유 약 24:32–26:37: 비후성 반흔은 열 손상·「과도한 장력」(장시간 retraction)으로 생기고 「충분히 우리가 막을 수 있는」 것, 약 27:33 「하이퍼트로픽 스카는 원래 있던 스카의 범위를 넘어가지 절대 않습니다」(① 틀림), 켈로이드는 「컨제니탈」 체질(⑤는 켈로이드). 「4주 이내」·호발 부위는 학습지. → ④.'),
 'y-wound-keloid-2025':('a','🔎 STT 11/26 창상치유 약 24:32–27:33: 비후성 반흔 = 과도한 장력, 범위를 안 넘음 / 켈로이드 = 막을 수 없는 체질, 범위를 넘어 옆으로(① 틀림). → ④(비후성은 장력 큰 부위). 퇴행·발생 시기·관절은 학습지.'),
 # 2023
 'y-wound-lac-2023':('a',None),
 'y-wound-lactx-2023':('a','🔎 STT 7교시 약 33:20–34:19 너무 촘촘하면 blood supply가 나빠 치유 방해(② 틀림), 약 40:33 피부는 stitch out 가능하니 비흡수성(④ 흡수성 1차봉합 틀림) / STT 창상치유 약 07:31 clean은 수술실에서 생기는 계획된 상처, 일상에서 생긴 상처는 아님(⑤ 틀림). ①은 사진상 진피 넘음. 지연봉합(3–5일) 자체는 학습지. → ③.'),
 'y-wound-macro-2023':('a',None),
 'y-wound-phinfl-2023':('a','🔎 STT 11/26 창상치유 약 14:37 「운드 힐링의 첫 단계는 일단 피가 멈춰야 돼요」, 약 16:24 「인플라메이터리 페이스 아주 초창기에 가장 중요한 것은 플래틀레트와 뉴트로필」(지혈 = 염증기 초창기, 「4단계로 나누면 앞에 블리딩 컨트롤 단계」 10:14). 증식·반흔(콜라겐)은 증식기, 다듬기는 성숙기. → ⑤ 지혈.'),
 'y-wound-keloid-2023':('d','STT 11/26 창상치유 약 27:33은 켈로이드가 범위를 넘고(④ 맞음) 막기 어렵다(⑤ 맞음)까지만 – 호발 부위(관절엔 드묾, 흉부·목 호발)·인종·발생 시기는 학습지. → ① 유지.'),
 'y-wound-perfcls-2023':('a',None),
 'y-wound-submuc-2023':('d',_D+' (2023 학습지 해설: 「위장관 봉합 시 점막하층을 반드시 포함」)'),
 'y-wound-or-2023':('a','🔎 STT 7교시 약 06:48 「수술실을 positive pressure … 양압으로 항상 하고 있고 헤파 필터」 → ③ 음압이 틀린 설명. 같은 곳에서 온도·습도 「18도에서 (2)4도, 30에서 60」, 약 07:29 너무 건조하면 결막이 마르고 불꽃에 화재(②). ⚠️ ①의 「가능하면 낮게」·「16~24도」는 STT(너무 낮으면 저체온, 18–24도)와 조금 어긋나지만 2023 교수님 본인 시험 정답이 ③이라 ③ 유지.'),
 'y-wound-scrub-2023':('a',None),
 'y-wound-steril-2023':('a','🔎 STT 7교시 약 04:05 「ACC(소독 넓은 뜻)를 여러 가지 분류를 하는데 박테사이랄, Disinfection, Sterilization」 – 우리말 「소독」은 넓은 뜻(전체)과 좁은 뜻(disinfection)으로 둘 다 쓰임. 문제의 「유해한 균과 상재균을 모두 제거하는 소독」 = 모든 미생물 제거 = 멸균(04:05 「멸균은 모든 미생물과 진균을 없애는 거」, 04:57 「소독은 인간에 유해한 미생물만」). 약 08:24 청진기·혈압계는 「소독만 해도」(③⑤ 틀림), 수술기구는 멸균, 수술은 asepsis 유지(04:57). → ④.'),
 'y-wound-thyprep-2023':('a',None),
 # 2022
 'y-wound-hts-2022':('d','STT 11/26 창상치유 약 27:33은 「범위를 넘지 않음」(② 틀림)·켈로이드는 체질까지만 – 정답 ③ 「시간이 지나면서 퇴행」과 인종·호발 부위는 학습지. → ③ 유지.'),
 'y-wound-heal-2022':('a',None),
 # 2021
 'y-wound-lac-2021':('a',None),
 'y-wound-lactx-2021':('a','🔎 STT 7교시 약 40:33 피부는 stitch out 가능하니 비흡수성(② 틀림), 약 33:20 너무 촘촘하면 치유 방해(④ 틀림), 약 42:31 「아이리드가 제일 빨라요 … 2~3일」 blood supply 좋은 곳이 빠르고 약 43:25 trunk는 그보다 늦게(「한 2주」 – 녹취 불분명) → 3–5일(⑤)은 몸통엔 너무 이름. ③은 사진상 진피 넘음. → ① Nylon·7–10일.'),
 'y-wound-factor-2021':('a','🔎 STT 11/26 창상치유 약 29:38 「상상 치유에 영향을 주는 인자 중 … 가장 중요한 것은 DM, 그 다음에 smoking, … 스테로이드」, 「smoking은 (혈관을) constriction 시키기 때문에」. → ④ 흡연. ① B형 간염 「보균자」는 간 기능이 정상인 바이러스 보유 상태 – 「간염」은 간의 염증이지 상처 부위 염증·감염이 아니라 창상 치유 인자가 아님(간경변·간부전으로 영양·응고 장애가 있으면 별개).'),
 'y-wound-macro-2021':('a',None),
 'y-wound-tensile-2021':('c','올해 STT 11/26 창상치유 약 21:41–22:40 「6주 정도는 안정하라고 합니다 … 6주 정도 돼야지 스킨의 텐션이 한 80% … 80% 정도면은 일상생활을 하는 데는 … 부족함은 없기 때문에 … 6주 동안은 … 무리한 운동을 하지 말라」 → 학습지 정답 ③ 「3주면 일상생활 가능, 그동안 무리한 운동 금지」는 올해 수업(6주)과 어긋남. ① 「수개월에 걸쳐 완벽하게 회복」도 「100%가 되진 않지만」(22:40)으로 틀림, ②④⑤도 틀림 → 올해 기준 맞는 답 없음. 학습지 기준(옛 정성후 강의록: 3주에 일상생활 30% 장력)이면 ③.'),
 'y-wound-hts-2021':('a','🔎 STT 11/26 창상치유 약 27:33 「하이퍼트로픽 스카는 원래 있던 스카의 범위를 넘어가지 절대 않습니다」 → ⑤. 약 24:32 비후성은 막을 수 있음(④ 틀림), 켈로이드는 체질(27:33).'),
 'y-wound-thycls-2021':('a',None),
 'y-wound-ssiprev-2021':('d','STT 7교시 약 12:07–12:44는 클로르헥시딘이 포비돈을 대체(④ 틀림)까지만 – 정답 ② 수술 전날 CHG 샤워·제모 시점·손씻기 시간·항생제 세대는 학습지. → ② 유지.'),
 'y-wound-bovie-2021':('a',None),
 'y-wound-forcep-2021':('d','STT 7교시 약 24:34–25:27은 DeBakey(혈관을 atraumatic하게 잡음)만 – Adson(가장 작고 피부)은 학습지. → ① 유지.'),
 # 2020
 'y-wound-primary-2020':('d','STT 11/26 창상치유 약 07:31–09:16은 오염도 분류·dirty = colon perforation까지 – 「암 의심 병소 절제 생검은 즉시 봉합」은 학습지. → ① 유지.'),
 'y-wound-neut-2020':('a',None),
 'y-wound-hts-2020':('d','STT 11/26 창상치유 약 27:33은 「범위를 넘지 않음」(② 틀림)까지만 – 정답 ③ 「퇴행」은 학습지. → ③ 유지.'),
 'y-wound-perfcls-2020':('a',None),
 'y-wound-abxtime-2020':('d',_D+' (예방적 항생제 – 절개 직전)'),
 'y-wound-babcock-2020':('d','STT 7교시엔 DeBakey만 – Babcock은 학습지. → ② 유지.'),
 'y-wound-dirtysut-2020':('a','🔎 STT 7교시 약 38:23–39:13 「모노필라멘트는 … 틈새가 없기 때문에 이물질이 끼지를 않아요 … 미세한 세균감염에 … 굉장히 유리 … 복막염 수술엔 거의 모노필라멘트」, 약 40:33 피부는 stitch out 가능한 비흡수성 → 오염 상처엔 monofilament·비흡수성 = Prolene. → ①.'),
 'y-wound-stitch-2020':('d','STT 7교시 약 41:33–43:25 ⭐「이건 아마 시험에 자꾸 나온 것 같아요」: eyelid 2–3일로 가장 빠름, blood supply 좋은 조직이 빨리 발사, DM·흡연·항암이면 늘림 – 부위별 일수(목 3–5일 등)는 슬라이드 표라 녹음엔 안 나옴(학습지). → ③ 경부 유지.'),
 'y-wound-3wk-2020':('c','올해 STT 11/26 창상치유 약 21:41–22:40 「6주 정도는 안정하라고 합니다 … 6주가 지나야지 80% 장력」 → 올해 기준 답은 6주인데 선지(1–5주)에 없음. 학습지 ③ 3주는 옛 정성후 강의록(3주에 일상생활 30% 장력). 두 기준이 갈려 채점 제외.'),
 'y-wound-saureus-2020':('d',_DS),
 'y-wound-debr-2020':('d',_D),
 'y-wound-prevent-2020':('d','STT엔 면도·손씻기 시간·가운·식이·배액 내용 없음(윤현조 교수님 옛 문제) – 학습지 기준 ④ 빠른 경구식 유지.'),
 # 2019
 'y-wound-phmat-2019':('c','올해 STT 11/26 창상치유 약 20:47 「Proliferate(증식기)에서 제일 중요한 것은 스카가 생기는 건데 … 콜라겐 타입 1, 3」 → 올해 수업대로면 흉터가 「생기는(일어나는)」 시기는 증식기(=재생기 ①). 성숙기(약 22:40)는 MMP로 콜라겐을 분해·합성하며 흉터를 「다듬는」 시기. 학습지(옛 강의록)는 「성숙기 – 반흔」으로 ④. 문제의 「반흔이 일어나는」을 형성으로 읽으면 ①, 반흔 성숙으로 읽으면 ④ – 갈려 채점 제외.'),
 'y-wound-pcell-2019':('c','올해 STT 11/26 창상치유 약 15:25 「프롤리퍼레이티브 페이스에서 가장 중요한 셀은 메크로파지이고, Maturation 페이스에서 중요한 셀은 파이브로블라스트」 → 올해 교수님 기준 증식기 세포는 대식세포(①), fibroblast는 성숙기 세포. 학습지는 「증식기에 가장 많은 세포 = 섬유아세포」(③). 질문 「가장 많이 나타나는」(수)과 교수님 말씀 「가장 중요한」이 달라 갈림 → 채점 제외. 올해 시험에서 「증식기 + 가장 중요한 세포」로 나오면 macrophage.'),
 'y-wound-tgf-2019':('d',_D),
 'y-wound-nsaid-2019':('d','STT 11/26 창상치유 약 29:38이 꼽은 인자는 DM·흡연·스테로이드·항암(+아스피린 16:24) – NSAID는 학습지. → ⑤ 유지.'),
 'y-wound-keloid-2019':('d','STT 11/26 창상치유 약 27:33은 켈로이드가 범위를 넘음(③ 틀림)까지만 – 정답 ⑤ 검은 피부 호발·유전 양상·발생 시기는 학습지. → ⑤ 유지.'),
 'y-wound-submuc-2019':('d',_D),
 'y-wound-gascls-2019':('d','STT 11/26 창상치유 약 07:31은 clean-contaminated 이름만 – 위절제 = 청결-오염은 학습지. → ② 유지.'),
 'y-wound-dirtysut-2019':('e','학습지 정답 상자 ①(chromic)이 같은 학습지 해설(「쓸 수 있는 것은 Ethilon과 Prolene뿐 – 정답은 Prolene」)·2020 객57 같은 문제 정답과 모순 → ③ Prolene. 🔎 STT 7교시 약 39:13 「모노필라멘트는 … 이물질이 끼지를 않아요 … 세균감염에 굉장히 유리」.'),
 'y-wound-irrig-2019':('d',_D),
 'y-wound-forcep-2019':('d','STT 7교시엔 DeBakey만 – Adson은 학습지. → ① 유지.'),
 'y-wound-abxtime-2019':('d',_D+' (절개 직전)'),
 'y-wound-stitch-2019':('d','STT 7교시 약 41:33–43:25는 eyelid가 가장 빠르고 blood supply 좋은 조직이 빠름까지 – 관절이 가장 늦다(14일 이후)는 학습지 표. → ③ 유지.'),
 # 2018
 'y-wound-phinfl-2018':('d','STT 11/26 창상치유 약 14:37–17:18은 염증기 = 지혈(platelet)·neutrophil까지 – 「화학주성」은 STT에 없음(학습지). 반흔(20:47)·증식(19:57)은 STT상 증식기라 오답 확인. → ⑤ 유지.'),
 'y-wound-macro-2018':('a',None),
 'y-wound-primary-2018':('d','STT엔 「암 의심 생검 즉시 봉합」 없음(학습지). → ① 유지.'),
 # 2017
 'y-wound-3wk-2017':('c','올해 STT 11/26 창상치유 약 21:41–22:40 「6주 정도는 안정하라고 합니다 … 6주가 지나야지 80% 장력」 → 올해 기준 6주(선지에 없음). 학습지 3주(옛 정성후 강의록, 30% 장력)와 갈려 채점 제외.'),
 'y-wound-htn-2017':('d','STT 11/26 창상치유 약 29:38은 DM·흡연(+스테로이드·항암)만 – 방사선·빈혈도 인자라는 것과 「고혈압은 아님」은 학습지. → ① 유지.'),
 'y-wound-gascls-2017':('d','STT엔 위절제 분류 없음(학습지: 청결-오염). → ② 유지.'),
 'y-wound-perfclose-2017':('d',_D+' (불결창상은 근막만 닫고 4–6일 뒤 지연일차봉합)'),
 # 2016
 'y-wound-phmat-2016':('d',_D+' 선지에 재생기·증식기(같은 단계)가 함께 있어 출제 의도는 성숙기.'+_CONTR),
 'y-wound-pcell-2016':('c','주관식(학습지 답 섬유아세포). 올해 STT 11/26 창상치유 약 15:25 「프롤리퍼레이티브 페이스에서 가장 중요한 셀은 메크로파지 … Maturation 페이스에서 중요한 셀은 파이브로블라스트」 – 「가장 많이」면 학습지대로 섬유아세포, 올해 교수님 표현(「가장 중요한」)이면 대식세포.'),
 'y-wound-hts-2016':('d','STT는 「범위를 넘지 않음」(② 틀림)까지만 – 정답 ③ 퇴행은 학습지. → ③ 유지.'),
 'y-wound-perfcls-2016':('a',None),
 'y-wound-irrig-2016':('d',_D),
 # 2015
 'y-wound-phinfl-2015':('d','STT는 염증기 = 지혈·neutrophil까지 – 「상피세포 이동」이 염증기라는 건 학습지. → ④ 유지.'),
 'y-wound-macro-2015':('a',None),
 'y-wound-primary-2015':('d','STT엔 「암 의심 생검 즉시 봉합」 없음(학습지). → ① 유지.'),
 'y-wound-nsaid-2015':('d','STT가 꼽은 인자는 DM·흡연·스테로이드·항암 – NSAID는 학습지. → ⑤ 유지.'),
 'y-wound-keloid-2015':('d','STT는 켈로이드가 범위를 넘음(④ 틀림)까지만 – 호발 부위·성별·유전은 학습지. → ⑤ 유지.'),
 'y-wound-divcls-2015':('a',None),
 # 2014
 'y-wound-phmat-2014':('a','🔎 STT 11/26 창상치유 약 22:40 「Maturation 리모델링 … 아주 긴 시간 … MMP에 의해서 콜라겐이 Breakdown과 Synthesis가 동시에 … 쭉 다듬는」 – 선지 중 성숙기 일은 반흔(흉터 다듬기)뿐, 지혈(14:37)·화학주성·상피세포 이동은 염증기, 증식은 증식기(19:57). → ①.'),
 'y-wound-primary-2014':('d','STT엔 「암 의심 생검 즉시 봉합」 없음(학습지). → ④ 유지.'),
 'y-wound-htn-2014':('d','STT는 DM·흡연만 – 방사선·빈혈·「고혈압 아님」은 학습지. → ② 유지.'),
 'y-wound-hts-2014':('d','STT는 「범위를 넘지 않음」(③ 틀림)까지만 – 정답 ① 퇴행은 학습지(정답 칸 비어 있어 해설로 ①). → ① 유지.'),
 'y-wound-irrig-2014':('d',_D),
 'y-wound-debr-2014':('d',_D),
 # 2013–2011
 'y-wound-contract-2013':('d',_D+_CONTR),
 'y-wound-htsen-2013':('a',None), 'y-wound-htsen-2012':('a',None), 'y-wound-htsen-2011':('a',None),
 'y-wound-rate-2012':('d',_D),
 'y-wound-intent-2012':('d',_D),
 'y-wound-contract-2012':('d',_D+_CONTR),
 'y-wound-principle-2012':('d','STT 11/26 창상치유 약 07:31–09:16은 항생제를 오염도에 따라 필요할 때만(① 맞음)까지 – 정답 ② 세척액(식염수, 포비돈·과산화수소 금지)·변연절제·드레싱은 학습지. → ② 유지.'),
 'y-wound-tgf-2012':('d',_D),
 'y-wound-cbd-2012':('d','STT엔 담도 수술 분류 없음(학습지: 감염 없는 담도 = 청결-오염). → ② 유지.'),
 'y-wound-principle-2012-객33':('d','STT엔 소독액 금지·괴사조직 제거·혈종·파상풍 없음 – 학습지. → ② 유지.'),
 'y-wound-chronic-2012':('e','학습지 정답 상자 ③(혈류 부족 연부조직 피부궤양 – 강의록 문장 그대로 맞는 설명)이 같은 학습지 해설(「3개월이 지난 경우 만성창상」 → ②의 6개월이 틀림)과 모순 → ②. 🔎 STT 11/26 창상치유 약 02:03 「통상 3개월을 기준으로 해서 3개월이 넘어서도 운드가 힐링이 되지 않는다. 그런 것들은 크로닉 운드」.'),
 'y-wound-pcell-2011':('c','올해 STT 11/26 창상치유 약 15:25 「프롤리퍼레이티브 페이스에서 가장 중요한 셀은 메크로파지 … Maturation 페이스에서 중요한 셀은 파이브로블라스트」 → 올해 교수님 기준이면 macrophage(②). 학습지(정답 상자 없음, 다른 해 기준)는 「증식기에 많이 나타나는 세포 = fibroblast」(③). 갈려 채점 제외.'),
 'y-wound-contract-2011':('d',_D+_CONTR),
 'y-wound-tgf-2011':('d',_D),
 'y-wound-perfclose-2011':('d',_D),
 'y-wound-saureus-2011':('d',_DS),
}
# 외과 감염(ssi) – 기본 d, STT로 확인되는 것만 따로
for _k in ['y-wound-ssi-prev-2020','y-wound-ssi-prev-2019','y-wound-ssi-prev-2018','y-wound-ssi-prev-2017','y-wound-ssi-prev-2013','y-wound-ssi-prev-2012','y-wound-ssi-prev-2010',
           'y-wound-ssi-surg-2020','y-wound-ssi-surg-2018','y-wound-ssi-surg-2015','y-wound-ssi-surg2-2012','y-wound-ssi-surg2-2011',
           'y-wound-ssi-fever-2020','y-wound-ssi-fever-2019','y-wound-ssi-fever-2017','y-wound-ssi-fever-2013','y-wound-ssi-fever-2011','y-wound-ssi-fever-2010',
           'y-wound-ssi-def-2019','y-wound-ssi-def-2018','y-wound-ssi-def-2017','y-wound-ssi-def-2015','y-wound-ssi-prep-2018','y-wound-ssi-abxtime-2018',
           'y-wound-ssi-risk-2018','y-wound-ssi-sa-2018','y-wound-ssi-abxno-2017','y-wound-ssi-abxno2-2009','y-wound-ssi-risk2-2014','y-wound-ssi-seroma-2014',
           'y-wound-ssi-abscess-2012','y-wound-ssi-abscess-2011','y-wound-ssi-abscess-2010','y-wound-ssi-strep-2011','y-wound-ssi-endo-2009','y-wound-ssi-turn-2009',
           'y-wound-ssi-preop-2009','y-wound-ssi-dpc-2008']:
  V[_k]=('d',_DS)
for _k in ['y-wound-ssi-prev-2020','y-wound-ssi-prev-2019','y-wound-ssi-prev-2018','y-wound-ssi-prev-2017','y-wound-ssi-prev-2013','y-wound-ssi-prev-2012','y-wound-ssi-prev-2010']:
  V[_k]=('d',_DS+' 제모: 수술 「하루 전」 면도가 틀림 – 학습지 기준 수술 당일 수술 직전 수술실에서 clipper(면도 X).')
V['y-wound-ssi-prev-2008']=('a','🔎 STT 7교시 약 06:48 「수술실을 positive pressure … 밖에 있는 균이 수술실 안으로 (못 들어오게) … 양압으로 항상 하고 있고 헤파」 → ② 「음압 유지」가 틀림. ④ 「수술 직전 수술실에서 체모 제거」는 맞는 설명(학습지: 제모는 수술 당일, 직전에 수술실에서 clipper – 「수술날 아침 제모」와 같은 뜻, 「하루 전 면도」가 틀린 것).')
V['y-wound-ssi-local-2012']=V['y-wound-ssi-local-2011']=('a','🔎 STT 7교시 약 39:13 「모노필라멘트는 … 틈새가 없기 때문에 이물질이 끼지를 않아요 … 미세한 세균감염에 … 굉장히 유리 … 복막염 수술엔 거의 모노필라멘트」 → ② 「단사보다 복사」가 틀림. ④는 배액관 종류 이야기: 개방성 drain(Penrose)은 바깥 세균이 들어오는 통로라 폐쇄성(closed suction)이 감염이 적음. 「오염·염증 상처는 열어 둔다」는 피부를 바로 닫지 않는 ③ 지연일차봉합 쪽 이야기(둘 다 맞는 예방법).')
V['y-wound-ssi-clean-2011']=('a','🔎 STT 11/26 창상치유 약 07:31 「브레스트, 사이로이드, 헐니아 이런 것들이 클린 운드」 → ⑤ 갑상선 절제술.')
for _k in ['y-wound-ssi-surg-2019','y-wound-ssi-surg2-2008','y-wound-ssi-ok-2012','y-wound-ssi-risk-2011','y-wound-ssi-abxno-2013']:
  V[_k]=('c',_DS.replace(' – 학습지 해설(옛 김종훈·정연준·윤현조 강의록) 기준 정답 유지.','')+' 학습지 정답이 같은 학습지 해설과 어긋나거나 정답 상자가 없어 채점 제외(기존 판정 유지).')
V['y-wound-ssi-abxno2-2014']=('c','학습지 정답 ④(이미 감염된 상처 → 예방이 아닌 치료적 항생제)와 ②(유방절제술 = clean) 해석이 갈림. 🔎 올해 STT 11/26 창상치유 약 07:31–09:16 ⭐ 「브레스트, 사이로이드, 헐니아 … 클린 운드에는 수술 전 항생제 필요 없습니다」「시험에 가장 많이 내는 거는 클린운드 … 항생제를 쓴다고 하면 오답」 → 올해 수업대로면 ②도 정답 – 채점 제외 유지.')

# ── 12/9 강의록 PDF 대조(쪽 번호 = PDF 실제 쪽). 묶음별 범위 판정은 audit/mv/rv_wound.json(카드 노트 ✅/📖/🚫 줄).
_P['a']='✅ 판정 a(올해 강의록·STT로 정답 확인) · '; _P['b']='✏️ 판정 b(올해 강의록 기준 정답 바뀜) · '
_P['d']='📚 판정 d · 정답 근거가 올해 강의록·STT에 없음(학습지 기준) – '
_KIN={'nonabs','keloid','submuc','hts','ssiprev','forcep','primary','abxtime','babcock','stitch','tgf','nsaid','gascls','irrig','phinfl','htn','perfclose','phmat','contract','rate','principle','cbd'}
_KOK='🔎 이 내용은 올해 강의록에 있음(쪽 근거: ✅ 범위 판정 줄) → 학습지 정답 그대로.'
for _k,(_v,_t) in list(V.items()):
  _f=_k[len('y-wound-'):].split('-20')[0]
  if _v=='d' and _f in _KIN and _f not in ('abxtime',): V[_k]=('a',_KOK)
_WH='강의록 「Wound Healing-1」'; _PO='강의록 「Principle of Operative Surgery」'
V['y-wound-abxtime-2020']=V['y-wound-abxtime-2019']=('d',_WH+' p.19 ★ 「수술 전, 예방적(single dose of cefazolin)」·주1 「마취 유도 시」, 12/9 정연준 강의록 p.47 「피부 절개 전 60분 이내」 → 절개 후·하루 전은 틀림. 1시간 전·30분 전·「직전」 중 하나만 고를 근거는 학습지뿐 → 학습지 정답 유지.')
V['y-wound-ssi-abxtime-2018']=('a',_WH+' p.19 ★ 「수술 전, 예방적」·주1 「마취 유도 시」, 12/9 정연준 강의록 p.47 「피부 절개 전 60분 이내」 → ③ 절개 직전 그대로.')
_P3='p.42(빨간 글씨) 「일상 생활에서 창상 장력은 정상 조직의 30%정도가 필요하므로 수술한 환자에게 3주 동안은 … 주의(과격한 운동·흡연·음주 금지)」'
V['y-wound-3wk-2020']=V['y-wound-3wk-2017']=('b',_WH+' '+_P3+' → ③ 3주(STT 21:41–22:40의 「6주·80%」는 p.38 「6주 후 80%」 – 안정 권고 기간 3주와 다른 이야기).')
V['y-wound-tensile-2021']=('b',_WH+' '+_P3+' → ③. ① 「완벽히 회복」은 p.38 「절대 100%에 이르지 않음」으로 틀림.')
_PC=_WH+' p.28 ★★★ 세포 그래프(교수님 STT 15:25 「이 그래프가 가장 중요」): Proliferation(4–15일) 동안 Fibroblasts 곡선이 가장 높음, p.36(빨강) 「collagen by fibroblasts」. STT의 「증식기에서 가장 중요한 셀은 매크로파지」는 「중요」이지 「많이」가 아님.'
V['y-wound-pcell-2019']=('b',_PC+' → ③ 섬유아세포.'); V['y-wound-pcell-2011']=('b',_PC+' → ③ fibroblast.')
V['y-wound-pcell-2016']=('a',_PC+' → 주관식 답 섬유아세포(fibroblast).')
V['y-wound-phmat-2019']=('c',_WH+' p.27 ★★★ Healing Responses 그림은 Scarring·Contraction·Remodeling of scar를 Maturational(remodeling)에 둠(→ ④ 성숙기), 그러나 p.34(빨강) 「Proliferative phase … Organization (scar tissue formation)」은 흉터 형성을 증식기(→ ① 재생기)에 둠 + STT 20:47 「증식기에서 스카가 생긴다」. 두 쪽이 갈려 채점 제외 유지.')
V['y-wound-ssi-abxno-2013']=('b',_WH+' p.19 ★ 표(빨간 상자 항생제 칸): Dirty – 「복강내농양 배액」 = 수술 후 치료적(예방 대상 아님), 위·담낭·폐·자궁절제 = 수술 전 예방적, 주1 인공물 → ① 피하농양 배액술.')
V['y-wound-ssi-abxno-2017']=('a',V['y-wound-ssi-abxno-2013'][1])
V['y-wound-ssi-abxno2-2009']=('a',_WH+' p.19 ★ 표: 화농충수염 충수절제 = Contaminated → 「수술 후, 치료적」(예방적 이점 없음), 장절제·자궁절제 = 수술 전 예방적, 주1 인공물(대동맥판) → ③ 그대로.')
V['y-wound-ssi-abxno2-2014']=('c',_WH+' p.19 ★ 표: ② 유방절제술 = Clean → 「사용하지 않음」, ④ 이미 감염된 상처 → 「수술 후, 치료적」 – 둘 다 「예방적 항생제가 필요 없는」 경우라 갈림 → 채점 제외 유지.')
V['y-wound-ssi-clean-2011']=('a',_WH+' p.19 ★ 표: 갑상샘절제술 = Clean, 폐·자궁절제 = Clean-contaminated, 화농충수염 충수절제 = Contaminated + STT 창상치유 07:31 → ⑤ 그대로.')
V['y-wound-ssi-risk-2018']=('a',_WH+' p.50 고연령, p.51 스테로이드, p.57 표(전신 요인: 연령·영양·대사성질환·면역억제·흡연·약제)에 고혈압 없음 → ④ 고혈압 그대로.')
V['y-wound-ssi-risk-2011']=('c',_WH+' p.50·57: 65세(고연령)·흡연·면역억제는 저해 요인. 위암·음주는 강의록에 없어 「거리 먼 것」 하나를 못 고름, 학습지 정답 상자도 없음 → 채점 제외 유지.')
V['y-wound-ssi-risk2-2014']=('a',_WH+' p.51 「스테로이드: 장기간에 걸친 고용량 사용은 교원질 생성을 감소」 → ③ 그대로. '+_PO+' p.25 제모 당일 아침, p.26–27 포비돈 → CHG.')
V['y-wound-ssi-local-2012']=V['y-wound-ssi-local-2011']=('a',_PO+' p.82 「Multifilament … foreign body reaction이 심하고 감염빈도가 높음 / Monofilament … stitch abscess의 빈도가 낮음」 + STT 7교시 39:13 → ② 「단사보다 복사」가 틀림.')
for _k in ['y-wound-ssi-prev-2020','y-wound-ssi-prev-2019','y-wound-ssi-prev-2018','y-wound-ssi-prev-2017','y-wound-ssi-prev-2013','y-wound-ssi-prev-2012','y-wound-ssi-prev-2010']:
  V[_k]=('a',_PO+' p.25(빨강) 「수술 부위 제모 – 수술 당일 아침에 시행」 → 「하루 전 면도·포타딘」이 틀림. p.15 양압·HEPA·문닫기 + STT 7교시 06:48.')
V['y-wound-ssi-prep-2018']=('d',_PO+' p.25 제모 당일 아침(① 틀림), p.108 「청결한 환자에게는 반드시 폐쇄성 배액관」(④ 틀림)까지 – 정답 ⑤ 빠른 경구식·손세척 시간·가운은 강의록·STT에 없음(학습지).')
V['y-wound-prevent-2020']=('d',_PO+' p.25 제모 당일 아침(① 틀림), p.108 폐쇄성 배액(⑤ 틀림)까지 – 정답 ④ 빠른 경구식·손세척 시간·가운은 강의록·STT에 없음(윤현조 교수님 옛 문제, 학습지).')
V['y-wound-debr-2020']=V['y-wound-debr-2014']=('d',_WH+' p.62 「괴사조직 모두 제거」, p.72·74 괴사·생존 불확실 조직 제거(① 틀림)까지 – 정답 「출혈하는 건강 조직이 나올 때까지」는 강의록·STT에 없음(학습지).')
V['y-wound-intent-2012']=('d',_PO+' p.75 「Permanent closure – primary / secondary(delayed)」, '+_WH+' p.44 재상피화까지 – 정답 「granulation(봉합 없이 이차 유합)」은 강의록·STT에 없음(학습지).')
V['y-wound-ssi-dpc-2008']=('a',_PO+' p.73 「세균수 10^9/g 이상: primary closure를 피하고 delayed primary closure」, p.75 「Permanent closure – primary / secondary(delayed)」.')
V['y-wound-perfclose-2017']=V['y-wound-perfclose-2011']=('a',_PO+' p.76 「Heavily contaminated abdominal wounds: fascial closure alone, open with soaking in skin」 → ⑤ 근막만 봉합 후 지연 봉합 그대로.')
for _k in ['y-wound-ssi-fever-2020','y-wound-ssi-fever-2019','y-wound-ssi-fever-2017','y-wound-ssi-fever-2013','y-wound-ssi-fever-2011','y-wound-ssi-fever-2010']:
  V[_k]=('a','강상율 수업엔 없고 12/9 양재도 「외과 수술후 관리」 강의록 p.9–10(빨강·TY): 48시간 이내 – 무기폐(가장 많음)·수혈 후·이미 존재한 감염 / 3–7일 – 요로·상처감염·폐렴·문합부 누출 → 창상감염은 3일 이내 원인 아님(② 그대로).')
V['y-wound-ssi-preop-2009']=('a','강상율 수업엔 없고 12/9 정연준 「수술 전 환자 관리」 강의록 p.16(TY) 「금연: 수술 2개월 전부터」 → ② 「1주일 전」이 틀림. p.13 울혈성 심부전 후 12개월(① 맞음).')
V['y-wound-ssi-endo-2009']=('d','12/9 양재도 「외과 수술후 관리」 강의록 p.8 「Endocrine – catecholamine·cortisol·glucagon 분비↑」까지 – 정답 ④ insulin(증가 안 함)·GH·aldosterone·renin은 올해 강의록·STT에 없음(학습지).')
V['y-wound-ssi-seroma-2014']=('d',_PO+' p.73·108엔 seroma·hematoma 단어만 – 장액종·혈종·감염 감별(열감·출렁임)은 올해 강의록·STT에 없음(학습지).')
V['y-wound-ssi-turn-2009']=('d','수술 후 회복 「turning point」·이뇨기는 올해 강의록(강상율 2개·12/9 양재도·정연준)·STT 어디에도 없음 – 학습지 기준 정답 유지.')
_OUTF={'saureus','ssi-surg','ssi-surg2','ssi-def','ssi-ok','ssi-sa','ssi-seroma','ssi-abscess','ssi-strep','ssi-turn'}
_SUF=' (12/9 강의록 PDF 대조: 위에서 「학습지」라고 한 부분도 강의록에 있음 – 쪽은 ✅ 범위 판정 줄)'
for _f in list(CLS):
  _b=_f[len('wound-'):]
  if _b in _OUTF: continue
  if _b.startswith('ssi-'): CLS[_f]='🔎 강상율 STT엔 없음 – 강의록(강상율 PDF 2개 또는 12/9 다른 수업) 쪽 근거는 ✅/📖 범위 판정 줄.'
  elif '학습지' in CLS[_f] and 'STT엔 없지만 강의록' not in CLS[_f] and _b not in ('debr','intent','abxtime','prevent'): CLS[_f]+=_SUF
for _k,(_v,_t) in list(V.items()):
  if _v=='a' and _t and _t!=_KOK and '학습지' in _t and _k in ('y-wound-skinprep-2025','y-wound-hts-2025','y-wound-keloid-2025','y-wound-lactx-2023','y-wound-ssi-prev-2008','y-wound-prolif-2025'): V[_k]=(_v,_t+_SUF)
CLS['wound-debr']=CLS['wound-intent']=CLS['wound-abxtime']='🔎 정답 근거는 올해 강의록·STT에 없음(선지 일부만 있음 – 📖 범위 판정 줄) – 학습지 기준 정답 유지.'
CLS['wound-3wk']=V['y-wound-3wk-2020'][1]; CLS['wound-tensile']=V['y-wound-tensile-2021'][1]; CLS['wound-pcell']=V['y-wound-pcell-2019'][1]
EXP = {k:{'cls':_P[v]+(t if t else CLS.get(k[2:].rsplit('-',1)[0] if not k.endswith('-객53') and not k.endswith('-객54') and not k.endswith('-객33') else k[2:].rsplit('-',2)[0],''))} for k,(v,t) in V.items()}
# face-chronic(정성후 2013, 11/26 창상 구역으로 옮김) – yexp_face의 「자료 없음·채점 제외」 대신 강의록 근거(ansfix_face가 ②로 고침)
EXP['y-face-chronic-2013']={'cls':_P['b']+'강의록 「Wound Healing-1」 p.7 「3개월 이내 치유되지 않은」·p.58 「3개월 이상이 지나도 치유되지 못한 창상으로 연부조직에 피부 궤양을 동반 … 원인: 반복되는 외상이나 빈약한 혈류공급」 + STT 창상치유 02:03 「통상 3개월을 기준」 → ② 「6개월」이 틀린 설명(학습지 정답 칸 ③은 p.58 문장 그대로라 맞는 설명).'}
