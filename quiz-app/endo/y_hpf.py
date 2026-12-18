# 야마(기출) · 시상하부와 뇌하수체 기능 – 학습지 「2026 내분비대사학 학습지_최종」 92–106쪽 전부(원문·정답 그대로, 32문제).
# 92쪽 = 단원 표지(2020–2023·2025 박지현 교수님, 내분비대사학 1차) – 문제 없음. 2011–2016 문제는 답 상자 담당교수 박태선(옛 「뇌하수체」 강의).
# 올해(2026) 담당: 12/14 2교시 박지현 「06. 시상하부와 뇌하수체 기능」(21쪽). 수업은 p.3–8·p.18만 읽고, p.9–21(기능저하증 원인·졸중·empty sella·증상·검사·치료·GH 결핍)은
#   「다음 시간과 겹친다」며 넘어감(STT 00:20) → 그 쪽 문제는 메모에 「→ 3교시 내용(뇌하수체 기능저하증)」, 선종 관련은 「→ 4교시 내용(선종)」으로 표시(이동은 메인 판단).
# 묶음(fam)은 주제 단위 – 킹야는 yrep_hpf.py RG 로 같은 문제끼리만 셈. 그림 문항 2개(2025 객44, 2013 객27 MRI) – yimg_hpf.py.
# 선지가 일부만 복원된 문제(2014 객16, 2013 객25·객26)는 빈 선지를 '(복원 안 됨)'으로 둠.
S='hpf'
PJ='박지현'; PT='박태선'
M3='→ 3교시 내용(뇌하수체 기능저하증) – 올해 박지현 06 강의록 p.9–21에도 있으나 2교시 수업에선 안 읽음(STT 00:20)'
M4='→ 4교시 내용(뇌하수체 선종)과도 겹침 – 2교시엔 강의록 p.3–6으로 다룸'
MG='→ 12/11 총론 내용(호르몬 분비조절·되먹임) – 이 수업 강의록(06)·STT엔 없음'
_APO='Pituitary apoplexy(박지현 06 강의록 p.10): 뇌하수체 급성 출혈·경색 = endocrine emergency. 기존 adenoma에서 자발적, diabetes·hypertension·sickle cell disease·acute shock 관련(Sheehan – 임신 중 hyperplastic enlargement). 미치료 시 severe hypoglycemia·hypotension·shock·의식저하. 증상: 갑작스럽고 심한 두통, meningeal irritation, visual disturbance·ophthalmoplegia, CV collapse·LOC. MRI: sellar hemorrhage, stalk deviation. 치료: 즉각 호르몬·신경학적 평가 + glucocorticoid, 시력저하·의식장애 없으면 보존적, 진행하는 시력저하·심한 CN palsy·의식저하면 urgent surgical decompression.'
_DIU='수면-각성 주기(학습지 해설): 코르티솔 – 수면 시작 시 감소, 잠에서 깰 때 최고(이른 아침) / TSH – 수면 시작 시 감소 / 프로락틴 – 밤중, 수면 시작 직후 최고 / 성장호르몬 – 수면 첫 2시간 surge / 멜라토닌 – 밤 동안 생산, 햇빛에 중단.'
_ORD='뇌하수체 압박·파괴 시 결핍 순서: GH → FSH/LH → TSH → ACTH(06 강의록 p.9, 학습지 「장성갑부」). 소아는 성장장애, 성인은 hypogonadism이 초기 증상.'
_REP='보충 순서: ACTH와 TSH 결핍이 함께 있으면 부신기능 먼저 평가·glucocorticoid 먼저(06 강의록 p.19) – thyroxine을 먼저 주면 대사가 늘어 cortisol이 더 부족해져 adrenal crisis 위험. 학습지: 성인 cortisol → thyroid H → sex H, 소아 cortisol → thyroid H → GH → sex H.'
_SH='Sheehan 증후군: 분만 중·산후 심한 출혈·저혈압 → 뇌하수체 허혈성 괴사 → hypopituitarism(06 강의록 p.10). 산후 모유가 안 나오고(PRL 결핍) 월경 회복 안 됨(gonadotropin 결핍), 액모·음모 소실. 가장 먼저 glucocorticoid(생명 위협 호르몬부터).'
_CT='복합뇌하수체자극검사(combined anterior pituitary test: GHRH·CRH·GnRH·TRH IV, 06 강의록 p.17 표) – 뇌하수체 기능부전이 의심될 때. 출혈열콩팥증후군(신증후출혈열) 뒤 뇌하수체 전엽부전 가능.'
Y=[
# ── 93쪽 ──
(S,'hpf-cause',2025,'객43','다음 뇌하수체 기능저하증의 원인 중 혈관성 원인에 해당되는 것은?',
 ['Pituitary apoplexy','Pituitary adenoma',"Rathke's cyst",'Sarcoidosis','Tuberculosis'],
 [1],'정답 ① Pituitary apoplexy – 혈관과 관련된 내분비 응급. 원인 표(TABLE 391-1): Vascular = pituitary apoplexy, pregnancy-related(postpartum necrosis), subarachnoid hemorrhage, sickle cell disease, arteritis / Neoplastic = adenoma, Rathke’s cyst / Infiltrative = sarcoidosis / Infection = tuberculosis. (참고: 시상하부와 뇌하수체기능 강의록 p.9)',
 ['학습지 93쪽 · 단원 「시상하부와 뇌하수체 기능」',M3],PJ),
(S,'hpf-empty',2025,'객44','60세 여성이 정기 건강검진 시 실시한 brain MRI 상 발견된 아래의 사진과 같은 뇌하수체의 영상소견(saggital view)으로 내원하였다. 다음으로 가장 적절한 조치는?',
 ['Reassurance','응급 정맥 glucocorticoid 투여 요법','갑상선호르몬 공급 요법','여성호르몬 공급 요법','성장호르몬 공급 요법'],
 [1],'정답 ① Reassurance – empty sella는 clinical condition이 아니라 radiologic description(MRI의 5–10%, 고령에서 흔함). primary = diaphragma sellae 손상 → CSF herniation, secondary = 수술·방사선·약물·Sheehan 등. 대부분 무증상 → 원칙은 reassurance + 관찰(황승배 교수님: 무증상이면 호르몬 검사로 저하증 확인할 필요 없다고 함 – 2차 시험 범위). (참고: 강의록 p.11)',
 ['그림 문항','학습지 93쪽 · 단원 「시상하부와 뇌하수체 기능」','올해 06 강의록 p.14 「60/F」 MRI가 이 문제 사진과 같은 증례로 보임(쪽 이미지 비교 – 확인 필요)',M3],PJ),
# ── 94쪽 ──
(S,'hpf-cell',2023,'객1','다음은 뇌하수체 신경내분비종양(pituitary neuroendocrine tumor, PitNET)의 type에 대한 내용이다. 기원세포와 특성이 적절하게 묶인 것은?',
 ['Corticotrope : Pit-1','Somatotrope : Pit-1','Lactotrope : T-Pit','Tyrotrope : T-Pit','Gonadotrope : T-Pit'],
 [2],'정답 ② Somatotrope : Pit-1. 표: Corticotrope T-Pit / Somatotrope Prop-1, Pit-1 / Lactotrope Prop-1, Pit-1 / Thyrotrope Prop-1, Pit-1, TEF / Gonadotrope SF-1, DAX-1. (참고: 시상하부와 뇌하수체 기능 강의록 p.2)',
 ['학습지 94쪽',M4],PJ),
(S,'hpf-apo',2023,'객2','40세 남성 환자가 갑작스러운 두통과 경미한 시야변화를 호소하며 응급실에 내원하였다. 내원시 혈압은 80/60mmHg, 맥박은 120회/분 이었다. 과거력상 고혈압과 당뇨병이 있었으며, 내원시 혈당은 80mg/dL였다. Brain MRI에서 뇌하수체에 출혈소견과 뇌하수체 stalk deviation이 보였다. 가장 적절한 일차치료는?',
 ['고용량 글루코코르티코이드 투여','경구 항혈소판제 투여','갑상선 호르몬 투여','즉각적인 뇌하수체 수술','고용량 항응고제 투여'],
 [1],'정답 ① – 갑작스러운 두통·극심한 저혈압·MRI 뇌하수체 출혈 = pituitary apoplexy. 치료는 증상 심각도에 따라 1) 고용량 glucocorticoid 2) 뇌하수체 수술(progressive 시야 저하·LOC 등). 이 외에는 스테로이드 치료. (참고: 박지현 교수님 강의록) '+_APO,
 ['학습지 94쪽',M3],PJ),
(S,'hpf-reg',2022,'객15','hypothalamic hormone 중 anterior pituitary hormone인 (A)TSH, (B) prolactin에 inhibitory action을 하는 것으로 옳게 짝지어진 것은?',
 ['(A) SRIF (B) dopamine','(A) dopamine (B) SRIF','(A) GHRH (B) SRIF','(A) GnRH (B) dopamine','(A) SRIF (B) CRH'],
 [1],'정답 ① – thyrotrope inhibitor = T3, T4, dopamine, somatostatin, glucocorticoids / lactotrope inhibitor = dopamine. 그중 hypothalamic hormone은 dopamine, SRIF. (참고: 2022 통합강의록 39p, 박지현 교수님 시상하부와 뇌하수체 기능)',
 ['학습지 94–95쪽','학습지: 「3, 5번 보기 복원은 정확하지 않습니다.」','(A) TSH 억제에는 dopamine도 해당(올해 강의록 p.4 표) – 그러나 (B) prolactin 억제 인자는 dopamine뿐이라 ②는 틀림'],PJ),
# ── 95쪽 ──
(S,'hpf-cell',2022,'객16','Pituitary adenoma에 대한 새로운 명칭인 pituitary neuroendocrine tumor (PitNET)의 분류상 Pit-1에 대해 양성이고, 대표적인 target gland가 liver 및 bone인 호르몬을 분비하는 뇌하수체 전엽 세포는?',
 ['Corticotroph','Somatotroph','Lactotroph','Thyrotroph','Gonadotroph'],
 [2],'정답 ② Somatotroph – Pit-1 양성 세포는 somatotrope·lactotrope·thyrotrope, 그중 target gland가 liver·bone인 것은 GH 분비 somatotrope. (참고: 2022 통합강의록 39p. table 371-1)',
 ['학습지 95쪽',M4],PJ),
(S,'hpf-test',2021,'객12','뇌하수체-표적기관축의 기능검사 중 TRH를 이용하여 결핍의 평가가 가능한 호르몬은?',
 ['Prolactin','GH','FSH','LH','ACTH'],
 [1],'정답 ① Prolactin – lactotroph에 TRH receptor가 있어 TRH로 prolactin 분비 증가(hypothyroidism에서 TRH 상승이 hyperprolactinemia를 일으키기도). TRH로 prolactin 분비 평가. (참고: 박지현 교수님 시상하부와 뇌하수체 기능 ppt)',
 ['학습지 95쪽'],PJ),
(S,'hpf-apo',2020,'객11','45세 여성이 갑작스럽게 발생한 극심한 두통과 기운없음을 호소하며 응급실에 내원하였다. 과거력상 고혈압으로 3년전부터 약물을 복용하고 있었다. 내원시 혈압 80/60 mmHg, 혈당은 75mg/dL 소견을 보였고, 혈액검사상 CBC, 신기능, 간기능에 이상소견은 보이지 않았다. Brain MRI상 출혈을 동반한 뇌하수체의 enlargement가 보였다. 내원시 검사결과는 아래와 같다. 가장 먼저해야할 처치는?\nTSH 0.10(참고치:0.35-4.94)\nFT4 0.55 (참고치:0.70-1.48), ACTH 2.8 (참고치:7.2-63.3), cortisol 0.9, FSH 0.25 (참고치:1.4-18.1), LH 0.22(참고치: 1.5-9.3)',
 ['Thyroid hormone replacement','Glucocorticoid replacement','Growth hormone replacement','Gonadotropin replacement','Transaphenoid surgery'],
 [2],'정답 ② – 모든 호르몬이 전반적으로 낮고 저혈압·저혈당, MRI 출혈 동반 뇌하수체 비대 → pituitary apoplexy → high dose glucocorticoid를 가장 먼저. (참고: 시상하부와 뇌하수체 기능 강의록) '+_APO,
 ['학습지 95–96쪽',M3],PJ),
# ── 96쪽 ──
(S,'hpf-cause',2019,'객7','72세 여성이 심한 두통과 메스꺼움으로 응급실에 내원하였다. 환자는 stage3 흑색종으로 최근까지 면역항암치료(ipilimumab)를 세 차례 받은 기왕력이 있었다. 시야검사에서 bilateral hemianopia를 동반하고 있었고, Brain MRI상 뇌하수체가 매우 커져있고 pituitary stalk이 두꺼워져 있으며 postcontrast T1-weighted image에서 heterogenous enhancement를 보였다. 본 환자에서 가장 의심되는 진단명은?',
 ['hypophysitis','Empty sella syndrome','Sheehan syndrome',"Rathke’s cyst",'Hemochromatosis'],
 [1],'정답 ① hypophysitis – 해리슨: checkpoint inhibitor 면역항암치료와 관련된 autoimmune hypophysitis. bilateral hemianopia = optic chiasm 압박. ②③은 뇌하수체 위축 관련이라 제외, ④ cyst는 homogenous할 것. 복원자: 「수업을 열심히 들었지만 배운적이 없는 내용이 나왔습니다」. (참고: 박지현 교수님 뇌하수체, 해리슨 chapter312)',
 ['학습지 96쪽',M3],PJ),
(S,'hpf-apo',2019,'객8','48세 여성이 갑작스럽게 발생한 극심한 두통과 기운 없음을 호소하며 응급실에 내원하였다. 과거력 및 가족력상 특이소견은 없었다. 내원 시 혈압 80/60mmHg 였으며 신기능과 간기능은 정상이었다. Brain MRI 상 출혈을 동반한 뇌하수체의 enlargement 소견이 보였다. 내원 시 검사결과가 아래와 같은 때 환자의 상태와 관련될 수 있는 원인인자들과 가장 거리가 먼 것은?\nGlucose 65 mg/dL, TSH 0.10 μIU/mL (참고치: 0.35-4.94),\nfT4 0.55 ng/dL (참고치: 0.70-1.48),\nACTH 2.8 pg/mL (참고치: 7.2-63.3),\ncortisol 0.9 μg/dL,\nFSH 0.25 mIU/mL (참고치: 1.4-18.1),\nLH 0.22 IU/mL (참고치: 1.5-9.3)',
 ['Postpartum','Preexisting pituitary adenoma','Perimenopause','Hypertension','Sickle cell anemia'],
 [3],'정답 ③ Perimenopause – pituitary apoplexy는 기존 adenoma에서 spontaneous, postpartum(Sheehan), 당뇨병·고혈압·sickle cell anemia·acute shock과 관련. perimenopause 관련 내용은 없음. (참고: 강의록 시상하부와 뇌하수체 기능) '+_APO,
 ['학습지 96–97쪽',M3],PJ),
# ── 97쪽 ──
(S,'hpf-anat',2019,'객9','두통을 주소로 55세 남성이 내원하였다. 내원 시 일측의 안검하수와 양안의 불완전 안근마비 증상을 보였다. Brain MRI상 sellar region에 mass소견이 보였다. 내원 시 환자의 증상을 고려할 때 침범이 가장 의심되는 부위는?',
 ['Pituitary','Optic chiasm','Hypothalamus','Cavernous sinus','Frontal lobe'],
 [4],'정답 ④ Cavernous sinus – lateral mass invasion → cavernous sinus 침범: CN III·IV·VI palsy, CN V 안·상악분지(diplopia, ptosis, ophthalmoplegia, 안면감각 감소). optic chiasm 압박은 시야반맹(hemianopsia), suprasellar extension. stalk section phenomenon = early hyperprolactinemia. (참고: 강의록 – Evaluation of sellar masses, local mass effects)',
 ['학습지 97–98쪽',M4],PJ),
(S,'hpf-apo',2018,'객8','63세 여자가 갑작스런 심한 두통과 기운 없음을 호소하며 응급실에 왔다. 과거력 및 가족력상 특이 소견은 없었다. 내원 시 혈압 80/60 mmHg , 혈당은 65 mg/dL 였고, CBC 및 신기능과 간기능에 이상소견은 없었다. 내원 후 촬영한 뇌하수체 MRI에서 출혈을 동반한 뇌하수체 선종이 1.6cm 크기로 확인되었고 안과 진찰에서 이상소견은 없었다. 이 환자에 대한 설명 중 가장 거리가 먼 것은?',
 ['Glucocorticoid 투여가 필요하다.','수술적 치료가 필요하다.','고혈압과 당뇨병이 관련 있다.','의식 소실 및 사망을 초래할 수 있다.','뇌하수체 기능저하로 이어질 수 있다.'],
 [2],'정답 ② – pituitary apoplexy. 수술(응급)은 significant & progressive visual loss, cranial nerve palsy, LOC가 있을 때 – 이 환자는 안과 진찰 정상이라 적응증 아님 → high-dose glucocorticoid. ③ 관련 인자, ④ 미치료 시 초래, ⑤ 대부분 발생. (참고: 강의록 – 시상하부와 뇌하수체 기능) '+_APO,
 ['학습지 97–98쪽(97쪽 2019 객8 해설 상자에도 「관련 기출」로 같은 문제·정답 ② 첨부)',M3],PJ),
# ── 98쪽 ──
(S,'hpf-ghd',2018,'객9','성인 성장호르몬 결핍에 대한 설명이다. 가장 거리가 먼 것은?',
 ['increased body fat mass','increased waist - to - hip ratio','Decreased cardiac function','Increased fibrinolytic activity','Omental obesity'],
 [4],'정답 ④ – 표(Features of adult GH deficiency)에는 decreased fibrinolytic activity. Body composition: increased body fat mass, central fat, increased waist-to-hip ratio, decreased lean body mass / exercise capacity: impaired cardiac function / CV risk: abnormal lipid, decreased fibrinolytic activity, atherosclerosis, omental obesity. (참고: 강의록 41p)',
 ['학습지 98–99쪽',M3],PJ),
# ── 99쪽 ──
(S,'hpf-reg',2017,'객7','뇌하수체에 대한 설명으로 옳지 않은 것은?',
 ['Sella turcica 내부에 위치한다.','Sup 및 inf hypophyseal artery로부터 혈류를 공급받는다.','뇌하수체 전엽에는 Prolactin, GH, ACTH, LH, FSH, TSH이 생성되고 분비된다.','Somatostatin은 thyrotrope 의 기능을 촉진하는 작용을 갖는다.','말초 호르몬(Peripheral hormones)의 feedback 조절을 받는다.'],
 [4],'정답 ④ – somatostatin은 thyrotrope 기능을 억제. 나머지는 맞는 설명. 「강의록 기반으로 새롭게 내신 문제, 자세히 읽어보면 내용은 전부 나와 있습니다」. (참고: 통합강의록 뇌하수체 part)',
 ['학습지 99쪽'],PJ),
(S,'hpf-apo',2017,'객8','8개월 전 뇌하수체 선종을 진단받고 관찰중인 45세 여자가 갑작스런 두통과 무력감으로 응급실로 왔다. 혈압 90/60 mmHg, 맥박 120회/분 이었고 검사결과는 아래와 같다. 가장 먼저 투여해야 할 것은?\n혈색소 11.5g/dL, 혈당70mg/dL\n혈액요소질소 22mg/dL\nCreatinine 1.1mg/dL\nNa⁺ 121meq/L, K⁺ 3.8meq/L',
 ['Glucocorticoid','Thyroxine','Growth hormone','Dopamine','Somatostatin analogues'],
 [1],'정답 ① Glucocorticoid – pituitary apoplexy(endocrine emergency: 저혈당·저혈압·shock). 치료 high dose glucocorticoid, hypopituitarism이 대부분 발생. 「life threatening condition을 초래할 수 있는 호르몬의 공급이 가장 중요」. 2014년 1차 12·24번, 2013년 1차 25번과 비슷. (참고: 내분비학 통합강의록-시상하부와 뇌하수체 기능) '+_APO,
 ['학습지 99–100쪽','학습지: 「박태선 교수님께서는 지엽적으로 Sheehan’s syndrome을 내셨습니다.」',M3],PJ),
# ── 100쪽 ──
(S,'hpf-test',2017,'객9','뇌하수체-표적기관 축의 기능을 평가하는 검사 중 insulin을 이용하여 평가하는 호르몬은?',
 ['Growth hormone (GH)','TSH','FSH','LH','Prolactin'],
 [1],'정답 ① GH – 복합 뇌하수체 자극검사: GH = 인슐린 유도 저혈당검사·GHRH 유발검사, ACTH = 인슐린 유도 저혈당검사·CRH 유발검사, TSH·prolactin = TRH 유발검사, FSH·LH = GnRH 유발검사. (참고: 통합강의록 내분비학, Harrison table402-2)',
 ['학습지 100쪽','학습지 답 상자 담당교수: 박태선(2017 문제지만 답 상자 표기 그대로)',M3],PT),
(S,'hpf-fb',2016,'객1','뇌하수체가 포함되지 않은 음성 되먹이기 기전은?',
 ['렙틴과 시상하부','IGF-1과 성장호르몬','코티솔과 부신피질자극호르몬','테스토스테론과 황체형성호르몬','갑상샘 호르몬과 갑상샘 자극호르몬'],
 [1],'정답 ① – 수업시간에 뇌하수체를 포함하지 않는 되먹임 기전 4가지: 렙틴과 시상하부, 칼슘과 PTH, 포도당과 인슐린, 레닌과 알도스테론. (참고: 통합강의록 p31)',
 ['학습지 100쪽',MG],PT),
(S,'hpf-sheehan',2016,'객2','45세 여자가 자궁근종 수술을 위해 검사를 받던 중 혈액 검사에서 이상이 발견되어 왔다. 10년 전부터 시한증후군으로 히드로코티손과 레보티록신을 복용하고 있다. 검사결과는 다음과 같다. 조치는?\n포도당 95 mg/dL, Na/K/Cl 140/4.2/108 mEq/L\nT3 105 ng/dL (참고치 77-135)\n유리 T4 1.35 ng/dL (참고치 0.8~ 1.7)\n갑상샘자극호르몬 0.02 mIU/L (참고치 0.34~4.25)\n코티솔 2.3 ug/dL (참고치 5~25)',
 ['경과관찰','레보티록신 감량','히드로코티손 증량','안장 자기공명영상 촬영','갑상샘자극호르몬 방출호르몬 자극검사'],
 [1],'정답 ① 경과관찰 – 포도당·Na·K·Cl·T3·유리 T4 정상, TSH 감소(뇌하수체 TSH 결핍 자체), 코티솔 감소(ACTH 결핍 자체) → 현재 보충이 적절. 시한증후군 치료 = 평생 호르몬 보충(corticosteroid, levothyroxine, estrogen ± progesterone, 필요 시 GH), 스트레스·수술·치과 시술 때 용량 조절, 정기 혈액검사. (참고: 뇌하수체 기능 저하증, 인터넷검색)',
 ['학습지 100–101쪽','복원자 해설은 인터넷 검색 자료 – 중추성 결핍에서 TSH·cortisol 수치가 보충 적절성 지표가 아니라는 설명은 올해 강의록에 없음(확인 필요)',M3],PT),
# ── 101쪽 ──
(S,'hpf-order',2015,'객19','뇌하수체의 압박이나 파괴가 일어났을 때 뇌하수체 자극호르몬 손상의 순서는?',
 ['LH > GH > FSH > TSH > ACTH','ACTH > LH > FSH > GH > TSH','GH > FSH > LH > TSH > ACTH','TSH > ACTH > FSH > GH > LH','FSH > GH > TSH > ACTH > LH'],
 [3],'정답 ③ GH > FSH > LH > TSH > ACTH. 복원자: 「⑤ FSH>GH>TSH>ACTH>LH 답 <- 답이 아닌데 답이라고 적어놓으셨습니다. 함정입니다」. (참고: 박태선 교수님 강의록-이차성 뇌하수체 기능저하증) '+_ORD,
 ['학습지 101–102쪽',M3],PT),
# ── 102쪽 ──
(S,'hpf-rep',2015,'객20','뇌하수체 수술 후 범발성 뇌하수체 기능부전으로 진단받은 40세 여자의 호르몬 치료에 관한 설명으로 옳은 것은?',
 ['글루코코르티코이드와 갑상선 호르몬을 병행 투여한다.','복합 호르몬 대체요법 시 성장호르몬을 포함시켜야 한다.','갑상선 호르몬 투여한 후 글루코코르티코이드 투여한다.','글루코코르티코이드 투여 후 갑상선 호르몬 투여한다.','복합호르몬 대체 요법 시 염류코르티코이드가 포함되어야 한다.'],
 [4],'정답 ④ – 호르몬 치료 순서: 성인 cortisol → thyroid H → sex H, 소아 cortisol → thyroid H → GH → sex H. thyroxine을 먼저 주면 metabolism 증가로 cortisol이 더 부족 → adrenal crisis. (참고: KMLE 내분비, 통합강의록 p37-38) '+_REP,
 ['학습지 102쪽',M3],PT),
(S,'hpf-sheehan',2014,'객12','68세 여자가 식욕부진 무력감 및 구토 때문에 병원에 왔다. 막내를 출산할 때 질 출혈이 심했으며, 이후 모유가 나오지 않고 월경이 회복 되지 않았다. 환자는 마른 체형이고 얼굴은 창백하였으며 액모와 음모는 없었다. 혈액검사 결과는 다음과 같다.\nACTH 10.8 pg/mL (정상 6-76)\n코티솔 1.08 ㎛/dL (정상 5-25)\n난포자극 호르몬 1.2 U/L (정상 18-153)\n가장 먼저 투어 해야 할 것은?',
 ['레보티록신','바소프레신','글루코코르티코이드','에스트로겐','플루드로코티손'],
 [3],'정답 ③ 글루코코르티코이드 – 임상증상과 코티솔 수치로 Sheehan 증후군. 치료는 당질코르티코이드. 뇌하수체 졸증이 의심되면 혈청 코르티솔·갑상선 호르몬을 측정하고 즉시 당질코르티코이드. 혈액검사 항목은 모두 복원하지 못함. (참고: 2014 내분비 통합강의록, 13년 1차 25번) '+_SH,
 ['학습지 102–103쪽','학습지 해설의 「혈청 코티졸 레벨이 높은 점」은 낮은 점(1.08, 정상 5–25)의 오기로 보임 – 정답에는 영향 없음',M3],PT),
# ── 103쪽 ──
(S,'hpf-test',2014,'객16','다음 환자에게 적절한 검사 방법은?\n22세 남자가 심한 전신쇠약감을 주소로 병원에 왔다. 식욕감소, 3개월 동안 체중 감소, 성욕 감소. 1년 전 군복무중 출혈열콩팥증후군으로 치료를 받은 적 있다.\n혈액검사 결과\n혈색소 11\n크레아틴 1.8\nNa 122 / K 4.2\n유리 T4 0.68\n갑상샘자극호르몬 1.05',
 ['복합뇌하수체자극검사','(복원 안 됨)','(복원 안 됨)','(복원 안 됨)','(복원 안 됨)'],
 [1],'정답 ① 복합뇌하수체자극검사 – 갑상선 호르몬이 감소했는데도 TSH가 상승하지 않음 = secondary hypothyroidism, 성욕감퇴·전신쇠약은 성호르몬·코티솔의 전반적 감소 시사 → 뇌하수체 기능저하증 의심. (참고: 내분비학 강의록) '+_CT,
 ['학습지 103쪽','선지 ②–⑤ 원문 복원 안 됨(학습지 빈칸) – 사실상 정답만 보고 넘어가는 카드','2013 객26과 같은 증례',M3],PT),
(S,'hpf-apo',2014,'객24','뇌하수체 선종으로 경과 관찰 중이던 36세 여자가 갑자기 심한 두통과 시력장애를 주소로 응급실에 내원하였다. 다음 중 옳지 않은 것은?',
 ['임신 중 발생빈도가 높다.','고용량 스테로이드가 도움이 된다.','뇌하수체 종양의 출혈 경색이 원인이다.','갑작스런 시야장애는 응급수술을 요구한다.','뇌하수체 기능 저하증은 흔치 않다.'],
 [5],'정답 ⑤ – 뇌하수체 졸증 뒤 뇌하수체 부전은 매우 흔함. ① 임신 중 뇌하수체 증식은 출혈·경색 위험 증가(해리슨), ② 즉시 당질코르티코이드, ③ 출혈성 경색은 뇌하수체 선종에서 가장 흔함, ④ 시야결손·의식장애 → 즉시 수술. 「기능이 정상」 지문은 통합강의록 42쪽 empty sella 부분에서 가져온 듯. (참고: 내분비학 통합강의록 p.41) '+_APO,
 ['학습지 103–104쪽',M3,M4],PT),
# ── 104쪽 ──
(S,'hpf-diurnal',2014,'객25','아래 설명된 수면 각성 주기를 나타내는 호르몬은?\n[수면 시작 시 감소, 잠에서 깰 때 최고 농도를 나타냄]',
 ['코르티솔','멜라토닌','프로락틴','성장호르몬','갑상샘자극호르몬'],
 [1],'정답 ① 코르티솔. (참고: 내분비 강의록 p34) '+_DIU,
 ['학습지 104쪽',MG],PT),
(S,'hpf-sheehan',2013,'객25','52세 여자가 식욕부진 무력감 및 구토 때문에 병원에 왔다. 막내를 출산할 때 질 출혈이 심했으며, 이후 모유가 나오지 않고 월경이 회복 되지 않았다. 환자는 마른 체형이고 얼굴은 창백하였으며 액모와 음모는 없었다. 가장 먼저 투어 해야 할 것은?',
 ['갑상샘 호르몬','항생제','글루코코르티코이드','(복원 안 됨)','(복원 안 됨)'],
 [3],'정답 ③ 글루코코르티코이드 – Sheehan 증후군(산과적 출혈 → 뇌하수체 전엽 허혈성 괴사 → 기능저하). 과다출혈 산모가 출산 뒤 저혈압·빈맥·저혈당·모유 생산 안 됨이면 의심. 뇌하수체 졸증이 의심되면 혈청 코티졸·갑상선 호르몬 측정 후 즉시 당질코르티코이드. 「위의 복원은 강의록에 명시된 문제 – 실제 기출과 조금 달랐던 것 같으나 Sheehan 증례」. (참고: 통합강의록 박태선 교수님) '+_SH,
 ['학습지 104쪽','선지 ④·⑤ 원문 복원 안 됨(학습지 빈칸)',M3],PT),
(S,'hpf-test',2013,'객26','24세, 남자, 전신쇠약감, 성욕감소, 식욕감소, 6개월 동안 6kg감소, 과거 출혈열콩팥증, creatinine 1.4, 혈압 약간 낮음 (110/?), 헤모글로빈 10, 공복당 68, 혈중 나트륨 감소, fT4 감소, TSH 정상범위, 필요한 검사는?',
 ['(복원 안 됨)','(복원 안 됨)','(복원 안 됨)','복합뇌하수체자극검사','(복원 안 됨)'],
 [4],'정답 ④ 복합뇌하수체자극검사 – combined anterior pituitary test(GHRH, CRH, GnRH, TRH iv): 뇌하수체 기능부전 의심 시, 또는 선종 수술·방사선 치료 전후 기능 평가 – 표적기관 호르몬치와 함께 판독. 출혈열콩팥증 출혈 → 허혈에 약한 전엽 손상 → 전신쇠약·식욕감소·체중감소·성욕감소·저혈당·저나트륨. (참고: 강의록 p61 3. 진단방법표) '+_CT,
 ['학습지 104쪽','선지 ①②③⑤ 원문 복원 안 됨(학습지 빈칸)','2014 객16과 같은 증례',M3],PT),
# ── 105쪽 ──
(S,'hpf-empty',2013,'객27','두통을 자주 호소하는 46세 여자의 뇌 자기공명 사진 소견이다. 옳은 설명은?',
 ['저체중 환자에서 흔하다.','수술적 처치가 필요하다.','뇌하수체의 주기적인 추적검사가 필요하다.','뇌하수체의 기능저하증은 잠행성으로 나타난다.','납작해진 뇌하수체의 윗부분인 sella는 공기로 채워져 있다.'],
 [4],'정답 ④ – 공터키안 증후군(empty sella): incompetent diaphragma sella로 suprasellar subarachnoid space가 herniation, 뇌하수체가 납작해지고 sella는 CSF로 채워짐(⑤ X). MRI·CT에서 우연히, 다산·비만·두통 환자(① X), 정상 뇌하수체 기능, 기능저하증은 잠행성(④ O), 치료는 안심시키고 결핍 증상에 따라(②③ X). (참고: 박태선 교수님 강의록 p62~63)',
 ['그림 문항','학습지 105쪽',M3],PT),
(S,'hpf-empty',2011,'객44',None,None,None,'',['2011 객44(학습지 「내분비 영상학」 단원 684쪽에 잘못 분류): 문제 글 「두통을 호소하는 46세 여자의 MRI를 촬영한 소견이다. 설명으로 옳은 것은?」, 선지 글은 복원 안 됐지만 해설(① 다산·비만·두통 ✗ ② 치료 ✗ ③ 추가 검사 ✗ ④ 잠행성 기능저하 ✓ ⑤ CSF ✗, 박태선 강의록 p.31 같은 MR 사진)로 같은 문제·정답 ④'],PT),
(S,'hpf-diurnal',2012,'객21','호르몬의 주기변화에 대한 설명으로 옳은 것은?',
 ['코티졸은 아침에 일어났을 때 가장 많이 분비된다.','성장호르몬은 수면 시작 시 가장 적게 분비된다.','프로락틴은 오후에 가장 많이 분비된다.','멜라토닌은 낮에 가장 많이 분비된다.','갑상선 자극 호르몬은 밤에 분비가 증가한다.'],
 [1],'정답 ① – 코르티솔은 잠에서 깰 때(이른 아침) 최고. 성장호르몬은 수면 첫 2시간 surge, 프로락틴은 밤중(수면 시작 직후), 멜라토닌은 밤, TSH는 수면 시작 시 감소. (참고: 내분비학 강의록 46p) '+_DIU,
 ['학습지 105쪽','학습지 원문에 빈 「⑥」 번호가 하나 더 있음(내용 없음 – 뺌)',MG],PT),
(S,'hpf-order',2012,'객22','뇌하수체 압박이나 파괴에 의해 일어나는 자극 호르몬의 손상 순서는?',
 ['GH > TSH > LH > FSH > ACTH','ACTH > FSH > LH > TSH > GH','ACTH > TSH > LH > FSH > GH','GH > FSH > LH > TSH > ACTH','GH > FSH > LH > ACTH > TSH'],
 [4],'정답 ④ – Trophic hormone failure associated with pituitary compression or destruction usually occurs sequentially GH>FSH>LH>TSH>ACTH(「장성갑부!!」). (참고: 박태선 교수님 통합강의록 60쪽) '+_ORD,
 ['학습지 105쪽',M3],PT),
(S,'hpf-diurnal',2011,'객41','아래 설명된 수면 각성 주기를 나타내는 호르몬은?\n[수면시작시 감소, 잠에서 깰 때 최고 농도를 나타냄]',
 ['코르티졸','멜라토닌','프로락틴','성장호르몬','갑상샘자극호르몬'],
 [1],'정답 ① 코르티졸. (참고: 박태선 교수님, 강의록 21p) '+_DIU,
 ['학습지 105–106쪽',MG],PT),
# ── 106쪽 ──
(S,'hpf-test',2011,'객42','뇌하수체 기능 검사에서 인슐린 내성검사 (insulin tolerance test)에 의해 분비가 증가되는 호르몬은?',
 ['황체호르몬','여포자극호르몬','프로락틴호르몬','부신피질자극호르몬','갑상선분비자극호르몬'],
 [4],'정답 ④ 부신피질자극호르몬 – insulin tolerance test는 인슐린으로 저혈당을 유발해 혈당을 올리는 호르몬 분비를 봄 → GH·ACTH 평가(ACTH → 부신피질 cortisol). cortisol·GH = insulin counterregulatory hormones. (참고: 내분비학 강의록 28page, 박태선pf part)',
 ['학습지 106쪽',M3],PT),
(S,'hpf-rep',2011,'객43','뇌하수체 기능저하증이 나타난 25세 여자에서 호르몬을 보충할 때 가장 적절한 순서는?',
 ['TSH – ACTH – GH – FSH - LH','ACTH – TSH – LH - FSH - GH','FSH – LH – GH – TSH - ACTH','GH – LH – FSH – TSH - ACTH','ACTH – GH – FSH - LH – TSH'],
 [2],'정답 ② – 결핍 순서(GH>FSH>LH>TSH>ACTH)의 역순, ACTH부터 먼저 준다. (참고: 강의록 27p. 박태선 교수님 파트) '+_REP,
 ['학습지 106쪽',M3],PT),
]

# 12/14 메인: 아래 22문제는 내용이 3교시 이경애 「뇌하수체 기능저하증」(07 강의록 p.3–22: 원인·apoplexy p.9·empty sella p.10·결핍 순서 p.3·검사 p.12–15·보충 p.16–22)에 해당 → 3교시 칸으로 붙임(L_hpf YSEC 'hpf_hypo').
#   2교시 수업은 06 강의록 p.3–8·18만 다룸(STT 00:20 「뒤쪽 내용은 다음 시간에 이어서 할 내용하고 모두 겹쳐」).
_TO_HYPO={(2025,'객43'),(2025,'객44'),(2023,'객2'),(2020,'객11'),(2019,'객7'),(2019,'객8'),(2018,'객8'),(2018,'객9'),(2017,'객8'),(2017,'객9'),(2016,'객2'),(2015,'객19'),(2015,'객20'),(2014,'객12'),(2014,'객16'),(2014,'객24'),(2013,'객25'),(2013,'객26'),(2013,'객27'),(2012,'객22'),(2011,'객42'),(2011,'객43')}
Y=[(('hpf_hypo',)+y[1:]) if (y[2],y[3]) in _TO_HYPO else y for y in Y]
assert sum(y[0]=='hpf_hypo' for y in Y)==22
