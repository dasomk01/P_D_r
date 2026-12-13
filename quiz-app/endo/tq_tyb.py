# 티야방(동기들이 같이 쓰는 「수업 중 강조」 정리 문서) 12/11 항목 중 기존 티야·탈야가 직접 묻지 않던 포인트로 만든 티야.
# build_endo.py 가 TQ 를 모아 해당 수업 모듈 뒤에 붙인다(근거가 「티야방」으로 시작 → 자동 티야). 정답은 1번 자리(빌드가 섞음).
# 내용은 강의록·STT 로 다시 확인 – 티야방 정리본이 강의록과 다르면 강의록·STT 기준, 차이는 해설에 적음.
L1 = '강의록 「01. 내분비대사학 소개_박지현」'
S1 = 'STT 12/11 1교시(박지현)'
L3 = '강의록 「03. 호르몬의 구조와 작용기전_박지현 2」'
S3 = 'STT 12/11 3교시(박지현)'
L4 = '강의록 「04. 호르몬의 분비조절, 과다증과 결핍증 진단」'
S4 = 'STT 12/11 4교시(이경애)'
TQ = {
'q01_intro': [
('티야', 'tb-01-01', '강의록 p.3 그림(Hypothalamic–Pituitary Hormonal Axes)에서 뇌하수체 호르몬 – 표적 기관 – 표적 호르몬(작용)의 짝으로 옳은 것은?',
 ['GH – 간 – IGF-1(선형·기관 성장)', 'ACTH – 갑상선 – T4/T3(열 생성·대사)', 'TSH – 부신 – cortisol(세포 항상성)', 'PRL – 고환 – testosterone(정자 형성)', 'LH/FSH – 간 – IGF-1(선형 성장)'], 1,
 '강의록 p.3 그림: 시상하부 TRH·CRH·GnRH·GHRH(+)와 SRIF·dopamine(−) → 뇌하수체 ACTH→부신 cortisol(세포 항상성), TSH→갑상선 T4/T3(열 생성·대사), LH/FSH→고환 testosterone·난소 estradiol/progesterone/inhibin, PRL→유방(수유), GH→간 IGF-1·연골세포(선형·기관 성장). 표적 호르몬은 시상하부·뇌하수체에 음성 되먹임(−). '
 '티야방 p.3: 「neuroendocrine regulation이 중요」, 「(−) 억제 경로도 알아야(자극만 떠올려 시험에서 자주 틀림)」 + 작성자 메모 「그림의 기관 & 분비 호르몬은 기본적으로 알아야 문제를 풀 수 있는 듯」(이 메모는 교수님 직접 발언이 아니라 작성자 의견). STT 약 07:32–09:21 클래식 내분비샘·TSH 예, 약 13:08 그림의 플러스·마이너스.',
 ['정답 – GH는 간에서 IGF-1을 만들게 해 선형·기관 성장.', 'ACTH의 표적은 부신(cortisol). T4/T3는 TSH→갑상선.', 'TSH의 표적은 갑상선(T4/T3). cortisol은 ACTH→부신.', 'PRL의 표적은 유방(수유). testosterone은 LH/FSH→고환.', 'LH/FSH의 표적은 성선. IGF-1은 GH→간.'],
 '티야방 12/11 1교시 p.3 · ' + L1 + ' p.3 그림 · ' + S1 + ' 약 07:32–13:08'),
('티야', 'tb-01-02', '강의록 p.9 「호르몬 과다의 원인」에 나온 primary hyperparathyroidism에서, 내분비학의 「primary(원발성)」가 뜻하는 것으로 옳은 것은?',
 ['병변이 그 호르몬을 만드는 내분비샘(부갑상선) 자체에 있어 PTH가 과다 분비된다', '뇌하수체의 자극 호르몬이 늘어 부갑상선이 이차적으로 자극된다', '시상하부 이상으로 상위 조절 호르몬이 늘어 부갑상선이 커진다', '처음 진단된 상태라는 뜻이며 병변의 위치와는 관계없다', '다른 장기의 질환에 대한 반응으로 PTH가 늘어난 상태다'], 1,
 'STT 약 34:28 「primary hyper…라는 거 무슨 말인지 아세요? … primary, secondary, tertiary … primary는 뭐죠? 이건 여러분들 수업 끝나고 찾아보세요 … 내분비에서는」, 3교시 약 12:53 「아까 제가 프라이머리 세컨더리를 찾아보라고 그랬죠」 – GnRH 수용체 변이는 뇌하수체 수준이라 secondary. '
 '원발성 = 호르몬을 분비하는 샘 자체의 결함(티야방 p.9: 「문제가 생긴 기관 자체의 결함」), 그 위 뇌하수체 이상 = 이차성, 시상하부 = 삼차성. 티야방 정리본은 「말초 장기 또는 뇌하수체 자체」라고 썼는데, 뇌하수체가 자기 호르몬을 과다 분비하는 경우(예: ACTH 분비 선종 – Cushing disease, 강의록 p.9)는 그 축의 표적샘(부신) 기준으로는 이차성이라 부르므로 어느 호르몬·샘을 기준으로 하는지 함께 볼 것.',
 ['정답 – 샘 자체 병변(p.9 primary hyperparathyroidism).', '뇌하수체 자극 호르몬 증가로 표적샘이 자극되는 건 이차성 개념.', '시상하부 수준 이상은 삼차성(tertiary).', 'primary는 「처음」이 아니라 병변 위치(샘 자체)를 뜻함.', '다른 질환에 대한 반응성 증가는 원발성이 아님(수업 범위 밖 일반 지식 – 이차성 부갑상선기능항진증).'],
 '티야방 12/11 1교시 p.9 · ' + L1 + ' p.9 · ' + S1 + ' 약 34:28 · ' + S3 + ' 약 12:53'),
('티야', 'tb-01-03', '강의록 p.16 Adrenal axis 예처럼 ACTH와 cortisol을 함께 측정했더니 cortisol이 낮고 ACTH도 낮았다. 가장 적절한 해석은?',
 ['이차성(뇌하수체) 부신기능저하 – ACTH 부족으로 cortisol도 감소', '원발성 부신기능저하 – 부신 자체가 cortisol을 못 만든 상태', 'ACTH 비의존성 Cushing 증후군 – 부신의 자율 분비', '정상 – 둘 다 낮으면 되먹임 축이 균형을 이룬 것', 'Cortisol 저항성 – 수용체 변이로 cortisol 작용 저하'], 1,
 '강의록 p.16: 「Adrenal axis – ACTH and cortisol measurements help distinguish different causes of adrenal dysfunction」(구체적 화살표는 강의록에 없음). 티야방 p.12–17 정리본 「Primary: cortisol↓, ACTH↑↑ / Secondary: cortisol↓, ACTH↓」·「adrenal axis 강조 설명 – 뇌하수체 ACTH 자극으로 부신 cortisol, 피드백 경로 반영해 해석」. '
 '같은 내용을 3교시 수업 문답에서 직접 물음(STT 약 27:06–29:02: secondary는 「둘이 다 떨어지고」, primary는 cortisol↓·ACTH 「무지막지하게」↑ → 색소침착). 1교시 STT 약 43:08 cortisol·ACTH 축 검사 언급.',
 ['정답 – 상위(ACTH) 부족 → 표적(cortisol)도 감소.', '원발성은 cortisol↓인데 ACTH↑(되먹임 억제가 풀림).', 'Cushing은 cortisol↑.', '표적 호르몬이 낮으면 정상 축에서는 ACTH가 올라가야 함 – 같이 낮은 건 정상이 아님.', '저항성이면 cortisol·ACTH가 오히려 높게 나옴.'],
 '티야방 12/11 1교시 p.12–17 · ' + L1 + ' p.16 · ' + S1 + ' 약 43:08 · ' + S3 + ' 약 27:06–29:02'),
],
'q03_mech': [
('티야', 'tb-03-01', '강의록 Table 389-1에서 Gsα(adenylate cyclase)에 연결되어 cAMP 생성을 자극하고 PKA를 활성화하는 수용체의 리간드로 묶인 것은?',
 ['LH, FSH, TSH, β-adrenergic', 'Somatostatin, α-adrenergic', 'TRH, GnRH', 'Insulin, IGF-I', 'GH, PRL'], 1,
 '강의록 p.6 Table 389-1: LH·FSH·TSH·β-adrenergic → Gsα·adenylate cyclase → cAMP·PKA / somatostatin·α-adrenergic → Giα(cAMP 억제) / TRH·GnRH → Gq·G11(PLC·DAG·IP3·PKC) / insulin·IGF-I → receptor tyrosine kinase / GH·PRL → cytokine receptor–linked kinase(JAK·STAT). 티야방 9p 「Gs: cAMP 활성 (LH.FSH.TSH)」와 일치.',
 ['정답 – Gs → cAMP↑ → PKA.', 'Giα – cAMP 생성 억제.', 'Gq/G11 – PLC 경로.', 'RTK(tyrosine kinase).', 'Cytokine receptor–linked kinase(JAK/STAT).'],
 '티야방 12/11 3교시 p.9 · ' + L3 + ' p.6·9 · ' + S3 + ' 약 10:58–12:00'),
('티야', 'tb-03-02', 'TRH·GnRH 수용체가 연결된 G 단백질과 신호 경로로 강의록 Table 389-1과 맞는 것은?',
 ['Gq/G11 – phospholipase C → DAG·IP3, protein kinase C', 'Gsα – adenylate cyclase → cAMP↑, protein kinase A', 'Giα – cAMP 생성 억제, K⁺·Ca²⁺ 채널 활성', 'Tyrosine kinase – IRS → PI3K·AKT, MAP kinase', 'JAK – STAT, MAP kinase, IRS-1'], 1,
 '강의록 p.6 Table 389-1: TRH·GnRH → Gq·G11 → phospholipase C, diacylglycerol, IP3, protein kinase C, voltage-dependent Ca²⁺ channels(p.7: Gq → PLC → IP3/DAG → Ca²⁺·PKC). '
 '⚠ 티야방 9p 정리본은 「Gq: Ca 채널 활성 (TRH. GnRH)」으로 적었는데, 강의록 기준 핵심은 PLC → IP3·DAG → PKC(Ca²⁺ 상승은 그 결과)이고, 표에서 effector가 「Ca²⁺ channels」인 줄은 glucagon·PTH·PTHrP·ACTH·MSH·GHRH·CRH라 헷갈리지 않게.',
 ['정답 – Gq/G11 → PLC → DAG·IP3 → PKC.', 'Gs – LH·FSH·TSH·β-adrenergic.', 'Gi – somatostatin·α-adrenergic.', 'RTK – insulin·IGF-I.', 'Cytokine receptor–linked kinase – GH·PRL.'],
 '티야방 12/11 3교시 p.9 · ' + L3 + ' p.6–7 · ' + S3 + ' 약 10:58–12:00'),
('티야', 'tb-03-03', '부신 선종이 cortisol을 자율적으로 과다 분비하는 Cushing 증후군 환자의 ACTH·cortisol 소견과 그 이유로 옳은 것은?',
 ['Cortisol↑·ACTH↓ – 음성 되먹임으로 ACTH 억제', 'Cortisol↑·ACTH↑ – 선종이 ACTH도 함께 분비', 'Cortisol↓·ACTH↑ – 부신이 cortisol을 못 만듦', 'Cortisol↑·ACTH 정상 – 선종은 되먹임과 무관', 'Cortisol↓·ACTH↓ – 뇌하수체 기능 저하'], 1,
 '강의록 p.20: 음성 피드백 – 표적 호르몬이 시상하부-뇌하수체 축의 상위 호르몬 분비 억제, 예: 코르티솔 → CRH/ACTH 억제. 그래서 부신 자체의 자율 분비(ACTH 비의존성)는 cortisol↑·ACTH↓, ACTH 분비 뇌하수체 선종(Cushing disease, 1교시 강의록 p.9)·이소성 ACTH(ACTH 의존성)는 ACTH↑·cortisol↑. '
 '티야방 20p 「교수님: cortisol과 ACTH 농도로 쿠싱증후군 원인을 감별할 수 있다」 – STT 약 41:12–41:43에 Cushing 소견(striae·proximal muscle)과 suppression·negative feedback 설명은 있으나 받아쓰기가 흐려 감별 문장 그대로는 확인 안 됨. '
 '정리본의 「(원래 밤에 감소해야 하나) 밤에 최고치」는 강의록 p.21 「야간 감소 소실 → midnight cortisol 증가」가 정확한 표현(밤에 「최고」가 되는 것은 아님).',
 ['정답 – 자율 분비 cortisol이 CRH·ACTH를 억제.', '부신 선종은 ACTH를 만들지 않음 – ACTH↑·cortisol↑은 ACTH 의존성(뇌하수체 선종·이소성).', '원발성 부신기능저하 소견.', '되먹임은 작동해 ACTH가 억제됨.', '이차성 부신기능저하 소견.'],
 '티야방 12/11 3교시 p.20 · ' + L3 + ' p.20–21 · ' + L1 + ' p.9 · ' + S3 + ' 약 40:39–41:43'),
],
'q04_reg': [
('티야', 'tb-04-01', '기저 호르몬 검사에 더해 동적 내분비검사(dynamic endocrine testing)를 하는 이유로 강의록 p.14에 제시된 원리는?',
 ['기저 수치가 정상 범위와 겹칠 수 있어 자극·억제에 대한 축의 반응을 본다', '기저 호르몬은 측정할 수 없어 동적 검사만으로 진단한다', '동적 검사는 되먹임과 무관하게 합성 속도만 측정한다', '모든 내분비 환자에서 기저 검사보다 먼저 시행해야 한다', '호르몬 결합단백의 농도를 평가하기 위한 검사다'], 1,
 '강의록 p.14 Principles of Dynamic Endocrine Testing: basal hormone levels may overlap with the normal range / endocrine axes are regulated by feedback / dynamic testing evaluates the functional response of an endocrine axis. 두 종류 – suppression tests(hormone excess 의심), stimulation tests(hormone deficiency·impaired reserve 의심). p.16: 기저 측정·해석 뒤 필요할 때(when indicated). '
 '티야방 14–15p: 「Q. 왜 동적 검사를 할까? 기초 호르몬 수치는 정상 범위와 겹칠 수 있기 때문에 … 기능적 반응·예비력을 직접 확인」, 과다는 「억제가 안 되네?」, 결핍은 「자극을 줘도 잘 안 나오네?」로 접근.',
 ['정답.', '기저 측정이 먼저이고 동적 검사는 보완.', '되먹임으로 조절되는 축의 반응을 보는 검사.', '「when indicated」 – 필요할 때만.', '결합단백은 총·유리 호르몬 해석 문제(p.3·10)이지 동적 검사의 목적이 아님.'],
 '티야방 12/11 4교시 p.14–15 · ' + L4 + ' p.14·16 · ' + S4 + ' 약 39:19–40:18'),
],
}
