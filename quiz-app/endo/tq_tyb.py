# 티야방(동기들이 같이 쓰는 「수업 중 강조」 정리 문서) 12/11·12/14 항목 중 기존 티야·탈야가 직접 묻지 않던 포인트로 만든 티야.
# (12/15 1·3교시·12/14 5교시·12/15 2교시·12/16 각 교시 항목은 기존 티야·탈야·야마가 직접 묻고 있어 연결만 – 새로 만든 건 12/15 4교시 level III(tb-14-01)뿐.)
# build_endo.py 가 TQ 를 모아 해당 수업 모듈 뒤에 붙인다(근거가 「티야방」으로 시작 → 자동 티야). 정답은 1번 자리(빌드가 섞음).
# 내용은 강의록·STT 로 다시 확인 – 티야방 정리본이 강의록과 다르면 강의록·STT 기준, 차이는 해설에 적음.
L1 = '강의록 「01. 내분비대사학 소개_박지현」'
S1 = 'STT 12/11 1교시(박지현)'
L3 = '강의록 「03. 호르몬의 구조와 작용기전_박지현 2」'
S3 = 'STT 12/11 3교시(박지현)'
L4 = '강의록 「04. 호르몬의 분비조절, 과다증과 결핍증 진단」'
S4 = 'STT 12/11 4교시(이경애)'
L8 = '강의록 「08. 뇌하수체 선종」'
S12 = 'STT 12/14 2교시(박지현)'
S14 = 'STT 12/14 4교시(박지현)'
L10 = '강의록 「10. 뇌하수체 질환의 외과적 치료_이종명」'
S16 = 'STT 12/14 6교시(이종명)'
TQ = {
'q07_ade': [
('티야', 'tb-07-01', '강의록 p.3(2교시에 당겨서 수업)에서 성인의 뇌하수체 호르몬 과다분비 및 결핍 증후군의 가장 흔한 원인으로 제시한 것은?',
 ['뇌하수체 선종(pituitary adenoma)', '두개인두종(craniopharyngioma)', '림프구성 뇌하수체염(hypophysitis)', '분만 후 뇌하수체 괴사(Sheehan 증후군)', '라트케 낭종(Rathke’s cleft cyst)'], 1,
 '성인에서 뇌하수체 호르몬 과다분비 및 결핍 증후군의 가장 흔한 원인은 뇌하수체 선종이다. 강의록 p.3 「Pituitary adenomas & hypersecretion syndromes」 첫 줄: 성인에서 과다분비·결핍 증후군의 가장 흔한 원인 – 두개 내 종양의 약 15%, 부검 뇌하수체의 약 1/4에서 1 cm 미만 미세선종, incidentaloma 약 10%. STT 2교시 약 33:32: 과다·결핍 증후군의 가장 흔한 원인이고 외래에서 가장 흔히 만나게 되는 환자. 티야방 2교시 「성인에서 Pituitary hormone의 Hypersecretion 및 Deficiency syndrome을 유발하는 가장 흔한 원인」과 일치.',
 ['정답 – 과다분비뿐 아니라 결핍(종괴 효과로 정상 샘 압박)의 가장 흔한 원인도 선종.', '두개인두종은 안장 위 종괴로 기능저하를 흔히 일으키지만 가장 흔한 원인은 아님(p.18).', '뇌하수체염은 드문 원인(면역항암제 관련 등).', 'Sheehan 증후군은 분만 후 출혈로 인한 결핍 원인 중 하나일 뿐, 과다분비와 무관.', '라트케 낭종은 대개 무증상(p.18).'],
 '티야방 12/14 2교시 · ' + L8 + ' p.3 · ' + S12 + ' 약 33:32'),
('티야', 'tb-07-02', 'MEN1 환자에게서 뇌하수체 선종이 발견되었다. 교수님이 「환자의 죽고 사는 문제」, 즉 예후에 가장 중요하다며 병력 청취로 놓치지 말라고 한 동반 종양은?',
 ['췌장 신경내분비종양(pancreatic NET)', '뇌하수체 선종', '부신 선종(adrenal adenoma)', '피부 병변(skin lesions)', '부갑상선기능항진증(부갑상선 병변)'], 1,
 'MEN1에서 예후(생존)를 좌우하는 동반 종양은 췌장 신경내분비종양(pancreatic NET)이므로 병력 청취로 놓치지 말아야 한다. 강의록 p.4 Table 392-4: MEN1(MEN1 유전자, single gene) – hyperparathyroidism, pancreatic neuroendocrine tumors, foregut carcinoids, adrenal adenomas, skin lesions, pituitary adenomas(40%); 빨간 글씨 「Hx 잘해서 감별!!」. STT 2교시 약 41:18: 병력을 꼼꼼히 하지 않고 뇌하수체 선종만 치료하면 「환자의 죽어 사는 문제」에 걸린 pancreatic NET을 놓쳐 예후가 나빠진다. 교수님(STT 4교시 약 00:16): 환자의 예후에 중요한 핵심을 환자로부터 놓쳐서는 안 된다. 티야방 2교시 정리는 ① hyperparathyroidism ② pancreatic NET 다음에 「→ 환자의 수명 결정」으로 묶었지만, STT·4교시 티야방 p.4는 pancreatic NET을 예후 인자로 말함.',
 ['정답 – 예후(생존)를 좌우하는 것은 pancreatic NET.', '뇌하수체 선종은 MEN1의 약 40%에 생기지만 교수님이 예후 인자로 든 것은 아님.', '부신 선종은 MEN1 구성 요소일 뿐 예후 인자로 언급되지 않음.', '피부 병변은 진단 단서일 뿐 예후와 무관.', '부갑상선기능항진증은 MEN1의 흔한 구성 요소지만 수업에서 예후 인자로 든 것은 pancreatic NET.'],
 '티야방 12/14 4교시 p.4 · 2교시 MEN1 · ' + L8 + ' p.4 · ' + S12 + ' 약 41:18 · ' + S14 + ' 약 00:16–01:09'),
('티야', 'tb-07-03', '뇌하수체 거대선종이 있는 여성이 재발성 소화성 궤양으로 계속 PPI를 복용해 왔고 췌장에 종괴가 있다. 교수님이 수업 끝 질문으로 물은, 먼저 생각해야 할 질환은?',
 ['Zollinger-Ellison 증후군 – gastrin 분비 신경내분비종양', '인슐린종 – 인슐린 과다로 인한 저혈당', 'VIP종 – 수양성 설사·저칼륨혈증', '글루카곤종 – 이동성 괴사 홍반·고혈당', 'Helicobacter pylori 단순 궤양의 재발'], 1,
 '뇌하수체 선종 + 췌장 종괴 + PPI로도 반복되는 소화성 궤양이면 gastrin 분비 NET에 의한 Zollinger-Ellison 증후군(MEN1)을 먼저 생각한다. 강의록 p.5 MEN1 증례(뇌하수체 종괴·췌장 종양, 필기 「Hx. recurrent ulcer → PPI」)와 메모: Zollinger–Ellison syndrome – 원인 gastrinoma, gastrin↑ → 위산 분비↑↑ → 반복적인 소화성 궤양, 일반 치료에도 잘 낫지 않는 궤양, 주로 십이지장·췌장, MEN1과 연관(「반복적으로 재발하는 소화성 궤양 + 설사 → Gastrinoma」). 교수님(STT 2교시 약 42:23–43:16): 병력을 보니 궤양이 재발해 PPI를 계속 먹었고 췌장에 종양이 있다 – 췌장 신경내분비종양 중 재발성 궤양을 일으키는 대표 질환이 무엇인지 다음 시간 시작할 때 묻겠다. 4교시 약 00:16에 답(받아쓰기상 「Blinter, Android Syndrome」 = Zollinger-Ellison) – gastrin이 아닌 다른 NET이라도 예후에 중요.',
 ['정답 – gastrin 과다 → 위산 과다 → 재발성 궤양(MEN1의 pancreatic NET).', '인슐린종도 췌장 NET지만 증상은 저혈당.', 'VIP종은 설사가 주 증상, 재발성 궤양의 전형 원인이 아님(수업 외 지식).', '글루카곤종은 피부 홍반·고혈당(수업 외 지식).', 'MEN1 맥락(뇌하수체 선종·췌장 종괴)에서 재발성 궤양은 단순 궤양으로 넘기지 말 것.'],
 '티야방 12/14 2교시 MEN1 · ' + L8 + ' p.5 · ' + S12 + ' 약 42:23–43:16 · ' + S14 + ' 약 00:16'),
('티야', 'tb-07-04', '안장 부위 종괴 환자의 시야검사에서 오른쪽 눈에만 시야 결손이 있고 왼쪽 눈은 정상이다. 강의록 p.12 기준 가장 의심되는 병변 위치는?',
 ['시신경교차 앞(prechiasmal) 시신경', '시신경교차(optic chiasm) 중앙', '시신경교차 뒤(postchiasmal) 시삭', '해면정맥동(cavernous sinus)', '뇌하수체 줄기(pituitary stalk)'], 1,
 '한쪽 눈에만 시야 결손이 있으면 시신경교차 앞(prechiasmal) 시신경 병변이다. 강의록 p.12 Ophthalmologic evaluation: optic chiasm 압박의 전형 – bitemporal hemianopia(superior bitemporal defect도 가능) / prechiasmal optic nerve lesion – monocular visual field defect / postchiasmal lesion – homonymous hemianopia / red color perception 감소는 시신경계 압박의 초기 소견. STT 4교시 약 05:22–06:18: 안과 시야검사 결과를 해부학으로 거꾸로 짚어, bitemporal hemianopsia면 「키아즘일 가능성이 높겠구나」 예측. 티야방 p.12 「시야검사 결과를 보고 역으로 병변의 해부학적 위치를 예측할 수 있어야」.',
 ['정답 – 한쪽 눈만의 결손 = 교차 전 시신경.', 'Chiasm 압박은 양이측 반맹(bitemporal hemianopia).', 'Chiasm 뒤 병변은 동측 반맹(homonymous hemianopia).', '해면정맥동 침범은 시야보다 CN III·IV·VI·V1·V2 장애(복시·안검하수).', '줄기 압박은 stalk section(PRL↑)으로 나타나며 시야 결손의 위치 진단과 무관.'],
 '티야방 12/14 4교시 p.12 · ' + L8 + ' p.12 · ' + S14 + ' 약 05:22–06:18'),
],
'q09_surg': [
('티야', 'tb-09-01', '22세 여성이 무월경·유즙분비로 왔다. 이종명 교수님 강의록 p.43 「Laboratory Evaluation」에서 프로락틴 분비 선종(prolactinoma)을 시사하는 혈청 프로락틴 기준으로 제시된 것은?',
 ['S-PRL >200 ng/mL(침습성은 >1,000 ng/mL)', 'S-PRL >20 ng/mL면 바로 prolactinoma로 확진', 'S-PRL >50 ng/mL면 침습성 거대선종', 'S-PRL 30–60 ng/mL면 반드시 수술', '혈청 PRL 수치는 진단에 쓰지 않는다'], 1,
 'Prolactinoma를 시사하는 혈청 프로락틴 기준은 >200 ng/mL이고, 침습성은 >1,000 ng/mL이다. 강의록 p.43 Prolactin-Producing Pituitary Adenomas: most common, about 30% / amenorrhea–galactorrhea syndrome, GnRH neuron 영향 – hypogonadism, estrogen deficiency·osteoporosis / Laboratory: S-PRL >200 ng/mL, invasive >1,000 ng/mL, stalk section effect·pseudoprolactinomas(감별). 박지현 교수님 08 강의록 p.22도 「200 μg/L 넘으면 대부분 prolactinoma(예외 있음)」(4교시 STT 약 27:26). STT 6교시 약 37:17: 프로락틴이 30–60 정도로 애매한 경우를 언급 – 티야방 「50–60 정도이고 증상도 애매모호하면 그냥 관찰」(받아쓰기가 흐려 「관찰」 문장은 그대로 확인 안 됨). 200이라는 숫자는 STT가 아니라 강의록 p.43 기준.',
 ['정답 – p.43: >200 ng/mL, 침습성 >1,000 ng/mL.', '정상 상한을 조금 넘는 정도로는 확진 못 함 – 임신·약물·stalk section 등 다른 원인부터(p.43 pseudoprolactinoma).', '>1,000 ng/mL가 침습성 기준.', '경미한 상승(30–60)은 애매한 경우로 약물·관찰 쪽 – 수술 필수 아님.', '혈청 PRL이 진단의 핵심 검사.'],
 '티야방 12/14 6교시 p.43 · ' + L10 + ' p.43 · ' + S16 + ' 약 36:32–38:08'),
],
'q01_intro': [
('티야', 'tb-01-01', '강의록 p.3 그림(Hypothalamic–Pituitary Hormonal Axes)에서 뇌하수체 호르몬 – 표적 기관 – 표적 호르몬(작용)의 짝으로 옳은 것은?',
 ['GH – 간 – IGF-1(선형·기관 성장)', 'ACTH – 갑상선 – T4/T3(열 생성·대사)', 'TSH – 부신 – cortisol(세포 항상성)', 'PRL – 고환 – testosterone(정자 형성)', 'LH/FSH – 간 – IGF-1(선형 성장)'], 1,
 'GH는 간에 작용해 IGF-1을 만들게 하여 선형·기관 성장을 일으킨다. 강의록 p.3 그림: 시상하부 TRH·CRH·GnRH·GHRH(+)와 SRIF·dopamine(−) → 뇌하수체 ACTH→부신 cortisol(세포 항상성), TSH→갑상선 T4/T3(열 생성·대사), LH/FSH→고환 testosterone·난소 estradiol/progesterone/inhibin, PRL→유방(수유), GH→간 IGF-1·연골세포(선형·기관 성장); 표적 호르몬은 시상하부·뇌하수체에 음성 되먹임(−). 티야방 p.3: 「neuroendocrine regulation이 중요」, (−) 억제 경로도 알아야 함(작성자 메모 「그림의 기관 & 분비 호르몬은 기본적으로 알아야」는 교수님 직접 발언이 아님). STT 약 07:32–09:21 클래식 내분비샘·TSH 예, 약 13:08 그림의 플러스·마이너스.',
 ['정답 – GH는 간에서 IGF-1을 만들게 해 선형·기관 성장.', 'ACTH의 표적은 부신(cortisol). T4/T3는 TSH→갑상선.', 'TSH의 표적은 갑상선(T4/T3). cortisol은 ACTH→부신.', 'PRL의 표적은 유방(수유). testosterone은 LH/FSH→고환.', 'LH/FSH의 표적은 성선. IGF-1은 GH→간.'],
 '티야방 12/11 1교시 p.3 · ' + L1 + ' p.3 그림 · ' + S1 + ' 약 07:32–13:08'),
('티야', 'tb-01-02', '강의록 p.9 「호르몬 과다의 원인」에 나온 primary hyperparathyroidism에서, 내분비학의 「primary(원발성)」가 뜻하는 것으로 옳은 것은?',
 ['병변이 그 호르몬을 만드는 내분비샘(부갑상선) 자체에 있어 PTH가 과다 분비된다', '뇌하수체의 자극 호르몬이 늘어 부갑상선이 이차적으로 자극된다', '시상하부 이상으로 상위 조절 호르몬이 늘어 부갑상선이 커진다', '처음 진단된 상태라는 뜻이며 병변의 위치와는 관계없다', '다른 장기의 질환에 대한 반응으로 PTH가 늘어난 상태다'], 1,
 '내분비학에서 primary(원발성)는 병변이 그 호르몬을 만드는 샘 자체에 있다는 뜻으로, primary hyperparathyroidism은 부갑상선 자체 병변으로 PTH가 과다 분비되는 것이다. 강의록 p.9 「호르몬 과다의 원인」 primary hyperparathyroidism. STT 약 34:28: primary·secondary·tertiary의 뜻을 수업 끝나고 찾아보라고 함(3교시 약 12:53에서 다시 언급 – GnRH 수용체 변이는 뇌하수체 수준이라 secondary). 원발성 = 샘 자체의 결함(티야방 p.9 「문제가 생긴 기관 자체의 결함」), 그 위 뇌하수체 이상 = 이차성, 시상하부 = 삼차성. 티야방 정리본은 「말초 장기 또는 뇌하수체 자체」라고 썼지만, 뇌하수체가 자기 호르몬을 과다 분비하는 경우(예: ACTH 분비 선종 – Cushing disease, 강의록 p.9)는 표적샘(부신) 기준으로 이차성이라 부르므로 어느 호르몬·샘을 기준으로 하는지 함께 볼 것.',
 ['정답 – 샘 자체 병변(p.9 primary hyperparathyroidism).', '뇌하수체 자극 호르몬 증가로 표적샘이 자극되는 건 이차성 개념.', '시상하부 수준 이상은 삼차성(tertiary).', 'primary는 「처음」이 아니라 병변 위치(샘 자체)를 뜻함.', '다른 질환에 대한 반응성 증가는 원발성이 아님(수업 범위 밖 일반 지식 – 이차성 부갑상선기능항진증).'],
 '티야방 12/11 1교시 p.9 · ' + L1 + ' p.9 · ' + S1 + ' 약 34:28 · ' + S3 + ' 약 12:53'),
('티야', 'tb-01-03', '강의록 p.16 Adrenal axis 예처럼 ACTH와 cortisol을 함께 측정했더니 cortisol이 낮고 ACTH도 낮았다. 가장 적절한 해석은?',
 ['이차성(뇌하수체) 부신기능저하 – ACTH 부족으로 cortisol도 감소', '원발성 부신기능저하 – 부신 자체가 cortisol을 못 만든 상태', 'ACTH 비의존성 Cushing 증후군 – 부신의 자율 분비', '정상 – 둘 다 낮으면 되먹임 축이 균형을 이룬 것', 'Cortisol 저항성 – 수용체 변이로 cortisol 작용 저하'], 1,
 'Cortisol과 ACTH가 모두 낮으면 ACTH 부족에 의한 이차성(뇌하수체) 부신기능저하다. 강의록 p.16: 「Adrenal axis – ACTH and cortisol measurements help distinguish different causes of adrenal dysfunction」(구체적 화살표는 강의록에 없음). 티야방 p.12–17 정리본 「Primary: cortisol↓, ACTH↑↑ / Secondary: cortisol↓, ACTH↓」. 3교시 STT 약 27:06–29:02 문답: secondary는 「둘이 다 떨어지고」, primary는 cortisol↓에 ACTH가 크게 올라 색소침착. 1교시 STT 약 43:08 cortisol·ACTH 축 검사 언급.',
 ['정답 – 상위(ACTH) 부족 → 표적(cortisol)도 감소.', '원발성은 cortisol↓인데 ACTH↑(되먹임 억제가 풀림).', 'Cushing은 cortisol↑.', '표적 호르몬이 낮으면 정상 축에서는 ACTH가 올라가야 함 – 같이 낮은 건 정상이 아님.', '저항성이면 cortisol·ACTH가 오히려 높게 나옴.'],
 '티야방 12/11 1교시 p.12–17 · ' + L1 + ' p.16 · ' + S1 + ' 약 43:08 · ' + S3 + ' 약 27:06–29:02'),
],
'q03_mech': [
('티야', 'tb-03-01', '강의록 Table 389-1에서 Gsα(adenylate cyclase)에 연결되어 cAMP 생성을 자극하고 PKA를 활성화하는 수용체의 리간드로 묶인 것은?',
 ['LH, FSH, TSH, β-adrenergic', 'Somatostatin, α-adrenergic', 'TRH, GnRH', 'Insulin, IGF-I', 'GH, PRL'], 1,
 'Gsα(adenylate cyclase) → cAMP↑ → PKA 경로를 쓰는 수용체의 리간드는 LH·FSH·TSH·β-adrenergic이다. 강의록 p.6 Table 389-1: LH·FSH·TSH·β-adrenergic → Gsα·adenylate cyclase → cAMP·PKA / somatostatin·α-adrenergic → Giα(cAMP 억제) / TRH·GnRH → Gq·G11(PLC·DAG·IP3·PKC) / insulin·IGF-I → receptor tyrosine kinase / GH·PRL → cytokine receptor–linked kinase(JAK·STAT). 티야방 9p 「Gs: cAMP 활성 (LH.FSH.TSH)」와 일치.',
 ['정답 – Gs → cAMP↑ → PKA.', 'Giα – cAMP 생성 억제.', 'Gq/G11 – PLC 경로.', 'RTK(tyrosine kinase).', 'Cytokine receptor–linked kinase(JAK/STAT).'],
 '티야방 12/11 3교시 p.9 · ' + L3 + ' p.6·9 · ' + S3 + ' 약 10:58–12:00'),
('티야', 'tb-03-02', 'TRH·GnRH 수용체가 연결된 G 단백질과 신호 경로로 강의록 Table 389-1과 맞는 것은?',
 ['Gq/G11 – phospholipase C → DAG·IP3, protein kinase C', 'Gsα – adenylate cyclase → cAMP↑, protein kinase A', 'Giα – cAMP 생성 억제, K⁺·Ca²⁺ 채널 활성', 'Tyrosine kinase – IRS → PI3K·AKT, MAP kinase', 'JAK – STAT, MAP kinase, IRS-1'], 1,
 'TRH·GnRH 수용체는 Gq/G11에 연결되어 phospholipase C → DAG·IP3 → protein kinase C 경로를 쓴다. 강의록 p.6 Table 389-1: TRH·GnRH → Gq·G11 → phospholipase C, diacylglycerol, IP3, protein kinase C, voltage-dependent Ca²⁺ channels(p.7: Gq → PLC → IP3/DAG → Ca²⁺·PKC). ⚠ 티야방 9p 정리본은 「Gq: Ca 채널 활성 (TRH. GnRH)」으로 적었지만, 강의록 기준 핵심은 PLC → IP3·DAG → PKC(Ca²⁺ 상승은 그 결과)이고, 표에서 effector가 「Ca²⁺ channels」인 줄은 glucagon·PTH·PTHrP·ACTH·MSH·GHRH·CRH라 헷갈리지 말 것.',
 ['정답 – Gq/G11 → PLC → DAG·IP3 → PKC.', 'Gs – LH·FSH·TSH·β-adrenergic.', 'Gi – somatostatin·α-adrenergic.', 'RTK – insulin·IGF-I.', 'Cytokine receptor–linked kinase – GH·PRL.'],
 '티야방 12/11 3교시 p.9 · ' + L3 + ' p.6–7 · ' + S3 + ' 약 10:58–12:00'),
('티야', 'tb-03-03', '부신 선종이 cortisol을 자율적으로 과다 분비하는 Cushing 증후군 환자의 ACTH·cortisol 소견과 그 이유로 옳은 것은?',
 ['Cortisol↑·ACTH↓ – 음성 되먹임으로 ACTH 억제', 'Cortisol↑·ACTH↑ – 선종이 ACTH도 함께 분비', 'Cortisol↓·ACTH↑ – 부신이 cortisol을 못 만듦', 'Cortisol↑·ACTH 정상 – 선종은 되먹임과 무관', 'Cortisol↓·ACTH↓ – 뇌하수체 기능 저하'], 1,
 '부신 선종의 자율적 cortisol 과다는 음성 되먹임으로 CRH·ACTH를 억제해 cortisol↑·ACTH↓가 된다. 강의록 p.20: 음성 피드백 – 표적 호르몬이 상위 호르몬 분비 억제, 예: 코르티솔 → CRH/ACTH 억제. 그래서 부신 자체의 자율 분비(ACTH 비의존성)는 cortisol↑·ACTH↓, ACTH 분비 뇌하수체 선종(Cushing disease, 1교시 강의록 p.9)·이소성 ACTH(ACTH 의존성)는 ACTH↑·cortisol↑. 티야방 20p 「교수님: cortisol과 ACTH 농도로 쿠싱증후군 원인을 감별할 수 있다」 – STT 약 41:12–41:43에 Cushing 소견(striae·proximal muscle)과 suppression·negative feedback 설명은 있으나 받아쓰기가 흐려 감별 문장 그대로는 확인 안 됨. 정리본의 「(원래 밤에 감소해야 하나) 밤에 최고치」는 강의록 p.21 「야간 감소 소실 → midnight cortisol 증가」가 정확한 표현(밤에 「최고」가 되는 것은 아님).',
 ['정답 – 자율 분비 cortisol이 CRH·ACTH를 억제.', '부신 선종은 ACTH를 만들지 않음 – ACTH↑·cortisol↑은 ACTH 의존성(뇌하수체 선종·이소성).', '원발성 부신기능저하 소견.', '되먹임은 작동해 ACTH가 억제됨.', '이차성 부신기능저하 소견.'],
 '티야방 12/11 3교시 p.20 · ' + L3 + ' p.20–21 · ' + L1 + ' p.9 · ' + S3 + ' 약 40:39–41:43'),
],
'q04_reg': [
('티야', 'tb-04-01', '기저 호르몬 검사에 더해 동적 내분비검사(dynamic endocrine testing)를 하는 이유로 강의록 p.14에 제시된 원리는?',
 ['기저 수치가 정상 범위와 겹칠 수 있어 자극·억제에 대한 축의 반응을 본다', '기저 호르몬은 측정할 수 없어 동적 검사만으로 진단한다', '동적 검사는 되먹임과 무관하게 합성 속도만 측정한다', '모든 내분비 환자에서 기저 검사보다 먼저 시행해야 한다', '호르몬 결합단백의 농도를 평가하기 위한 검사다'], 1,
 '기저 호르몬 수치는 정상 범위와 겹칠 수 있어, 동적 검사로 자극·억제에 대한 축의 기능적 반응을 본다. 강의록 p.14 Principles of Dynamic Endocrine Testing: basal hormone levels may overlap with the normal range / endocrine axes are regulated by feedback / dynamic testing evaluates the functional response of an endocrine axis; 두 종류 – suppression tests(hormone excess 의심), stimulation tests(hormone deficiency·impaired reserve 의심). p.16: 기저 측정·해석 뒤 필요할 때(when indicated). 티야방 14–15p: 기초 수치가 정상 범위와 겹칠 수 있어 기능적 반응·예비력을 직접 확인 – 과다는 「억제가 안 되네?」, 결핍은 「자극을 줘도 잘 안 나오네?」로 접근.',
 ['정답 – 기저 수치가 정상과 겹쳐 축의 반응(자극·억제)을 봄.', '기저 측정이 먼저이고 동적 검사는 보완.', '되먹임으로 조절되는 축의 반응을 보는 검사.', '「when indicated」 – 필요할 때만.', '결합단백은 총·유리 호르몬 해석 문제(p.3·10)이지 동적 검사의 목적이 아님.'],
 '티야방 12/11 4교시 p.14–15 · ' + L4 + ' p.14·16 · ' + S4 + ' 약 39:19–40:18'),
],
# 12/15 4교시 윤현조 – 티야방 17(수업 화면) = 강의록 p.10 림프절 level: level 6(central)은 s14-10이 묻고, lateral 중 level 3은 카드가 없어 추가
'q14_tnod': [
('티야', 'tb-14-01', '갑상선암의 측경부(lateral neck) 림프절 전이에서 가장 흔한 level과, 교수님이 든 그 이유는?',
 ['Level III – 상극(upper pole) 종양이 측경부로 잘 전이', 'Level I – 갑상선 바로 위 턱밑에 붙어 있음', 'Level V – 후삼각(posterior triangle)이 가장 넓음', 'Level VII – 흉골 뒤로 바로 흘러내림', 'Level II – 측경부에서 가장 아래쪽에 있음'], 1,
 '측경부 림프절 중 갑상선암이 가장 잘 전이하는 곳은 level III이다(중앙경부 전체로는 level VI가 최다). 강의록 p.10 경부 림프절 level 그림: level I 턱밑, II–IV는 흉쇄유돌근 앞뒤 경계 사이를 설골·윤상연골로 나눔, V 후삼각, VI 갑상선 주변(central), VII 흉골 뒤쪽. 교수님(STT 12/15 4교시 약 15:16): 중앙은 level 6가 가장 많고, 측경부 중에서는 level 3가 전이를 가장 잘한다 – 종양이 upper pole 쪽에 있을 때 측경부로 잘 가기 때문; 측경부 전이가 있으면 요즘은 그 구역만 떼는 selective dissection이라 구역을 아는 게 굉장히 중요하다. 티야방 17(수업 화면) 「lateral에서는 level 3 전이가 흔하다, upper pole에 있을 때 전이를 더 잘 하기 때문」.',
 ['정답 – 측경부 최다는 level III(상극 종양, STT 15:16).', 'Level I 전이는 혀·구강·인두 원발을 찾음(STT 14:23).', 'Level V는 후삼각 – 측경부 최다가 아님.', 'Level VII은 흉골 뒤쪽 – 측경부가 아님.', 'Level II는 설골 위쪽 구획(가장 아래쪽은 IV).'],
 '티야방 12/15 4교시 17(수업 화면) · 강의록 「14, 15, 20. 갑상선종양, 갑상선 및 부갑상선질환의 외과적치료_윤현조」 p.10 · STT 12/15 4교시(윤현조) 약 12:43–16:10'),
],
'q23_osteo': [
('티야', 'tb-23-01', '골다공증성 골절 위험인자(강의록 p.4 Table 423-1) 가운데, 교수님이 골다공증 총정리에서 「먼저 교정해 줘야 한다」고 한 교정 가능한(potentially modifiable) 인자는?',
 ['현재 흡연', '성인기 골절 병력', '직계가족의 골절력', '고령', '여성'], 1,
 '현재 흡연은 교정 가능한(potentially modifiable) 위험인자다. 강의록 p.4 Table 423-1 Risk Factors for Osteoporosis Fracture: Nonmodifiable – personal history of fracture as an adult, history of fracture in first-degree relative, female gender, advanced age, white race, dementia / Potentially modifiable – current cigarette smoking, estrogen deficiency(45세 미만 조기 폐경·양측 난소절제, 1년 넘는 폐경 전 무월경), 낮은 칼슘·비타민 D 섭취, alcoholism, 교정해도 남는 시력 저하, recurrent falls, inadequate physical activity, poor health/frailty. 교수님(12/18 3교시 STT 약 17:40 총정리): modifiable한 것부터 교정하고, 두 약 계열(흡수억제제·골형성 촉진제)과 순서, GIO를 정리. 티야방 「골다공증 마무리 티야 – 반드시 modifiable 인자는 미리 교정(p.4 내용)」.',
 ['정답 – p.4 표의 potentially modifiable(흡연·에스트로겐 결핍·칼슘·비타민 D 부족·음주·시력·낙상·활동 부족·쇠약).', '성인기 골절 병력은 nonmodifiable(바꿀 수 없는 과거력).', '직계가족 골절력은 nonmodifiable.', '고령은 nonmodifiable.', '여성은 nonmodifiable.'],
 '티야방 12/18 3교시 「골다공증 마무리 티야」 p.4 · 강의록 「24. 골다공증」 p.4 Table 423-1 · STT 12/18 3교시(박지현) 약 17:40'),
('티야', 'tb-23-02', '교수님이 골다공증 총정리에서 두 계열(흡수억제제 · 골형성 촉진제)로 나눈 치료제 가운데 골형성 촉진제(anabolic agent)에 해당하는 것은?',
 ['Teriparatide', 'Denosumab', 'Alendronate', 'Raloxifene', 'Calcitonin'], 1,
 'Teriparatide(PTH 1-34)는 골형성 촉진제(anabolic agent)다. 강의록 p.24 「(6) Parathyroid hormone – anabolic agent」: 간헐 피하주사로 조골세포를 직접 자극해 형성 > 흡수, 최대 2년. p.24 abaloparatide(PTHrP 유사체)와 p.26 romosozumab(sclerostin 항체, 골형성↑·골흡수↓)도 골형성 쪽이며, p.28 초고위험군은 anabolic(teriparatide·romosozumab) 먼저 → 흡수억제제 순서. 에스트로겐·raloxifene·비스포스포네이트·칼시토닌·denosumab은 흡수억제제(antiresorptive). 교수님(12/18 3교시 STT 약 17:40 총정리): 두 약 계열과 순서. 티야방 「골다공증 약물: antiresorptive & anabolic」 · 「high risk 환자 약물 순서 anabolic → antiresorptive」.',
 ['정답 – PTH 제제, 간헐 투여로 형성 > 흡수(p.24).', 'Denosumab은 RANKL 항체 – 흡수억제제(p.23).', 'Alendronate는 비스포스포네이트 – 흡수억제제(p.20).', 'Raloxifene은 SERM – 흡수억제제(p.19).', 'Calcitonin은 파골세포 억제 – 흡수억제제, 거의 안 씀(p.23).'],
 '티야방 12/18 3교시 「골다공증 마무리 티야」 · 강의록 「24. 골다공증」 p.24·26·28 · STT 12/18 3교시(박지현) 약 17:40'),
],
}
