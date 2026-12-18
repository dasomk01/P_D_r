# 야마(기출) – 학습지 「2026 내분비대사학 학습지_최종」 단원 「부갑상선 기능 항진증」 217–230쪽(박지현). 원문·정답 그대로(글 끝까지 + 쪽 이미지 217–230 전부 확인).
# 217쪽 = 단원 표지(문제 없음). 문제 25개. + 「칼슘 결핍 및 기타」 198–216쪽 중 부갑상선기능항진증 문제 1개(210쪽 2014 객37, 단일 선종 수술 뒤 저칼슘혈증).
#   198–216쪽의 나머지(저칼슘혈증·비타민 D·PHP·CKD 등)는 칼슘 수업 담당 에이전트 몫 – 여기 넣지 않음.
# 모두 올해 12/16 5교시(박지현, 19번 강의록·18번 p.9–20) 내용 → 구역 hpth(q18_hpth). 단원 → 교시 표는 audit/hpth_map.md.
# 묶음은 주제 단위 – 같은 문제끼리는 yrep_hpth.py RG. 정답 다툼은 ansfix_hpth.py.
S = 'hpth'
P = '박지현'
_LAB51 = 'Sodium 140 mEq/dL (참고치, 135-150), Potassium 4.5 mEq/dL (참고치, 3.5-5.5), Albumin 4.0 g/dL (참고치, 3.5-5.3), Calcium 10.7 mg/dL (참고치, 8.7-10.2), Phosphorus 2.1 mg/dL (참고치, 2.5-4.3), Creatinine 0.9 mg/dL (참고치, 0.5-1.4), PTH 108 pg/mL (참고치 8-51)'
Y = [
# ── 증상·징후(hpth-sx) ──
(S, 'hpth-sx', 2025, '객51', '['+_LAB51+'] 62세 여성이 건강검진상 위의 상기 소견으로 내원하였다. 가장 먼저 의심되는 질환과 관련된 사항 중 거리가 먼 것은?',
 ['Osteitis fibrosa cystica', 'Subperiosteal bone resorption', 'Nephrolithiasis', '양성종양이 주된 원인', "Trousseau's sign"], [5],
 '정답 ⑤ – Ca↑·P↓·PTH↑ → 일차성 부갑상선기능항진증. Trousseau 징후는 저칼슘혈증(latent tetany) 소견. ①②③은 HPT의 뼈·신장 소견(kidney: nephrolithiasis / bone: osteitis fibrosa cystica, phalangeal tuft의 subperiosteal resorption, cortical bone density 감소), ④ 원인은 single abnormal gland 80%, 일반적으로 benign adenoma. (객51·52 이어지는 문제)', [], P),  # 학습지 218쪽
(S, 'hpth-sx', 2017, '추가복원1', '부갑상선 기능항진증 환자에서 보일 수 있는 증상과 징후에 대한 내용들 중 가장 거리가 먼 것은?',
 ['반복적 신결석', 'Osteitis fibrosa cystica', 'Phalangeal tufts의 resorption', 'Cortical bone density 감소', "Chvostek's sign"], [5],
 "정답 ⑤ – Chvostek 징후는 저칼슘혈증의 latent tetany 소견. ①–④는 HPT의 신장·뼈 소견(재발성 신결석, osteitis fibrosa cystica, phalangeal tuft resorption, cortical bone density 감소 – 척추는 비교적 보존).", [], P),  # 학습지 224쪽
(S, 'hpth-sx', 2015, '객30', '부갑상선 기능항진증의 관련증상들이다. 가장 관련성이 적은 것은?',
 ['무증상', '신결석', 'Corticalbone density 감소', 'Subperiosteal resorption', 'Vertebral fracture'], [5],
 '정답 ⑤ – 학습지: spinal bone density는 비교적 보존되므로 vertebral fracture가 가장 관련 적음. ① 절반 이상 무증상, ② 신결석, ③ cortical bone density 감소, ④ subperiosteal resorption은 모두 관련.', ['올해 강의록 p.12 수술 기준표에 「Vertebral fracture by x-ray or VFA」가 들어 있어 정답 다툼 – ansfix_hpth.py'], P),  # 학습지 226쪽
# ── 비수술 추적(hpth-monitor) ──
(S, 'hpth-monitor', 2025, '객52', '['+_LAB51+'] (객51과 같은 환자) 가장 의심되는 질환에 대하여 비수술적 관리를 하게 된 경우 정기적 추적을 권고하는 검사가 아닌 것은?',
 ['Serum calcium', 'Serum 25OHD', 'PTHrP', 'eGFR', 'Bone mineral density'], [3],
 '정답 ③ – PTHrP는 악성종양 고칼슘혈증(PTH 억제) 감별용이고, PTH가 높아 일차성 HPT로 진단된 환자의 추적 항목이 아님. 비수술 추적: serum calcium·25OHD 매년, eGFR 매년, BMD 1–2년마다(원위 요골 포함).', [], P),  # 학습지 219쪽
(S, 'hpth-monitor', 2016, '객39', '경한 무증상 부갑상선 기능항진증의 관리를 위해 정기적으로 권고되는 검사가 아닌 것은?',
 ['Serum calcium', 'Serum creatinine', 'Bone density', '24-h urinary calcium', 'Renal sonogram'], [5],
 '정답 ⑤ – 학습지(옛 통합강의록 p.359) 추적 지침: serum calcium(annually), 24-h urinary calcium(recommended), creatinine clearance(recommended), serum creatinine(annually), bone density(annually) → renal sonogram이 목록에 없음.', ['올해 강의록 p.14 TABLE 422-3에선 24-h urine calcium과 복부 영상이 둘 다 「indicated일 때」라 정답 다툼 – ansfix_hpth.py'], P),  # 학습지 225쪽
(S, 'hpth-monitor', 2014, '객48', '무증상의 부갑상샘기능항진증에서 follow up에 사용되지 않는 것은?',
 ['Serum Ca2+', 'Serum Creatine', 'Spine bone density', 'Femur bone density', '24hr Urine Ca2+'], [5],
 '정답 ⑤ – 추적 항목은 serum Ca·serum creatinine·bone density. 학습지: 소변(24시간 소변 칼슘)은 이전 기준에는 포함되었으나 이제는 포함되지 않는다고 교수님이 강조(Harrison 표에도 없음).', ['올해 강의록 p.14 TABLE 422-3: 24-h urine calcium은 「if indicated」(정기 추적 아님) – 학습지 정답과 같은 방향'], P),  # 학습지 227–228쪽
# ── 위치 확인(hpth-loc) ──
(S, 'hpth-loc', 2023, '객11', '[혈액: Sodium 140meq/dL (참고치 135-150), Potassium 4.5 meq/dL (참고치 3.5-5.5), Albumin 4.0g/dL (참고치 3.5-5.3), Calcium 11.5mg/dL (참고치 8.7-10.2), Phosphorus 2.1mg/dL (참고치 2.5-4.3), Creatinine 0.9mg/dL (참고치 0.5-1.4), PTH 180pg/mL (참고치 8-51)] 45세 여성이 건강검진상 발견된 고칼슘혈증으로 내원하였다. 과거력 및 가족력상 특이소견은 없었다. 혈액검사 소견은 위와 같았다. Neck ultrasonography에서 우측 갑상선 후하방에 1.4cm의 덩이소견을 보였다. 덩이에 대해 추가로 고려되는 영상검사는?',
 ['99mTc-MIBI scan with single-photon emission CT', '123I-MIBG scan', 'FDG-PET scan', 'NP59 scan', '99mTc-DMSA(dimercaptosuccinic acid) scan'], [1],
 '정답 ① – 교수님이 문제와 답을 제공. Ca↑(알부민 정상, true hypercalcemia)·PTH↑ → 일차성 HPT, 가장 흔한 원인은 solitary adenoma(80%). 갑상선 후하방 병변이 부갑상선인지 확인·localization → 99mTc sestamibi SPECT. 123I-MIBG = 부신수질, NP59 = 부신피질 영상(임석태 교수님 핵의학 강의).', ['출제: 박지현·임석태 교수님'], P),  # 학습지 220쪽
(S, 'hpth-loc', 2021, '객20', '[calcium 11.5 mg/dL (참고치, 8.7-10.2), 알부민 4.0 g/dL, phosphorus 1.8 mg/dL (참고치, 2.5-4.3), Bun 16 mg/dL, Cr 0.7 mg/dL, PTH 300 pg/ml (참고치, 8-51), 25(OH)VitD 30 ng/ml, 골밀도 (DXA) T-score: spine (L1~4) -2.5, Femur -3.1] 40세 여자가 만성적인 back pain으로 실시한 plain X-ray상 요추 1번의 압박골절이 보였다. 혈액 검사 결과는 위와 같고 neck ultrasonography에서 특이소견이 없었다. 원인병변의 localization을 위한 다음 조치는?',
 ['99mTc sestamibi scan with single-photon emission CT(SPECT)', 'Parathyroid gland surgery', 'I-123 MIBG scan', 'Abdomen CT', 'Neck MRI'], [1],
 '정답 ① – 요추 압박골절 + Ca↑·P↓·PTH↑ → 일차성 HPT. 수술 시 minimally invasive approach를 위해 localization 필요: preop Tc-99m sestamibi SPECT & intraoperative PTH sampling(+ CT·ultrasound).', [], P),  # 학습지 221쪽
# ── 수술 적응증(hpth-surg) ──
(S, 'hpth-surg', 2022, '객19', '[혈액: 부갑상선 호르몬(PTH) 120pg/ml (참고치: 8-51), Albumin 4.5g/dL, Creatinine 0.8 mg/dL, Phosphate 2.1mg/dL (참고치: 2.5-4.3) / 골밀도 (DXA) T 점수: Lumbar spine(L1-4) -0.9, Total hip –2.2, radius –2.1] 56세 여성이 건강 검진 시 고칼슘혈증으로 (calcium 12.8mg/dl, 참고치: 8.7-10.2) 의뢰되었다. 검사결과가 위와 같고, 99m sestamibi SPECT 결과가 다음과 같을 때, 향후 필요한 처치로써 가장 적절한 것은?',
 ['calcium channel blocker', 'PTH', '수술', 'Cinacalcet', 'Bisphosphonate'], [3],
 '정답 ③ – 50세 이상이지만 칼슘이 정상 상한보다 1 mg/dL 넘게 높아 수술 적응증. 학습지: 고칼슘혈증 수술 적응증은 거의 매년 킹야.', ['그림 문항 – 99mTc sestamibi SPECT 영상(학습지 220쪽)'], P),  # 학습지 220–221쪽
(S, 'hpth-surg', 2019, '객23', '[Na+ 140meq/dL (참고치, 135-150), K+ 4.5meq/dL (참고치 3.5-5.5), Albumin 4.0(참고치 3.5-5.3), Calcium 11.0mg/dL (참고치 8.7-10.2), phosphorus 2.0mg/dL (참고치 2.5-4.3), Creatine 1.2 mg/dL, PTH 125pg/ml (참고 8-51), 25(OH)Vit D 30ng/ml] 64세 여성이 건강 검진 시 혈중칼슘치가 11.0mg/dL (참고치: 8.7-10.2)로 상승된 소견을 보여 왔다. 내원 시 혈압은 130/80mmHg, 맥박은 분당 75회로 규칙적이었고 호소하는 증상은 없었다. 위와 같은 혈액검사 결과를 보이는 가장 흔한 원인질환의 일차적 치료방법을 결정하기 위해 필요한 추가검사들이다. 가장 거리가 먼 것은?',
 ['Dual-energy X-ray absorptiometry at lumbar spine', 'Dual-energy X-ray absorptiometry at distal radius', 'Spine X-ray', 'Hip-X-ray', 'Glomerular filtration rate'], [4],
 '정답 ④ – 50세 이상은 칼슘 >1 mg/dL·creatinine clearance <60·T-score <−2.5(spine·hip·distal radius 중 하나)로 수술 결정. 해설강의(이경애 교수님): 나이는 주어졌고, 신기능은 GFR, 골밀도는 DXA, 진단 안 된 압박골절은 spine X-ray로 확인. Hip X-ray는 결정에 쓰지 않음.', [], P),  # 학습지 221–222쪽
(S, 'hpth-surg', 2018, '객19', '[혈액검사: total calcium 12.0mg/dL (참고치, 8.7-10.2), 알부민 4.0g/dL, phosphorus 1.8mg/dL (참고치 2.5-4.3), BUN 16mg/dL, Cr 0.7mg/dL, PTH 290pg/mL (참고치 8-51), 25(OH)VitD 30ng/mL / 골밀도(DXA) T-score Spine(L1~L4) -2.6 Femur -2.7] 45세 여성이 수주 전 가볍게 넘어진 후 발생한 대퇴골 골절로 입원하였다. 검사결과는 위와 같다. 칼슘농도와 관련하여 가장 적절한 치료는',
 ['매년 신기능을 평가하며 경과관찰', 'Bisphosphonate 복용', 'Cinacalcet 복용', 'Potassium phosphate 복용', 'Parathyroid gland surgery'], [5],
 '정답 ⑤ – Ca↑·P↓·PTH↑ → 일차성 HPT. 50세 미만이라 수술 적응증 → 부갑상선 수술.', [], P),  # 학습지 222쪽
(S, 'hpth-surg', 2017, '객36', '[혈액: 부갑상선 호르몬 (PTH) 120 pg/ml (참고치: 8-51), Albumin 4.5 g/dL (참고치: 8.7-10.2), Phosphate 1.9 mg/dL (참고치: 2.5-4.3) / 골밀도(DXA) T 점수: Lumbar spine (L1-4) - 1.9, Total hip – 2.2, distal Radius - 2.1] 42세의 특별한 증상이 없는 여자가 건강 검진 혈액검사에서 칼슘이 상승하여 왔다. 내원 시 검사결과가 위와 같을 때 치료는?',
 ['Parathyroidectomy', '1,25 (OH) vitamin D', 'Calcium channel blocker', 'Cinacalcet', 'Bisphosphate'], [1],
 '정답 ① – 50세 미만은 수술 적응증. 답은 교수님이 준 답.', [], P),  # 학습지 223쪽
(S, 'hpth-surg', 2016, '객38', '[혈액: 부갑상선호르몬(PTH): 120 pg/ml (참고치: 8-51), Albumin 4.5 g/dL, Creatine 0.8 mg/dL, Calcium 12.6 mg/dL (참고치: 8.7-10.2), Phosphate 2.1 mg/dL (참고치: 2.5-4.3) / 골밀도(DXA) T점수: Lumbar spine (L1-4) - 0.9, Total hip –2.2, Distal radius -2.1] 55세 남자가 건강 검진 시 고칼슘혈증으로 (calcium 12.8 mg/dl, 참고치: 8.7-10.2) 의뢰되었다. 검사결과가 위와 같을때 향후 필요한 처치로써 가장 적절한 것은?',
 ['1년 후 혈액 칼슘 추적검사', '1년 후 골밀도 추적검사', 'Parathyroidectomy', 'Calcitriol', 'Cinacalcet'], [3],
 '정답 ③ – Ca↑·P↓·PTH↑ → 일차성 HPT. 50세 이상이지만 칼슘이 정상 상한보다 1 mg/dL 넘게 높아 수술 적응증 → parathyroidectomy. Primary HPT의 TOC는 수술.', [], P),  # 학습지 224–225쪽
(S, 'hpth-surg', 2015, '객29', '[혈액: Albumin 4.5 g/dL, Creatinine 0.8 mg/dL, Phosphate 2.3 mg/dL (참고치: 2.5-4.3), 부갑상선 호르몬 162 pg/ml (참고치: 8-51) / 골밀도(DXA)검사 T점수: Lumbar spine (L1~4) - 0.9, Total hip – 2.2, Distal Radius –2.8] 60세 여자가 건강 검진 시 혈청 칼슘 농도가 12.5 mg/dL (참고치: 8.7~10.2) 이다. 혈압 140/80 mmHg, 맥박 75회/분이다. 검사 결과가 위와 같을 때 필요한 것은?',
 ['부갑상선절제술', 'Bisphosphate', 'Cinacalcet', '1년 후 혈액 칼슘 및 소변 칼슘의 추적검사', 'Calcitriol'], [1],
 '정답 ① – 60세지만 칼슘 >1 mg/dL 상승, distal radius T-score −2.8(< −2.5)로 수술 적응증 → 부갑상선절제술.', [], P),  # 학습지 225–226쪽
(S, 'hpth-surg', 2014, '객46', '57세 남자, 칼슘 수치는 11(정상치: 8.5~10.5mg/dL), iPTH 98 (정상치 제시되었는데 98은 정상치 이상이었습니다). 다음 중 옳은 것을 고르시오.',
 ['2차성 부갑상선 기능 항진증일 것이다.', '간기능평가는 수술여부를 결정하는데 중요하다.', '신기능 검사상 GFR=50 이면 수술 가능하다.', '혈중 phosphate 수치는 상승되어 있을 것이다.', 'Osteitis fibrosa cystica는 70-80%에게서 나타난다.'], [3],
 '정답 ③ – Ca↑·PTH↑ → 일차성(① 틀림), 인은 보통 낮음(④ 틀림), osteitis fibrosa cystica는 과거 10–25%·최근 드묾(⑤ 틀림), 간기능은 수술 기준이 아님(② 틀림). creatinine clearance <60이면 수술 적응증 – GFR 50이면 해당한다고 보아 ③.', ['학습지 해설자: 「답은 ③번이 되지 않을까 싶습니다」(나머지가 확실히 틀려 ③)'], P),  # 학습지 227쪽
(S, 'hpth-surg', 2012, '객46', '58세 남성의 혈청 Ca가 10.9mg/dl (참고치: 8.7~10.2), PTH 90pg (참고치: 8~51), 골밀도 검사상 Femur와 spine의 T점수가 -1.5일 때, 다음 중 틀린 것 두 개를 고르시오.',
 ['수술을 해야 한다.', '일차성 부갑상선 기능 항진증이다.', '칼륨, 크레아틴, 뼈 수치를 매년 측정/관찬해야 한다.', 'Proximal bone weakness가 있다.', 'MEN2B에서 잘 발생한다.', 'MEN1N, RB와 연관될 수 있다.'], [1, 5],
 '정답 ①·⑤ – ① 58세, 칼슘 상승 1 mg/dL 미만, T-score −1.5 → 수술 적응증 아님(틀림). ⑤ MEN2B는 부갑상선기능항진증이 대부분 동반되지 않음(틀림). ② PTH·칼슘 상승 → 일차성(맞음). ③ 매년 칼슘·크레아티닌·뼈 측정(맞음). ⑥ MENIN·Rb 유전자와 연관(맞음).', ['학습지 해설 칸 끝에 「정답 : ①, ⑤」와 「정답 : ⑤」가 함께 적혀 있음 – 문제가 「두 개」라 ①·⑤로 둠', '③은 문제지에 「칼륨」으로 적혀 있음(해설은 칼슘으로 풀이) · ④는 해설자도 「proximal muscle weakness」와 다르다고 메모(수업 후 수정 예정이라 적고 수정 없음)'], P),  # 학습지 228–229쪽
# ── 약물(hpth-med) ──
(S, 'hpth-med', 2019, '객24', '부갑상선기능항진증의 내과적 관리와 약물치료에 대한 설명으로 가장 옳지 않은 것은?',
 ['수술적 치료를 하지 않는 경우 3개월마다 serum calcium치를 측정한다.', 'serum calcium치를 호전시키기 위해 bisphosphonate를 투여해볼 수 있다.', 'serum calcium치를 호전시키기 위해 cinacalcet을 투여해 볼 수 있다.', 'calcimimetics는 PTH 분비는 증가시키나 작용기관에 PTH 저항성을 유발한다,', 'estrogen 요법은 혈중 calcium 조절에 도움을 준다.'], [3],
 '학습지 정답 ③ – 그러나 학습지 해설 자체가 ① 매년 측정(X), ② bisphosphonate는 칼슘 변화 없이 골밀도만 증가(X), ③·④ cinacalcet은 PTH 분비를 줄이고 칼슘을 낮춤, ⑤ estrogen은 내과적 치료에 없음(X)으로 풀이 – ③만 옳은 설명.', ['「가장 옳지 않은 것」인데 학습지 정답 ③은 옳은 설명 – 정답 다툼(ansfix_hpth.py)'], P),  # 학습지 222쪽
(S, 'hpth-med', 2016, '주49', '부갑상선 기능항진증의 내과적 약물 치료 중 혈액 내 칼슘치를 낮추고 PTH 분비를 감소시키는 약제의 이름을 하나 쓰시오.', [], [],
 '주관식 – 학습지 정답 Cinacalcet. Medical management: bisphosphonate는 칼슘 변화 없이 골밀도 증가, calcimimetics(cinacalcet)는 PTH 분비↓·칼슘↓.', ['주관식 정답: Cinacalcet(calcimimetics)'], P),  # 학습지 225쪽
(S, 'hpth-med', 2015, '객31', '일차성 부갑상선 기능 항진증 환자의 치료약물 중 혈중 칼슘과 PTH을 감소시키는 것은?',
 ['Bisphosphonate', 'Glucocorticoid', 'Calcemimetics', 'Estrogen', 'Denosumab'], [3],
 '정답 ③ – calcimimetics(cinacalcet)는 PTH 분비↓·칼슘↓. bisphosphonate는 칼슘 변화 없이 골밀도↑, estrogen·denosumab은 골다공증 치료, 당질코르티코이드는 소변 칼슘 배출↑·장 흡수↓(고칼슘혈증 치료). 학습지: 치료 약을 섞어 보기로 출제.', [], P),  # 학습지 226–227쪽
# ── 원인·진단(hpth-cause / hpth-dx / hpth-men) ──
(S, 'hpth-men', 2017, '객37', '고칼슘혈증 및 혈액 calcitonin 치가 상승된 환자에서 가장 먼저 검사해야 할 유전자는?',
 ['MENIN', 'RET', 'PRAD-1', 'HRPT-2', 'Rb gene'], [2],
 '정답 ② – 시험 후 교수님 해설강의: 고칼슘혈증 = HPT, calcitonin = MTC 표지 → MTC와 HPT가 함께 있으면 MEN 2 → RET proto-oncogene. MENIN은 MEN 1(MTC 없음). PRAD-1 = 11q13 부갑상선 종양 유전자, HRPT-2 = parafibromin(HPT-jaw tumor), Rb = 종양억제유전자.', [], P),  # 학습지 223–224쪽
(S, 'hpth-cause', 2013, '객37', '37세 여자 환자의 실험실 소견에서 혈청 Ca 11.0 mg/dl, PTH 110 pg/ml로 나타났다. albumin은 정상이었으며 T-score는 -3.0이었다. 환자의 질환에 대한 설명으로 틀린 것을 하나만 고르시오.',
 ['Single thyroid adenoma가 주된 원인이다.', 'Multiple endocrine neoplasia에 동반될 수 있다.', '근골격이상이나 위장관 장애가 나타날 수 있다.', '혈청의 인 수치는 증가하거나 정상으로 나타난다.', '수술의 적응증이 된다.'], [4],
 '학습지 정답 ④ – 인은 보통 낮거나 정상(증가 아님). 원인은 isolated adenoma(m/c), MEN 2A 동반, 근육·위장관 증상, 50세 미만·T-score <−2.5로 수술 적응증.', ['① 「Single thyroid adenoma」는 글자 그대로면 틀림(부갑상선 선종의 오기로 보임) – 정답 다툼(ansfix_hpth.py)'], P),  # 학습지 228쪽
(S, 'hpth-cause', 2011, '주54', '일차성 부갑상선 기능 항진증의 가장 흔한 원인은?', [], [],
 '주관식 – 학습지 정답 isolated adenomas(m/c). 그 밖에 MEN 같은 hereditary syndrome, 만성 신부전·리튬 등에 의한 이차적 발생.', ['주관식 정답: (단일) 부갑상선 선종 – isolated(solitary) adenoma'], P),  # 학습지 229–230쪽
(S, 'hpth-dx', 2011, '객50', '부갑상선 선종(parathyroid adenoma)에 의한 일차성 부갑상선 기능 항진증에 대한 설명이다. 맞는 것을 모두 고르시오.',
 ['Chovostek sign, Trousseau sign이 질환의 초기에 나타날 수 있다.', '진단시 혈액 내 phoshate 치는 일반적으로 낮거나 정상이다.', '38세 남자 환자에서 진단된 경우 medical therapy가 원칙이다.', 'PTHrP의 상승과 함께 혈중 calcium치가 상승한다.', 'Proximal muscle weakness와 같은 신경근육증상(neuromuscular symptom)은 수술 후 회복된다.', '하루 소변 calcium 분비량이 100mg인 환자는 수술의 적응증이 된다.', '무증상인 환자는 드물다.'], [2, 5],
 '정답 ②·⑤ – ② serum phosphate is usually low, but may be normal. ⑤ neuromuscular manifestation은 수술 후 호전(옛 강의록). ① Chvostek·Trousseau는 저칼슘혈증, ③ 50세 미만은 수술, ④ PTHrP는 악성종양, ⑥ 24시간 소변 칼슘은 (당시) 수술 기준 아님, ⑦ 절반 이상 무증상.', [], P),  # 학습지 229쪽
# ── 뼈 영상(hpth-bone) ──
(S, 'hpth-bone', 2012, '객35', '다음 영상 소견을 보고, 검사해야하는 장기는?', [], [],
 '주관식 – 학습지 정답 부갑상선. 영상은 부갑상선기능항진증의 뼈 소견(osteitis fibrosa cystica, phalangeal tuft의 subperiosteal resorption, cortical bone density 감소). 2011 주59와 흡사.', ['주관식 정답: 부갑상선', '그림 문항 – 학습지 228쪽 X선 4장'], P),  # 학습지 228쪽
(S, 'hpth-bone', 2011, '주59', '부갑상선 기능항진증 환자의 bone 소견들 중 hand X-ray를 촬영하였을 때 phalangeal bone에 보여질 수 있는 소견의 명칭을 쓰시오.', [], [],
 '주관식 – 학습지 정답 ① subperiosteal bone resorption(검지·중지 중간마디 요측) ② phalangeal tuft resorption / acroosteolysis(손끝이 뾰족해짐). 그 밖에 salt and pepper skull, brown tumor(bone cyst) – 정경호 교수님 프린트물 slide 82–83.', ['주관식 정답: subperiosteal bone resorption(또는 phalangeal tuft resorption)'], P),  # 학습지 230쪽
# ── 수술 뒤 저칼슘혈증(hpth-postop) – 「칼슘 결핍 및 기타」 단원 ──
(S, 'hpth-postop', 2014, '객37', 'Single parathyroidadenoma에 의한 부갑상선 기능 항진증에서 수술 후 hypocalcemia의 발생, 치료에 관한 내용 중 틀린 것은?',
 ['수술 후 24시간 이내에 나타난다.', '심전도에 QT interval이 단축된다.', 'Vit. D, Ca의 공급이 필요하다.', '수술 전 심한 골밀도 감소가 있을 경우 hypocalcemia가 더 흔하다.', 'Mg 결핍을 교정해 준다.'], [2],
 '정답 ② – 저칼슘혈증에선 QT가 연장(고칼슘혈증에서 단축). ① 성공적 수술 후 24시간 내 칼슘 감소, ③ 비타민 D·칼슘 공급, ④ hungry bone(수술 전 골병변이 심하면 더 흔함), ⑤ Mg 결핍 교정 – 모두 맞음.', ['학습지 「칼슘 결핍 및 기타」 210쪽 문제(담당 박지현, 작년 김지혜) – 내용이 올해 19번 강의록 p.13(수술 후 처치)이라 이 구역에 둠', '학습지 해설 문장은 「저칼슘혈증시 QT 단축, 고칼슘혈증시 연장」으로 거꾸로 적혀 있음(정답 ② 자체는 맞음) – 올해 18번 강의록 p.12: 고칼슘혈증 = short QT'], P),  # 학습지 210쪽
# ── 부갑상선 스캔(sestamibi) 그림 문항 – 학습지 「내분비계 질환에서의 핵의학」 단원(임석태) 726–735쪽. 올해 19번 p.13 localization 범위 ──
(S, 'hpth-mibi', 2025, '객15', '43세 여자가 우연히 발견된 고칼슘혈증으로 내원하였다. 2년 전에 신장 결석으로 치료받은 병력이 있다. 병소의 진단과 위치 확인을 위하여 방사성의약품을 정맥주사 후 10분과 3시간에 얻은 영상이다(그림). 사용된 방사성의약품은?',
 ['F-18 FDG', 'I-123', 'I-131', 'Tc-99m sestamibi', 'Tc-99m pertechnetate'], [4], '정답 ④ – 10분 영상에 이어 3시간 지연 영상에서도 남는 섭취(retention) = 부갑상선 선종, 사용 약품은 Tc-99m sestamibi(MIBI)(학습지).', [], '임석태'),  # 학습지 726쪽
(S, 'hpth-mibi', 2018, '객39', '43세 여자가 우연히 발견된 고칼슘혈증으로 내원하였다. 2년 전에 신장 결석으로 치료받은 병력이 있다. 병소의 진단과 위치 확인을 위하여 핵의학과에서 방사성의약품을 정맥주사 후 10분과 3시간에 얻은 영상이다(그림). 사용된 방사성의약품은?',
 ['F-18 FDG', 'I-123', 'I-131', 'Tc-99m sestamibi', 'Tc-99m pertechnetate'], [4], '정답 ④ Tc-99m sestamibi – 강의 슬라이드 끝 퀴즈, 3시간 영상에서 retention → 부갑상선종(학습지).', [], '임석태'),  # 학습지 732쪽
(S, 'hpth-mibi', 2019, '객41', '47세 여자가 개인의원에서 우연히 발견된 고칼슘혈증과 부갑상선호르몬 증가로 왔다. 2년 전에 신장 결석으로 치료받은 병력이 있다. 병소의 진단을 위하여 방사성의약품을 정맥주사 후 20분과 1시간, 2시간에 얻은 영상이다(그림). 사용된 방사성 의약품은?',
 ['I-123','I-131','F-18 FDG','Tc-99m sestamibi','Tc-99m pertechnetate'], [4], '정답 ④ – 부갑상선종, 부갑상선 스캔, Tc-99m sestamibi(학습지: 「퀴즈에서 출제, 세 가지를 알아두라」).', [], '임석태'),  # 학습지 730쪽
(S, 'hpth-mibi', 2020, '객49', '43세 여자가 우연히 발견된 고칼슘혈증으로 내원하여 방사성의약품을 정맥주사 후 10분과 3시간에 얻은 영상이다(그림). 검사명과 사용된 방사성의약품으로 옳은 것은?',
 ['thyroid scan / Tc-99m pertechnetate','thyroid scan / Tc-99m sestamibi','salivary scan / I-123 citrate','parathyroid scan / Tc-99m sestamibi','parathyroid scan / Tc-99m pertechnetate'], [4], '정답 ④ – 진단 parathyroid adenoma, 검사 parathyroid scan, 약품 Tc-99m sestamibi(학습지).', [], '임석태'),  # 학습지 729쪽
(S, 'hpth-mibi', 2017, '객14', '43세 여자가 우연히 발견된 고칼슘혈증으로 내원하였다. 2년 전에 신장 결석으로 치료받은 병력이 있다. 이 환자에서 병소의 진단을 위하여 Tc-99m sestamibi 정맥주사 후 10분과 3시간에 얻은 영상이다(그림). 진단은?',
 ['Toxic nodular goiter','Papillary thyroid cancer','Follicular thyroid cancer','Medullary thyroid cancer','Parathyroid adenoma'], [5], '정답 ⑤ – 3시간 지연 영상의 retention = 일차성 부갑상선기능항진증의 원인인 부갑상선종(학습지).', [], '임석태'),  # 학습지 734쪽
(S, 'hpth-mibi', 2016, '객16', '43세 여자가 우연히 발견된 고칼슘혈증으로 내원하였다. 2년 전에 신장 결석으로 치료받은 병력이 있다. 이 환자에서 병소의 진단을 위하여 아래와 같은 검사를 시행하였다(그림). 이 검사에 사용된 방사선의약품은?',
 ['Tc-99m pertechnetate','I-131 Octreotide','F-18 FDG','I-123 MIBG','Tc-99m sestamibi'], [5], '정답 ⑤ – MIBI는 미토콘드리아에 sequestration, 정상 부위는 3시간에 wash-out되고 선종은 남음(학습지).', ['학습지 그림에 복원자 손글씨(「정상 wash out」)가 남아 있음'], '임석태'),  # 학습지 735쪽
# ── 부갑상선 선종 영상(초음파·CT·MIBI) – 학습지 「내분비 영상의학」 단원(황승배·정경호) 654–689쪽. 올해 19번 p.13 localization(neck US·4D CT·sestamibi) 범위 ──
(S, 'hpth-img', 2025, '객20', '76세 여자 환자가 평소에 피로감이 있다고 하였으며 다른 병원에서 골다공증이 심하다는 얘기를 들었다고 한다. 시행한 혈액 검사상 total calcium=13.1 mg/dL, phosphorus=2.1 mg/dL 이었고 parathyroid hormone level이 170.6 pg/mL로 증가되어 있었다. 다음은 경부 초음파 사진과 99mTc MIBI scan과 SPECT/CT 사진이다(그림). 가장 가능성이 높은 진단명은?',
 ['갑상선 선종 (Thyroid adenoma)', '갑상선 유두세포암 (Papillary thyroid carcinoma)', '갑상선 낭종 (Thyroid cyst)', '부갑상선 선종 (Parathyroid adenoma)', '부갑상선 낭종 (Parathyroid cyst)'], [4],
 '정답 ④ – 칼슘↑·인↓·PTH↑ = 일차성 HPT, MIBI 지연 섭취 + 갑상선 뒤 결절 = 부갑상선 선종(강의록 증례와 같음, 학습지).', [], '황승배'),  # 학습지 656쪽
(S, 'hpth-img', 2022, '객38', '76세 여자가 평소에 피로가 심하며 다른병원에서 골다공증이 심하다고 이야기를 들었다. 혈액검사와 경부초음파 및 TC99m MIBI사진은 아래와 같다(그림). 진단은? [혈액검사] Total calcium : 13.1 mg/dl, Phosphorous : 2.1 mg/dl, Parathyroid hormone : 170.6 pg/ml',
 ['갑상샘 선종', '갑상샘 유두암', '갑상샘 낭종', '부갑상샘 낭종', '부갑상샘 선종'], [5],
 '정답 ⑤ – MIBI는 부갑상선 스캔, PTH↑·칼슘↑·인↓ → 부갑상샘 선종. 부갑상샘 낭종은 대개 비기능성(칼슘·PTH 정상)(학습지).', [], '황승배'),  # 학습지 661–662쪽
(S, 'hpth-img', 2021, '객52', '다음 영상을 보고 검사해야 할 장기는? (경부 초음파·CT)(그림)',
 ['kidney', 'parathyroid gland', 'pituitary gland', 'adrenal gland', 'thyroid gland'], [2],
 '정답 ② – 갑상선 뒤쪽에 보이는 parathyroid adenoma 영상(초음파·CT). 정상 부갑상선은 CT·초음파에서 안 보임(학습지).', [], '정경호'),  # 학습지 663쪽
(S, 'hpth-img', 2016, '객11', None, None, None, '', [], '정경호'),  # 학습지 675–676쪽 – 2021 객52와 같은 문제(같은 사진·같은 선지)
(S, 'hpth-img', 2017, '객17', '아래 영상에 있는 병변의 진단명은? (경부 초음파·CT)(그림)',
 ['Thyroid papillary carcinoma', 'Malignant lymph node', 'Thyroid goiter', 'Parathyroid adenoma', 'Carotid artery aneurysm'], [4],
 '정답 ④ – 강의록 같은 그림: 갑상선 뒤 타원형 저에코 결절 = parathyroid adenoma(학습지).', [], '정경호'),  # 학습지 674쪽
(S, 'hpth-img', 2011, '객27', 'CT와 초음파 소견이다(그림). 가장 가능성이 있는 진단명은?',
 ['Malignant thyroid nodule', 'Benign thyroid nodule', 'Benign lymph node', 'Malignant lymph node', 'Parathyroid nodule'], [5],
 '정답 ⑤ – 갑상선 뒤쪽의 결절 = parathyroid adenoma(「CT와 sono에서 정상일 경우는 안 보인다」)(학습지).', ['학습지 문제 칸엔 사진이 없어 같은 사진(2021 객52·2017 객17)을 실음'], '정경호'),  # 학습지 686쪽
(S, 'hpth-bone', 2014, '객28', '다음 영상 소견을 보고, 검사해야하는 장기는? (두개골·손 X선)(그림)',
 ['Adrenal gland', 'Pineal gland', 'Thyroid gland', 'Parathyroid gland', 'Pituitary gland'], [4],
 '정답 ④ – salt and pepper skull과 phalangeal tuft resorption = 부갑상선기능항진증의 뼈 소견(학습지).', [], '정경호'),  # 학습지 678–679쪽
(S, 'hpth-bone', 2013, '객16', '다음 사진과 같은 소견이 보일 때 검사해야 할 장기는? (두개골·손 X선)(그림)',
 ['Pituitary gland', 'Thyroid gland', 'Parathyroid gland', 'Adrenal gland', 'Pineal gland'], [3],
 '정답 ③ – subperiosteal bone resorption·phalangeal tuft resorption·salt and pepper skull = 부갑상선기능항진증(학습지).', [], '정경호'),  # 학습지 681쪽
(S, 'hpth-men', 2023, '객20', '50세 여자 환자가 외부병원에서 유방암 진단을 받고 수술하기 위해 병원에 내원하여 시행한 혈액 검사상 total calcium=11.5 mg/dl, phosphorus=2.6 mg/dl이었고 parathyroid hormone level은 71.88 pg/ml이었다. 복부 CT 사진에서는 이상이 발견되지 않았다. 다음은 경부 초음파 사진, Tc-99m MIBI SPECT CT, 뇌자기공명영상 사진이다(그림). 가장 가능성이 높은 진단은?',
 ['유두모양갑상선암종', '부갑상선낭종', '유방암 전이', '다발성내분비종양증 1형', '다발성내분비종양증 2형'], [4],
 '정답 ④ – 부갑상선 선종(PTH↑·Ca↑·P↓, MIBI 섭취) + 뇌하수체 선종 = MEN 1(부갑상선 선종 90%, 19번 p.5)(학습지).', [], '황승배'),  # 학습지 658쪽
]
