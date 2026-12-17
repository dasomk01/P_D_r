# 야마 선지별 해설 · 칼슘결핍 및 기타(y_hypoca). 태그 c=올해 12/17 3교시 박지현 수업(23번 강의록·STT)에 있음 / w=학습지에만 / k=수업 외 지식
# 강의록 = 「23. 칼슘결핍 및 기타질환_박지현」, STT = 12/17 3교시
c,w,k='c','w','k'
_IVCA=('칼슘 정맥투여 – 증상성 급성 저칼슘혈증의 첫 치료(강의록 p.11, STT 27:19)',c)
_PTHX=('PTH 투여 – 아직 표준 대체 치료 아님(강의록 p.12, STT 30:20)',c)
_THZ=('Thiazide – 고칼슘뇨 조절용(염분 제한과 함께), 급성 치료 아님(강의록 p.12)',c)
_DXA=('DXA – 무증상 부갑상선기능항진증 추적 검사(23번 p.1)',c)
X={
('hypoca-acute',2025,'객53'):[('정답 – '+_IVCA[0],c),_PTHX,('Cholecalciferol – 만성 보충용이고, PTH가 없으면 1α 활성화도 떨어짐(강의록 p.12·20)',c),_THZ,('PTHrP – 고칼슘혈증 원인 물질, 치료제 아님(18번)',k)],
('hypoca-acute',2020,'객19'):[('정답 – 칼슘(+ 비타민 D)이 저칼슘혈증 치료의 기본(강의록 p.11–12)',c),_PTHX,('항경련제 – 오히려 비타민 D 대사를 바꿔 저칼슘 원인(강의록 p.5·15)',c),('당질코르티코이드 – 저칼슘혈증 치료 아님(18번 고칼슘혈증 치료 쪽)',k),('마그네슘 – 저마그네슘혈증이 동반될 때(강의록 p.11), 문제에 Mg 수치 없음',c)],
('hypoca-acute',2013,'객1'):[('수액·산소 – 저칼슘혈증의 원인 교정 아님',k),('갑상선호르몬 – 갑상선 대체는 따로, 손발 저림의 원인은 저칼슘',k),('포도당 – 저혈당 처치',k),('정답 – 목 수술 뒤 부갑상선 손상 → 칼슘 투여(강의록 p.4·11)',c),('스테로이드 – 저칼슘혈증 치료 아님',k)],
('hypoca-chronic',2022,'객18'):[('칼시토닌 – 칼슘을 낮추는 약(18번)',c),('학습지 정답 – 마그네슘은 저마그네슘혈증이 있을 때(강의록 p.11 분홍); 문제에 Mg 수치 없음',c),('Loop 이뇨제 – 칼슘 배설↑, 고칼슘혈증 치료(18번)',c),('칼슘 + 활성 비타민 D – 강의록 p.12·STT 28:12가 제시하는 만성 부갑상선기능저하 치료(학습지는 인이 높다고 배제)',c),('항경련제 – 비타민 D 대사를 방해(강의록 p.5)',c)],
('hypoca-chronic',2018,'객20'):[('칼슘 증량 – 이미 고칼슘뇨(370)라 악화',c),('Calcitriol 증량 – 고칼슘뇨 악화',c),('Citrate 변경 – 흡수 차이일 뿐 고칼슘뇨 해결 아님',k),('정답 – 염분 제한 + thiazide로 소변 칼슘 약 100 mg/d↓(강의록 p.12)',c),('Teriparatide – 부갑상선기능저하증엔 승인 안 됨(강의록 p.12)',c)],
('hypoca-sx',2023,'객10'):[('Trousseau 징후 – 저칼슘혈증 latent tetany(강의록 p.8)',c),('Chvostek 징후 – latent tetany(강의록 p.8)',c),('인 상승 – PTH가 없으면 인 배설↓(강의록 p.11)',c),('기저핵 석회화 – 만성 부갑상선기능저하(강의록 p.10)',c),('정답 – 고칼슘뇨는 HPT 소견, 저하증은 치료 중에만(강의록 p.12)',c)],
('hypoca-sx',2022,'객16'):[('Trousseau 징후 – latent tetany(강의록 p.8)',c),('경련 – severe hypocalcemia(강의록 p.8)',c),('후두연축 – severe hypocalcemia(강의록 p.8)',c),('정답 – 다뇨는 고칼슘혈증의 신 농축능 저하(18번 p.12)',c),('부정맥 – QT 연장(강의록 p.8)',c)],
('hypoca-sx',2019,'객21'):[('Latent tetany – Chvostek·Trousseau(강의록 p.8)',c),('정답 – 저칼슘혈증은 QT 「연장」(강의록 p.8)',c),('근육 연축 – carpopedal spasm(강의록 p.8)',c),('장 경련 – 신경근 흥분성 증가 소견(학습지)',w),('경련 – severe hypocalcemia(강의록 p.8)',c)],
('hypoca-sx',2012,'객52'):[('PTH 저하 – 수술 뒤 부갑상선기능저하(학습지: 맞는 선지, 원문 일부만 복원)',c),('QT 연장 – 맞음(강의록 p.8)',c),('기저핵 석회화 – 맞음(강의록 p.10)',c),('칼슘 + 비타민 D – 맞음(강의록 p.12)',c),('정답 – 소변 칼슘은 낮춰야 함, 혈청 칼슘 낮은 정상(강의록 p.12)',c)],
('hypoca-sx',2011,'객23'):[('기저핵 석회화 – 맞음(강의록 p.10)',c),('calcitriol + 칼슘 – 맞음(강의록 p.12)',c),('정답 – 목표는 낮은 정상치(강의록 p.12)',c),('Chvostek 징후 – 맞음(강의록 p.8)',c),('PTH 저하 – 맞음, 수술 뒤 부갑상선기능저하(강의록 p.4)',c)],
('hypoca-lab',2021,'객17'):[('칼슘 상승 – 저칼슘 증상과 반대',c),('칼슘 상승 – 반대',c),('칼슘 정상 – 증상과 맞지 않음',c),('Ca↓·P↑ – 부갑상선기능저하·PHP 양상(강의록 p.11)',c),('정답 – 비타민 D 결핍 = Ca↓·P↓(강의록 p.11)',c)],
('hypoca-lab',2018,'객14'):[('칼슘 상승 – 반대',c),('칼슘 상승 – 반대',c),('Ca↓·P↓ – 비타민 D 결핍 양상(강의록 p.11), 이 환자는 비타민 D 정상',c),('정답 – PTH 낮음 → Ca↓·P↑(강의록 p.11)',c)],
('hypoca-25d',2020,'객17'):[('칼시토닌 – 저칼슘 원인 감별 검사 아님(18번 p.4)',c),('정답 – Ca↓·P↓·PTH↑ → 25(OH)D(강의록 p.11·16)',c),('마그네슘 – PTH가 낮을 때 의심(강의록 p.4·11)',c),('소변 칼슘 – 원인 감별의 첫 검사 아님',k),('TRP – 인 대사 평가, 첫 검사 아님(18번 p.6)',k)],
('hypoca-25d',2017,'객33'):[('칼시토닌 – 감별 검사 아님(18번 p.4)',c),('정답 – PTH 높고 칼슘 낮으면 비타민 D부터(강의록 p.11·16)',c),('코르티솔 – 무관',k),('마그네슘 – PTH가 낮을 때(강의록 p.4)',c),('단백 전기영동 – 골수종 등 고칼슘혈증 감별',k)],
('hypoca-25d',2013,'객31'):[('정답 – 가장 특이한 선별검사(강의록 p.16 분홍)',c),('PTHrP – 고칼슘혈증 감별(18번)',c),('골밀도 – 원인 감별 검사 아님',k),('1,25(OH)₂D – 신부전·저항일 때만, often normal(강의록 p.11·16)',c),('칼시토닌 – 감별 검사 아님(18번 p.4)',c)],
('hypoca-25d',2012,'객51'):[('1,25(OH)₂D – not accurate, often normal(강의록 p.16)',c),('PTHrP – 고칼슘혈증 감별(18번)',c),('골밀도 – 원인 감별 아님',k),('정답 – 25(OH)D(강의록 p.16 분홍)',c),('칼시토닌 – 감별 검사 아님(18번 p.4)',c)],
('hypoca-vitd',2025,'객54'):[('간질환 – 25-hydroxylation 장애(강의록 p.15)',c),('Phenytoin – accelerated loss·target organ resistance(강의록 p.15)',c),('Rifampin – accelerated loss(강의록 p.15)',c),('정답 – PTH가 없으면 1α 자극이 없음(강의록 p.12·15)',c),('단장 증후군 – 흡수 장애(deficiency)(강의록 p.15)',c)],
('hypoca-vitd',2019,'객22'):[('Oncogenic osteomalacia – FGF23 과다 → 1α 장애(강의록 p.15)',c),('Nephrotic syndrome – accelerated loss(강의록 p.15)',c),('부갑상선기능저하 – 1α 장애(강의록 p.15)',c),('정답 – 항경련제: 대사 증가 + target organ resistance(강의록 p.5·15)',c),('Ketoconazole – 1α 장애(강의록 p.15)',c)],
('hypoca-vitd',2015,'객28'):[('정답 – accelerated loss·target organ resistance(강의록 p.15)',c),('Ketoconazole – 1α 장애(강의록 p.15)',c),('신부전 – 1α 장애(FGF23, 기능 감소)(강의록 p.15)',c),('부갑상선기능저하 – 1α 장애(강의록 p.15)',c),('Oncogenic osteomalacia – FGF23 → 1α 장애(강의록 p.15)',c)],
('hypoca-vitd',2014,'객44'):[('흡수 장애 – deficiency(강의록 p.15)',c),('Nephrotic syndrome – accelerated loss(강의록 p.15)',c),('Phenytoin – accelerated loss(강의록 p.15)',c),('간질환 – 25-hydroxylation 장애(강의록 p.15)',c),('정답 – 원인은 부갑상선기능「저하」증(강의록 p.15)',c)],
('hypoca-vitd',2011,'객22'):[('사르코이드증 – 1,25(OH)₂D 과다 → 고칼슘혈증(18번 p.10)',c),('부갑상선기능저하 – PTH가 낮고 인이 높아야 함(강의록 p.11)',c),('Thiazide – 고칼슘혈증 원인(18번 p.11)',c),('갑상선기능항진증 – 고칼슘혈증(높은 골교체율)(18번 p.11)',c),('정답 – Ca↓·P↓·PTH↑ = 비타민 D 결핍, phenytoin(강의록 p.11·15)',c)],
('hypoca-osteomal',2020,'객18'):[('흡수 장애 – 비타민 D 결핍(강의록 p.15)',c),('Phenytoin – accelerated loss(강의록 p.15)',c),('Nephrotic syndrome – accelerated loss(강의록 p.15)',c),('저인산혈증 – 광화 장애 원인(강의록 p.16)',c),('정답 – 원인은 부갑상선기능「저하」증(강의록 p.15)',c)],
('hypoca-osteomal',2016,'객37'):[('흡수 장애 – 비타민 D 결핍(강의록 p.15)',c),('Rifampin – accelerated loss(강의록 p.15)',c),('Phenytoin – accelerated loss(강의록 p.15)',c),('정답 – 갑상선기능저하증은 비타민 D 결핍 원인 아님',c),('Nephrotic syndrome – accelerated loss(강의록 p.15)',c)],
('hypoca-osteomal',2015,'객26'):[('1,25(OH)₂D 정상 – often normal(강의록 p.16)',c),('인 감소 – 골연화증(강의록 p.16)',c),('ALP 상승 – PTH 이차 변화(강의록 p.16)',c),('정답 – 저칼슘혈증은 QT 연장(강의록 p.8)',c),('견갑골 pseudofracture – Looser zone(강의록 p.19)',c)],
('hypoca-osteomal',2014,'객45'):[('골연화증 – 맞음(강의록 p.16)',c),('구루병 – 맞음(강의록 p.15·17)',c),('정답 – ALP는 「상승」(강의록 p.16)',c),('Looser zone – 맞음(강의록 p.19)',c),('두개 봉합 유합 지연 – 구루병 소견(강의록 p.16)',c)],
('hypoca-store',2014,'객43'):[('7-dehydrocholesterol – 피부 전구물질(강의록 p.13)',c),('Cholecalciferol – D₃, 아직 수산화 전(강의록 p.13)',c),('Dehydrocholecalciferol – 전구물질 쪽(학습지)',w),('정답 – 25(OH)D = major circulating and storage form(강의록 p.12)',c),('1,25(OH)₂D – 활성형, 저장형 아님(강의록 p.12)',c)],
('hypoca-php',2021,'객18'):[('저칼슘 – PHP에서 동반(강의록 p.6)',c),('고인산 – PHP에서 동반(학습지)',c),('PTH 상승 – PHP(PTH 저항)(강의록 p.6)',c),('PTH 정상 – PPHP(강의록 p.6)',c),('정답 – PTH 저하는 부갑상선기능저하증(강의록 p.11)',c)],
('hypoca-php',2017,'객35'):[('정답 – Ca↓·P↑·PTH↑ + AHO(강의록 p.5–7)',c),('PPHP – 칼슘·PTH 정상(강의록 p.6)',c),('후천성 부갑상선기능저하 – PTH 낮음(강의록 p.4·11)',c),('Osteitis fibrosa cystica – 부갑상선기능항진증(19번)',c),('골연화증 – 인이 낮음(강의록 p.16)',c)],
('hypoca-php',2015,'객27'):[('PHP Ia – 저칼슘·PTH↑(강의록 p.6)',c),('PHP Ib – 저칼슘·PTH↑(강의록 p.6)',c),('PHP II – 저칼슘·PTH↑(강의록 p.6)',c),('정답 – PPHP: 칼슘·PTH 정상 + AHO(강의록 p.6)',c),('Acrodysostosis – 저칼슘·PTH↑(강의록 p.6)',c)],
('hypoca-php',2014,'객40'):[('PHP-Ia – 저칼슘·PTH↑(강의록 p.6)',c),('PHP-Ib – 저칼슘·PTH↑(강의록 p.6)',c),('PHP-II – 저칼슘·PTH↑(강의록 p.6)',c),('학습지에 복원되지 않은 선지',w),('정답 – PPHP: 칼슘·인·PTH 정상 + AHO(강의록 p.6)',c)],
('hypoca-ckd',2017,'객34'):[('저칼슘 – CKD 동반(강의록 p.5)',c),('고인산 – CKD 후기(강의록 p.5)',c),('1,25(OH)₂D 감소 – principal(강의록 p.5)',c),('PTH 증가 – 이차성 HPT(강의록 p.5)',c),('정답 – FGF23은 「증가」(강의록 p.5)',c)],
('hypoca-ckd',2015,'객23'):[('PTH 상승 – 이차성 HPT(강의록 p.5)',c),('저칼슘 – 맞음(강의록 p.5)',c),('고인산 – 후기에(강의록 p.5)',c),('정답 – FGF23은 「증가」(강의록 p.5)',c),('1,25(OH)₂D 감소 – principal(강의록 p.5)',c)],
('hypoca-ckd',2016,'객35'):[('활성 비타민 D – calcitriol 0.25–1 μg/d(강의록 p.5)',c),('알루미늄 제산제 회피 – 강의록엔 없음(18번 p.11 알루미늄 중독)',w),('정답 – PTH 100–300 pg/mL 유지(강의록 p.5)',c),('칼슘 1–2 g/d – 맞음(강의록 p.5)',c),('인 제한 – 맞음(강의록 p.5)',c)],
('hypoca-cause',2016,'객33'):[('항경련제 – PTH ineffective(active vit D lacking)(강의록 p.5)',c),('흡수 장애 – PTH ineffective(강의록 p.5)',c),('VDDR – PTH ineffective(강의록 p.5)',c),('PHP – PTH ineffective(강의록 p.5)',c),('정답 – severe hypomagnesemia = PTH absent(강의록 p.4)',c)],
('hypoca-mon',2018,'객17'):[('Osteocalcin – 골형성 표지자, 다음 단계 아님(24번 p.15)',c),('CTX – 골흡수 표지자, 다음 단계 아님(24번 p.15)',c),('갑상선 기능 – 이 증례 진단엔 불필요',k),('정답 – '+_DXA[0]+' 세 부위(원위 1/3 요골 포함)',c),('신장 초음파 – if clinically indicated(23번 p.1)',c)],
}
