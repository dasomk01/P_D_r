# 야마 선지별 해설 · 시상하부와 뇌하수체 기능(y_hpf). 태그 c=올해 수업(강의록·STT)에 있음 / w=학습지에만 / k=수업 외 지식
# 약칭: 06 = 12/14 2교시 박지현 강의록 「06. 시상하부와 뇌하수체 기능」, STT = 12/14 2교시. 06 p.9–21은 수업에서 안 읽었지만 올해 강의록에 있으므로 c.
NR=('선지 원문 복원 안 됨(학습지 빈칸)','w')
_APO_TX=('정답 – apoplexy는 즉각 평가와 glucocorticoid 치료가 중요(06 p.10)','c')
_DIU_COR=('정답 – 코르티솔은 수면 시작 시 감소, 잠에서 깰 때 최고(학습지; 올해 12/11 분비 p.5 – y_gen 기록)','c')
_DIU_MEL=('틀림 – 멜라토닌은 밤에 생산, 햇빛에 중단(학습지). 올해 강의엔 아민 호르몬 예(역사 p.5–6)로만, 분비 리듬은 없음','w')
_DIU_PRL=('틀림 – 프로락틴은 밤중, 수면 시작 직후 최고(학습지; 12/11 분비 p.11 수면이 PRL 증가)','c')
_DIU_GH=('틀림 – 성장호르몬은 수면 첫 2시간 surge(학습지; 12/11 분비 p.5 서파수면)','c')
_DIU_TSH=('틀림 – TSH는 수면 시작 시 감소(학습지). 12/11 분비 p.11은 「TSH shows circadian variation」까지만','w')
X = {
('hpf-cause',2025,'객43'):[
  ('정답 – Vascular causes: pituitary apoplexy, postpartum pituitary necrosis(06 p.9)','c'),
  ('Neoplastic(종양 압박, 06 p.9) – 혈관성 아님','c'),
  ("Neoplastic 쪽(TABLE 391-1 Rathke's cyst, 06 p.9)",'c'),
  ('Inflammatory/infiltrative(06 p.9)','c'),
  ('Infections(TABLE 391-1, 06 p.9)','c')],
('hpf-empty',2025,'객44'):[
  ('정답 – empty sella는 영상학적 소견, 대부분 기능 정상(06 p.11) → 안심·관찰','c'),
  ('응급 glucocorticoid는 apoplexy 치료(06 p.10) – 무증상 empty sella엔 불필요','c'),
  ('결핍이 확인된 경우에만 보충(06 p.19) – 무증상이면 불필요','c'),
  ('결핍 확인 없이 보충하지 않음(06 p.19)','c'),
  ('GH 보충은 성인 GHD가 명확히 진단·적응증 있을 때(06 p.20)','c')],
('hpf-cell',2023,'객1'):[
  ('틀림 – corticotrope는 T-Pit(06 p.4 표, p.5 TPIT-lineage)','c'),
  ('정답 – somatotrope는 Prop-1, Pit-1(06 p.4 표, p.5 PIT1-lineage)','c'),
  ('틀림 – lactotrope는 Prop-1, Pit-1(06 p.4)','c'),
  ('틀림 – thyrotrope는 Prop-1, Pit-1, TEF(06 p.4)','c'),
  ('틀림 – gonadotrope는 SF-1, DAX-1(06 p.4, p.5 SF1-lineage)','c')],
('hpf-apo',2023,'객2'):[
  _APO_TX,
  ('항혈소판제 – 강의록에 없음, 출혈에 오히려 해로움','k'),
  ('갑상선 호르몬보다 glucocorticoid 먼저(06 p.19)','c'),
  ('수술은 진행하는 시력저하·심한 CN palsy·의식저하 때(06 p.10) – 경미한 시야변화는 우선 glucocorticoid','c'),
  ('항응고제 – 강의록에 없음, 출혈에 금기','k')],
('hpf-reg',2022,'객15'):[
  ('정답 – TSH 억제: somatostatin(SRIF)·dopamine, PRL 억제: dopamine(06 p.4 표, STT 12:02–13:55)','c'),
  ('틀림 – SRIF는 PRL 억제 인자가 아님(06 p.4)','c'),
  ('틀림 – GHRH는 GH 자극 인자(06 p.4)','c'),
  ('틀림 – GnRH는 gonadotrope 자극 인자(06 p.4)','c'),
  ('틀림 – CRH는 corticotrope 자극 인자(06 p.4)','c')],
('hpf-cell',2022,'객16'):[
  ('Corticotroph – T-Pit, 표적 adrenal(06 p.4)','c'),
  ('정답 – Pit-1 양성, target liver·bone(06 p.4 표, p.5)','c'),
  ('Lactotroph – Pit-1이지만 target breast(06 p.4)','c'),
  ('Thyrotroph – Pit-1이지만 target thyroid(06 p.4)','c'),
  ('Gonadotroph – SF-1, target ovary·testis(06 p.4)','c')],
('hpf-test',2021,'객12'):[
  ('정답 – lactotrope stimulator TRH(06 p.4, STT 10:12–12:02), TRH test로 PRL 평가(06 p.16 표)','c'),
  ('GH – ITT·GHRH-arginine·glucagon 등(06 p.16–17)','c'),
  ('FSH – GnRH test(06 p.17 표)','c'),
  ('LH – GnRH test(06 p.17 표)','c'),
  ('ACTH – ITT·CRH·metyrapone(06 p.16)','c')],
('hpf-apo',2020,'객11'):[
  ('갑상선 호르몬보다 glucocorticoid 먼저(06 p.19)','c'),
  _APO_TX,
  ('GH 보충은 응급 처치 아님(06 p.20)','c'),
  ('성호르몬 보충은 응급 처치 아님(06 p.19)','c'),
  ('수술은 진행하는 시력저하·의식저하 때(06 p.10) – 우선 glucocorticoid','c')],
('hpf-cause',2019,'객7'):[
  ('정답 – 면역관문억제제(ipilimumab = CTLA-4 억제제) 관련 hypophysitis: 07 강의록 p.7–8 「Immune checkpoint inhibitor-associated hypophysitis: particularly associated with CTLA-4 inhibitors」·STT 12/14 3교시 16:38–17:03(ACTH 결핍이 흔하고 회복 안 됨), 커진 뇌하수체 + 두꺼운 stalk = 08 강의록 p.19 그림 「Hypophysitis with stalk thickening」(STT 12/14 4교시 19:24)','c'),
  ('Empty sella – 안장이 CSF로 차 보이는 영상 소견, 뇌하수체가 커지지 않음, 대개 우연히 발견(07 강의록 p.10, 06 p.11)','c'),
  ('Sheehan – 분만 때 큰 출혈·저혈압으로 생기는 뇌하수체 경색(07 p.10, STT 12/14 3교시 24:20), 면역항암제와 무관','c'),
  ("Rathke's cyst – 낭종(08 강의록 p.18·20 그림), 면역항암제와 무관","c"),
  ('Hemochromatosis – 침윤성 원인(06 p.9), 면역항암제와 무관','c')],
('hpf-apo',2019,'객8'):[
  ('관련 – postpartum: 임신 때 커진 뇌하수체가 분만 출혈·저혈압으로 경색(Sheehan, 06 p.10, STT 12/14 3교시 24:20)','c'),
  ('관련 – 졸중은 대개 기존 선종(특히 macroadenoma) 안의 출혈·경색(07 p.9, 06 p.10, STT 12/14 3교시 18:02)','c'),
  ('정답 – perimenopause는 관련 인자 목록(06 p.10)에 없음','c'),
  ('관련 – hypertension(06 강의록 p.10 관련 인자 – 수업에서 읽지는 않은 쪽)','c'),
  ('관련 – sickle cell disease(06 강의록 p.10 관련 인자 – 수업에서 읽지는 않은 쪽)','c')],
('hpf-anat',2019,'객9'):[
  ('뇌하수체 자체 – 안검하수·안근마비 설명 못 함','c'),
  ('optic chiasm 압박은 시야반맹(06 p.3·6, STT 18:15)','c'),
  ('시상하부 – 식욕·체온 등 항상성(06 p.8), 안근마비와 무관','c'),
  ('정답 – cavernous sinus 안 oculomotor·trochlear·trigeminal nerve(06 p.6 그림, STT 19:15)','c'),
  ('전두엽 – personality disorder·anosmia(선종 p.8 TABLE 392-1), 안근마비와 무관','c')],
('hpf-apo',2018,'객8'):[
  ('맞음 – glucocorticoid 치료(06 p.10)','c'),
  ('정답(틀린 설명) – 안과 정상·의식 명료면 보존적 치료(06 p.10)','c'),
  ('맞음 – diabetes·hypertension 관련(06 p.10)','c'),
  ('맞음 – 의식저하·shock(06 p.10)','c'),
  ('맞음 – 기능저하증으로 이어짐(학습지; 06 p.9 vascular cause)','c')],
('hpf-ghd',2018,'객9'):[
  ('맞음 – increased body fat mass(06 p.20 표)','c'),
  ('맞음 – increased waist-to-hip ratio(06 p.20 표)','c'),
  ('맞음 – impaired cardiac function(06 p.20 표)','c'),
  ('정답 – 표에는 Decreased fibrinolytic activity(06 p.20)','c'),
  ('맞음 – omental obesity(06 p.20 표)','c')],
('hpf-reg',2017,'객7'):[
  ('맞음 – sella turcica 안(06 p.3)','c'),
  ('맞음 – superior·inferior hypophyseal artery(06 p.8 그림)','c'),
  ('맞음 – 전엽 6가지(06 p.3)','c'),
  ('정답(틀린 설명) – somatostatin은 thyrotrope 억제 인자(06 p.4 표, STT 13:55)','c'),
  ('맞음 – 표적 호르몬 negative feedback(06 p.7)','c')],
('hpf-apo',2017,'객8'):[
  ('정답 – 저혈압·저나트륨·저혈당 → glucocorticoid 먼저(06 p.10·19)','c'),
  ('thyroxine보다 glucocorticoid 먼저(06 p.19)','c'),
  ('GH는 응급 처치 아님(06 p.20)','c'),
  ('dopamine(agonist)은 PRL 종양 치료(06 p.4, STT 13:01) – 여기선 아님','c'),
  ('somatostatin 유사체는 말단비대증 치료(06 p.4, STT 09:22)','c')],
('hpf-test',2017,'객9'):[
  ('정답 – ITT는 GH·ACTH–cortisol 평가(06 p.16–17)','c'),
  ('TSH – TRH test(06 p.17 표)','c'),
  ('FSH – GnRH test(06 p.17 표)','c'),
  ('LH – GnRH test(06 p.17 표)','c'),
  ('Prolactin – TRH test(06 p.16 표)','c')],
('hpf-fb',2016,'객1'):[
  ('정답 – 렙틴은 지방 → 시상하부 직접(비만 p.7·STT 12/17 1교시 10:48)','c'),
  ('IGF-1 → somatotrope 억제(06 p.4 표)','c'),
  ('glucocorticoid → corticotrope 억제(06 p.4 표)','c'),
  ('sex steroids → gonadotrope 억제(06 p.4 표)','c'),
  ('T3·T4 → thyrotrope 되먹임(06 p.4 표)','c')],
('hpf-sheehan',2016,'객2'):[
  ('정답 – FT4 정상이면 유지: 중추성은 TSH 말고 free T4로 조절(저하증 p.22)','c'),
  ('감량 근거 없음 – 「Monitor free T4 rather than TSH」(저하증 p.22), FT4 정상','c'),
  ('증상·전해질 정상 – 증량 근거 없음(수술 때는 스트레스 용량 조절, 06 p.19)','c'),
  ('새 증상 없어 영상 불필요','k'),
  ('이미 진단된 결핍 – 자극검사 불필요','k')],
('hpf-order',2015,'객19'):[
  ('틀림 – GH가 가장 먼저(06 p.9)','c'),
  ('틀림 – ACTH는 가장 늦게(06 p.9·15)','c'),
  ('정답 – GH → FSH/LH → TSH → ACTH(06 p.9)','c'),
  ('틀림 – TSH·ACTH는 늦게(06 p.15)','c'),
  ('틀림 – GH가 가장 먼저, ACTH가 마지막(06 p.9, 저하증 p.3)','c')],
('hpf-rep',2015,'객20'):[
  ('병행이 아니라 glucocorticoid 우선(06 p.19)','c'),
  ('GH는 「적절한 환자에서」 – 필수 아님(06 p.19)','c'),
  ('순서 거꾸로 – adrenal crisis 위험(06 p.19)','c'),
  ('정답 – adrenal insufficiency 먼저 평가, glucocorticoid 우선(06 p.19)','c'),
  ('ACTH 결핍은 mineralocorticoid 비교적 보존(06 p.15) – 필수 아님','c')],
('hpf-sheehan',2014,'객12'):[
  ('levothyroxine보다 glucocorticoid 먼저(06 p.19)','c'),
  ('바소프레신 – AVP 결핍은 다뇨·다음(저하증 p.22), 이 환자엔 없음','c'),
  ('정답 – cortisol 1.08로 낮음 → glucocorticoid 먼저(06 p.19)','c'),
  ('성호르몬은 나중(06 p.19)','c'),
  ('ACTH 결핍은 mineralocorticoid 비교적 보존(06 p.15) – fludrocortisone 불필요','c')],
('hpf-test',2014,'객16'):[
  ('정답 – Combined anterior pituitary test(06 p.17 표); FT4↓·TSH 부적절 정상 = central(06 p.17)','c'),
  NR,NR,NR,NR],
('hpf-apo',2014,'객24'):[
  ('맞음 – 임신 중 뇌하수체 hyperplastic enlargement → 출혈·경색 위험(06 p.10)','c'),
  ('맞음 – glucocorticoid 치료(06 p.10)','c'),
  ('맞음 – 기존 adenoma의 급성 출혈·경색(06 p.10·13)','c'),
  ('맞음 – 진행하는 시력저하 → urgent decompression(06 p.10)','c'),
  ('정답(틀린 설명) – apoplexy 뒤 hypopituitarism은 흔함(학습지; 06 p.9 vascular cause)','c')],
('hpf-diurnal',2014,'객25'):[_DIU_COR,_DIU_MEL,_DIU_PRL,_DIU_GH,_DIU_TSH],
('hpf-sheehan',2013,'객25'):[
  ('갑상선 호르몬보다 glucocorticoid 먼저(06 p.19)','c'),
  ('감염 소견 없음 – 항생제 아님','k'),
  ('정답 – Sheehan(06 p.10) → glucocorticoid 먼저(06 p.19)','c'),
  NR,NR],
('hpf-test',2013,'객26'):[NR,NR,NR,
  ('정답 – Combined anterior pituitary test(06 p.17 표); fT4↓·TSH 정상 = central(06 p.17)','c'),
  NR],
('hpf-empty',2013,'객27'):[
  ('틀림 – 다산·비만 환자에서 흔함(학습지)','w'),
  ('틀림 – 수술 불필요, 대부분 기능 정상(06 p.11)','c'),
  ('틀림 – 안심시키고 결핍 증상에 따라 치료(학습지). 06 p.11은 대부분 기능 정상·일부 서서히 저하까지만','w'),
  ('정답 – 일부에서 hypopituitarism이 서서히(06 p.11)','c'),
  ('틀림 – sella는 CSF로 채워짐(06 p.11)','c')],
('hpf-diurnal',2012,'객21'):[_DIU_COR,_DIU_GH,_DIU_PRL,_DIU_MEL,_DIU_TSH],
('hpf-order',2012,'객22'):[
  ('틀림 – TSH는 FSH/LH 뒤(06 p.9)','c'),
  ('틀림 – 거꾸로(06 p.9)','c'),
  ('틀림 – 거꾸로(06 p.9)','c'),
  ('정답 – GH → FSH/LH → TSH → ACTH(06 p.9)','c'),
  ('틀림 – ACTH가 마지막(06 p.9·15)','c')],
('hpf-diurnal',2011,'객41'):[_DIU_COR,_DIU_MEL,_DIU_PRL,_DIU_GH,_DIU_TSH],
('hpf-test',2011,'객42'):[
  ('황체형성호르몬 – GnRH test(06 p.17 표)','c'),
  ('FSH – GnRH test(06 p.17 표)','c'),
  ('프로락틴 – TRH test로 평가(06 p.16 표), ITT는 GH·ACTH(06 p.17)','c'),
  ('정답 – ITT는 ACTH–cortisol·GH 평가(06 p.17)','c'),
  ('TSH – TRH test(06 p.17 표)','c')],
('hpf-rep',2011,'객43'):[
  ('틀림 – TSH(갑상선 호르몬)보다 ACTH(glucocorticoid) 먼저(06 p.19)','c'),
  ('정답 – 결핍 순서의 반대로 보충(STT 12/14 3교시 46:15), ACTH 교정 뒤 GH(저하증 p.18)','c'),
  ('틀림 – 결핍 순서이지 보충 순서 아님(06 p.9)','c'),
  ('틀림 – 결핍 순서(06 p.9)','c'),
  ('틀림 – TSH가 ACTH 바로 뒤여야(06 p.19)','c')],
}
