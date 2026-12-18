# 🤍 형성평가 – 12/16 5교시 박지현 「19. 부갑상선 기능항진증」 수업 중 증례
#   강의록 19번 p.6 증례(검사표·MRI·MIBG; 화면에 질문 문장 없음) – 쪽 이미지 p.6 확인. 교수님 풀이 STT 약 32:38–34:34.
#   그림 img/fh-hpth-q1.jpg(p.6, 사용자 필기 「MEN2A ?」는 잘라냄) – yimg_fq_hpth.py.
#   옛 티야 s18-07(같은 증례 진단) → fv-hpth-q1 로 옮기고 audit/trim/drop_fq_hpth.json 로 뺌.
L9 = '강의록 「19. 부갑상선 기능항진증_박지현」'
S = 'STT 12/16 5교시(박지현)'
FQ = {'q18_hpth': [
('형성평가','fh-hpth-q1','증례(수업 화면 – 강의록 19번 p.6): Calcitonin ▲266 pg/mL(0–10) · Total calcium ▲11.2/▲11.5 mg/dL(8.6–10.0), Phosphorus 3.3 · PTH ▲81.80/69.00/▲83.58 pg/mL(15–65) · VMA 27.4(≤8) · 혈장 epinephrine ▲969(1–20), norepinephrine ▲1807(15–80) · 24시간 소변 norepinephrine ▲255, epinephrine ▲189.7, metanephrine ▲14.7 mg/day · 혈장 metanephrine >20.21(≤0.50), normetanephrine >45.33(≤0.90) · MRI 양측 부신 종괴, MIBG 양측 섭취. 검사 소견과 그 해석을 바르게 연결한 것은?\n[그림: 강의록 19번 p.6 증례]',
 ['총칼슘·PTH 상승 – 이차성 부갑상선기능항진증','칼슘 상승 – PTHrP에 의한 악성종양 고칼슘혈증','칼시토닌 상승 – 갑상선 수질암(MTC) 시사','metanephrine 상승 – 부신피질 선종','MIBG 양측 섭취 – 갑상선기능항진증'],3,
 '정답 ③ 칼시토닌 상승은 갑상선 수질암(MTC)을 시사한다. 전체 진단은 MEN 2A(RET 돌연변이) – 갑상선 수질암(MTC) + 일차성 부갑상선기능항진증 + 양측 갈색세포종. ① 칼시토닌 266 상승 → MTC 시사 ② 총칼슘·PTH 상승 → 일차성 부갑상선기능항진증 ③ catecholamine·metanephrine 상승 + 양측 부신 종괴·MIBG 양측 섭취 → 양측 갈색세포종 → 세 가지가 함께 있으므로 MEN 2A. '
 '강의록 19번 p.5: MEN 2A – MTC, pheochromocytoma, parathyroid adenoma(RET); MEN 1 – MENIN, MEN 4 – CDKN1B. p.6 증례 표·MRI·MIBG. '
 '교수님(STT 약 32:38–34:34): 칼시토닌이 올라간 것은 MTC를 시사하고, 칼슘과 PTH가 올라가 primary hyperparathyroidism이며, 양쪽 부신에 갈색세포종 소견이 있다 – 전체적으로 RET 돌연변이에 의한 MEN 2A 환자다.',
 ['고칼슘혈증인데 PTH가 높음 → 일차성(이차성은 칼슘이 낮거나 정상) – STT 32:38.',
  'PTH가 억제되지 않고 올라 있음 → PTH 의존성, 일차성 HPT(18번 p.12).',
  '정답 – 칼시토닌은 MTC 종양표지자(18번 p.4, 19번 p.5–6).',
  'catecholamine·metanephrine 상승 + 양측 종괴·MIBG 섭취 → 갈색세포종(부신수질).',
  'MIBG는 갈색세포종 영상 – 양측 부신 섭취(p.6).'],
 L9+' p.6 수업 증례(객관식으로 바꿈 – 검사표·영상, 화면엔 질문 문장 없어 교수님 풀이에 맞춰 질문 붙임) · p.5 · '+S+' 약 32:38–34:34'),
('형성평가','fv-hpth-q1','환자: calcitonin 266 pg/mL(0–10), total calcium 11.5 mg/dL(8.6–10.0), phosphorus 3.3, PTH 83.58 pg/mL(15–65), 혈장·소변 metanephrine 상승, MRI에서 양측 부신 종괴. 가장 가능성 높은 진단과 원인 유전자는?',
 ['MEN 2A – RET','MEN 1 – MENIN','MEN 2B – CDKN1B','MEN 4 – RET','산발성 부갑상선 선종 – CCND1'],1,
 '칼시토닌 상승(MTC)·일차성 HPT(Ca↑·PTH↑)·양측 갈색세포종 → MEN 2A(RET). 강의록 19번 p.6 증례: calcitonin 266, total Ca 11.2·11.5, PTH 81.8·69·83.58, epinephrine·norepinephrine·metanephrine 상승, 양측 부신 종괴(bilateral)·MIBG 양측 섭취. p.5: MEN 2A – MTC·pheo·parathyroid adenoma, RET. 교수님(STT 약 32:38–34:34): 칼시토닌이 오른 것은 MTC를 시사하고, 칼슘·PTH가 올라 primary HPT, 양측 부신에 갈색세포종 소견 – 전체적으로 RET 돌연변이에 의한 MEN 2A다.',
 ['정답 – MTC + HPT + 양측 pheo = MEN 2A, RET(p.5–6, STT 34:34).','MEN 1은 MTC가 없음(p.5).','MEN 2B는 부갑상선 선종이 없고 RET(p.5).','MEN 4는 CDKN1B(p.5).','칼시토닌·갈색세포종 동반은 산발성으로 설명 안 됨.'],
 L9+' p.5–6 · '+S+' 약 32:38–34:34 (수업 증례 변형 – 옛 티야 s18-07)'),
]}
