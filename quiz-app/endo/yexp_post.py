# 🔎 올해 수업 기준 점검(뇌하수체 후엽질환 야마) – 12/14 5교시 진흥용 강의록 「09. 뇌하수체 후엽 질환_진흥용」(32쪽, 쪽 이미지 확인)·STT(00:00–45:26, nextStart 없음까지) 끝까지 읽고 점검.
CLS = {
 'post-copeptin': '🔎 강의록 p.12(별 3개 알고리즘, 쪽 이미지 확인: Na <135 → 원발성 다음증, >147 → central or nephrogenic DI; baseline copeptin >21.4 pmol/L → nephrogenic, <21.4 → 고장성 식염수 후 stimulated copeptin <4.9 central / >4.9 primary polydipsia)·p.14(copeptin <2.6 → CDI)·STT 12/14 5교시 약 20:20–21:15. → 학습지 정답 ① 그대로.',
 'post-siadh-dx': '🔎 강의록 p.24 학습목표·p.25 임상증상·p.27 원인 표(Carcinoma – Lung, small cell)·p.28 진단(저삼투압, 소변 삼투압 > 혈장, UNa 높음, euvolemia)·p.29 알고리즘·STT 약 36:53 「롱캔서 환자들이 갑자기 소듐이 떨어지는」. → ① 그대로.',
 'post-excl': '🔎 강의록 p.9 4) 빨간 글씨(혈장 AVP >1 pg/mL = nephrogenic, <1 = central 또는 원발성, Harrison 21판)·p.15(DDAVP 후 >50% 증가 = 중추성, <50% = 신성)·p.16 표·STT 약 23:04–28:40. → 2023·2019 ③, 2015(2014) ⑤ 모두 그대로.',
 'post-siadtx': '🔎 강의록 p.31(별: mild·asymptomatic → 수분제한 30 mL/kg/day 이하 / severe·symptomatic → 3% 0.05 mL/kg/min, Na 시간당 1–2 meq/L, 1–2시간마다 모니터, 삼투압 270·Na 130에서 중단, CPM 주의)·STT 약 41:18 「심할 때는 3%를 줘야」·43:12. 학습지 해설(2021 객6) 「의식 명료·Na 125–126 = 수분제한, 의식저하·Na 116 = 3%」와 같은 기준 → 모두 학습지 정답 그대로. STT는 교정 속도를 약 34:07 「하루에 수준도 8에서 시상 교정하면 안 되잖아요」·42:15 「시간당 0.5 … 하루에 10을 넘기면 안 되기 때문에」로 말함(강의록 숫자와 함께 둠).',
 'post-ditest': '🔎 강의록 p.9 「4. 감별진단」(별: 당뇨 없으면서 → DI 검사, 24h 소변 50 mL/kg 이상·<300 확진, >300 solute diuresis – uncontrolled DM)·p.12·p.15(수분제한 검사)·STT 약 11:46 「이 감별 진단이 굉장히 중요」. → 2022 ②·2021 ①·2017 ① 그대로. 다만 올해 p.12 알고리즘은 Na 136–146이면 수분제한 또는 고장성 식염수 + copeptin도 제시(2021 객5 선지 ③ 「식염수부하검사」는 이름이 다른 검사라 정답 아님).',
 'post-mri': '🔎 강의록 p.9 5)(혈장 AVP <1 → 뇌 MRI T1 후엽 bright spot: 없으면 중추성, 있으면 원발성 다음증)·p.11(Harrison 21판 MRI 그림)·STT 약 13:41. → 2020 ②, 2018 ④, 2017 ③ 그대로.',
 'post-wdt': '🔎 강의록 p.16 표·p.17 같은 그래프(쪽 이미지 확인 – 빨간 필기 「전 시험, 어디 해당?」)·p.12(DDAVP 반응 <9% 원발성 / >9% 부분 중추성 / >50% 완전 중추성 / <50% 신성)·STT 약 28:40 「Normal·complete central·nephrogenic 3가지는 확실히」·29:37 「전에는 시험에 이렇게 나왔다 … 어디에 해당하냐고」. → 3 = 원발성 다음증, 학습지 정답 그대로.',
 'post-diuretic': '🔎 강의록 p.26 b(Type II 저혈량성 – 이뇨제 남용)·p.29(Hypovolemia + UNa >20 = renal losses: diuretic excess)·p.30 2)(저혈량성: 수분제한·AVP 길항제 금기, 등장성 또는 고장성 염분 투여)·p.31(severe symptomatic → 3%)·STT 약 41:18 「볼륨에 따라 sodium을 교정하는 게 다 타이머잖아요(받아쓰기 그대로 – 「다르잖아요」로 들림)」. 학습지 정답 ③(SIADH로 보고 수분제한)과 올해 기준(① 생리식염수)이 갈림 → 채점 제외(ansfix_post.py).',
 'post-avpstim': '🔎 강의록 p.6(Angiotensin II·교감신경·고삼투압·저혈량·저혈압 → AVP 분비)·p.27 표(SIAD 원인: nicotine 등 – 오심은 OCR상 확인 안 됨, 확인 필요)·p.26·29(glucocorticoid 결핍 → 저나트륨). 「급성 저혈당」은 올해 강의에 없음. 문제는 학습지에서 「아닌 것」으로 바뀜 → 정답 ⑤ 그대로.',
 'post-siadtype': '🔎 강의록 p.25 「AVP 분비가 삼투압 자극과 억제에 정상적으로 반응하나 역치나 설정점이 정상보다 낮은 것이 가장 흔함」 – 정답(c형 reset osmostat) 근거는 있음. 그러나 a–d 그래프 유형 자체는 올해 강의록·STT에 없음(학습지도 「강의시 언급이 없으셨고」) → 학습지 정답 ③ 그대로, 📖 읽기 카드.',
 'post-cditx': '🔎 강의록 p.18(중추성 요붕증 → desmopressin, 별·빨간 필기 용량)·p.18(신성: thiazide and/or amiloride, indomethacin)·p.19 약제 표·STT 약 31:23 「치료제/유발약 헷갈리지 마」·32:19. → ② 그대로.',
 'post-siadtest': '🔎 강의록 p.28 진단(저삼투압 + 소변 삼투압 > 혈장 + UNa 높음 + euvolemia, 갑상선·부신 기능 정상)·STT 약 40:18 「ADH 측정 … 정확성이 떨어지기 때문에」. 문제 원문 「혈장 삼투압 정상」은 SIAD와 맞지 않음(원문 그대로) → 학습지 정답 ④ 그대로.',
}
EXP = {
 'y-post-diuretic-2014': {'cls': '🔎 학습지 정답 ③ 수분제한(「이뇨제 남용으로 인한 SIADH」 가정) vs 올해 강의록 p.26 b·p.29·p.30 2)(이뇨제 = 저혈량성, 수분제한 금기 → 염분 투여 = ①). 문제에 혈량 소견이 없어 두 해석 → 채점 제외.'},
 'y-post-ditest-2021': {'cls': '🔎 정답 ① 그대로. 올해 p.12 알고리즘(별 3개)은 Na 136–146에서 수분제한 검사와 함께 고장성 식염수 + stimulated copeptin도 제시 – 선지 ③ 「식염수부하검사」는 알도스테론증 확진 검사 이름이라 같은 검사로 보지 않음.'},
 'y-post-siadtx-2022': {'cls': '🔎 정답 ③ 그대로(의식 혼미·Na 126 = severe symptomatic → 3%, 강의록 p.31). 문제 원문의 「의심은 없었다」는 학습지 오타로 보임 – 확인 필요(문맥상 의식 저하).'},
 'y-post-siadtx-2019': {'cls': '🔎 정답 ③(이의제기로 학습지에서 바뀐 답) – 강의록 p.31 severe symptomatic → 3%와 맞음.'},
}
