# 야마(기출) · 「저혈압과 쇼크」(응급의학과) 학습지 15–63쪽 (원문·정답 그대로)
# p.15 표지(진영호 2016–2025, 정연준 2019–2021, 황홍필 2022–2025 – 황홍필 출제 X) → p.16–62 문제(2025→2010), p.63 「윤재철 교수님」 간지(문제 없음).
# 구역: 'shock' = 진영호 교수님(응급의학과) 출제 → q06_shock(정태오) 뒤
#       'shockped' = 담당교수님 정연준(소아외과, 올해 신현백 교수님 강의와 겹침) 출제 + 2010–2011(담당 칸 없음, 참고 「정연준 교수님 강의록」) → q05_shockped 뒤
# 같은 문제가 여러 해 나오면 같은 묶음에 연이어(빌드가 문제·선지·정답이 거의 같으면 한 카드로 합침).
A='shock'; P='shockped'
JY='진영호'; JJ='정연준'; NA=''
# ── 공통 증례(문항 묶음 지문)
C21='65세 남자가 보행자 교통사고 후 복부팽만을 주소로 응급실에 왔다. 환자는 음주상태였고, 혈압은 70/50mmHg, 맥박 110회/분, 호흡 28회/분, Hg 8.0g/dL이었다. 동맥혈검사에서 pH 7.20, PaO2 85mmHg, PaCO2 28mmHg, HCO3- 16mEq/L, lactatic acid 24mg/dL이었다. 전해질 검사에서 Na+ 130mEq/L, K+ 4mEq/L, Cl- 90mEq/L이다.\n각 문항의 물음에 대해 가장 옳은 것 하나를 고르시오(13~16)\n\n'
C20='다음 상황을 읽고 문제에 답하시오(41-42)\n50세 남성이 교통사고로 복부팽만을 주소로 응급실에 왔다. 혈압은 80/50 mmHg, 맥박수 120회/분, 호흡수 28회/분, Na+ 135 mEq/L, K+ 5 mEq/L, Cl- 90 mEq/L, HCO3- 19 mEq/L, PO2 80 mmHg, PCO2 26 mmHg, pH 7.2x, lactic acid 26 mg/dL 이었다.\n\n'
C19='60세 남자가 보행자 교통사고로 복부팽만을 주소로 응급실에 왔다. 혈압은 70/50mmHg, 맥박수 110회/분, 호흡수 28회/분, Hb 8.0g/dL 이었다. 동맥혈검사에서 pH 7.30, PaO2 85mmHg, PaCO2 28mmHg, HCO3- 18mEq/L, lactatic acid 24mg/dL이었고, 전해질 검사 소견은 Na+ 135mEq/L, K+ 5mEq/L, Cl- 90mEq/L 이었다.\n\n'
C18='(1-5번 공통)\n'+C19
C17='60세 남자가 보행자 교통사고로 복부팽만을 주소로 응급실에 왔다. 혈압은 70/50mmHg, 맥박수 110회/분, 호흡수 28회/분, 헤모글로빈 8.0g/dL이었다. 동맥혈 검사에서 pH 7.30, Pa O2 28mmg, HCo3 20Eq/L, lactatic acid 24mg/dL이었다. '
C17P='(2017 객17·18의 증례) '+C17+'\n\n'
C16='60세 남자가 보행자 교통사고로 복부 팽만을 주소로 응급실에 왔다. 혈압은 70/50mmHg, 맥박수 110회/분, 호흡수 28회/분, 헤모글로빈 8.0g/dL이었다. 동맥혈 검사에서 pH 7.30. Pa O2 28mmg, HCo3 20Eq/L, lactatic acid 24mg/dL이었다. 각 문항에서 물음에 대하여 가장 옳다고 생각하는 답 하나를 답가지 중에서 고르시오 (17-21)\n\n'
C15='(45~46)\n55세 남자가 교통사고로 복부팽만을 주소로 응급실에 내원하였다. 혈압은 80/50mmHg, 맥박수 110 회/분, 호흡수 27회/분, Hg 9.0g/dL이었다. 동맥혈검사에서 pH 7.30, PaO2 85mmHg, PaCO2 30mmHg, HCO3 20mEq/L이었다. 각 문항에서 물음에 대하여 가장 옳다고 생각하는 답 하나를 답가지중에서 골라 답안지의 해당 칸에 표시하시오.\n\n'
C13='52-53번 공통지문\n요약: 55세 남자 교통사고. 복부팽만 주소로 응급실로 내원. 혈압:80/50mmHg, 심박수 110회/분, 호흡수 27회/분, Hg 9.0g/dL\nABGA상 pH 7.3, PaO2 85mmHg, PCO2 30mmHg, HCO3 20mEq/L\n\n'
# ── 자주 쓰는 해설
_CL='0.9% NS(Na 154·Cl 154 mmol/L) 다량 → hyperchloremic metabolic acidosis → balanced crystalloid(Lactated Ringer’s, Plasmalyte) 고려. 알부민·starch는 교질액(이득 없음), 5% 포도당은 저장성, 혈장제제는 소생 수액 아님.'
_TYPE='hypovolemic: preload↓ SVR↑ CO↓(출혈·capillary leak·GI loss·화상) / cardiogenic: preload↑ afterload↑ SVR↑ CO↓(MI·부정맥·심부전·판막) / obstructive: preload↓ SVR↑ CO↓(PE·tamponade·tension PTX) / distributive: preload↓ SVR↓ CO mixed(sepsis·neurogenic·anaphylaxis).'
_ANA='강의록: 국소 두드러기 → 전신 아나필락시스 진행 가능, 증상은 대개 노출 후 60분 이내, 빠를수록 중증, biphasic 최대 20%(3–4시간 후), 「lump in my throat」·hoarseness = 후두부종 신호. 재발률 곤충 40–60%·조영제 20–40%·페니실린 10–20%.'
_H1='SSC Hour-1 bundle: lactate 측정(>2 mmol/L면 재측정), 항생제 전 혈액배양, broad-spectrum 항생제, 저혈압 또는 lactate ≥4 mmol/L면 결정질액 30 mL/kg 신속 투여, 수액 중·후 저혈압 지속 시 혈관수축제로 MAP ≥65.'
_PLR='Optimizing circulation: PLR(+) → fluid resuscitation indicate, isotonic crystalloid 500–1000 mL를 5–20분에, 4–6 L 필요할 수 있어 LR·Plasmalyte 고려(hyperchloremic metabolic acidosis), colloid 이득 없음, 혈관수축제는 혈관이 「full」일 때 가장 효과적(수액 먼저). ②는 hyperlactatemia가 아니라 hyperchloremia, ⑤ 처음 투여량은 학습지 해설마다 20 또는 30 mL/kg.'
_PTX='긴장성 기흉: 흉통·호흡곤란·빈맥·저혈압·한쪽 호흡음 감소(경정맥 확장·청색증) → 검사 없이 2nd ICS 쇄골중간선 large-bore needle decompression → 이후 chest tube.'
_NE='고혈압 병력 45세, 복통·식은땀·차고 축축한 피부, 저혈압·빈맥(동성빈맥 ECG), 링거 2 L 후에도 저혈압 → 수액으로 혈관을 채웠으니 다음은 혈관수축제 – 가장 흔히 쓰는 vasoconstrictor는 norepinephrine(킹야).'
_RV='고혈압 55세, 짓누르는 흉통·식은땀, 차고 축축한 피부, 저혈압·서맥, ECG II·III·aVF와 V4R–V6R ST 상승 → 하벽 MI + RV infarction(cardiogenic) → 저혈압·폐부종 없음 → 신속 수액(질산염·이뇨제 피함).'
_AUTO='inadequate systemic O2 delivery → SNS(NE·epi·dopamine·cortisol): 혈관 수축(Anrep), HR 증가(Bowditch), 심근 수축력(CO) 증가 / RAAS: 수분·Na 보존·혈관 수축 → 혈액량·혈압 증가(소변 감소).'
_HVC='Hypovolemic shock 보상: adrenergic discharge(catecholamine, 출혈 후 1분 이내) – inotropic·chronotropic(빈맥)·선택적 혈관수축(피부·피하·골격근·신장·내장) → circulatory redistribution: 뇌·관상순환은 거의 수축 안 됨(심장 이용 CO 5–8% → 약 25%), 장관 관류 장애 → irreversible shock·MODS.'
_FIRST='Hypovolemic shock 소견 순서: ① skin signs(차갑고 창백·축축, 가장 예민·빠름) ② oliguria(두 번째, 정도 측정 가능) ③ 빈맥 ④ 저혈압(90 이하, late sign – 마취 중엔 early) … ⑧ 신경학적 징후(마지막).'
_CVP='CVP 정맥: 외경정맥 – 부작용 거의 없음, 진입 어려움(성공률 낮음), 유지 어렵고 불편 / 내경정맥 – 성공률 높고 SVC 진입 쉬움, 기흉·동맥·신경 손상 위험, 유지 어렵고 불편 / 쇄골하정맥 – 가장 널리 이용, 유지 쉽고 환자 편함, 기흉·동맥·신경 손상 위험, 지혈 어려움 / 대퇴정맥 – 긴 도관, 유지 어렵고 불편, 감염·혈전 위험.'
_AG='AG = Na⁺ − Cl⁻ − HCO3⁻ (정상 12±4 mEq/L) – K⁺는 넣지 않음(함정).'
_UO='수액 소생이 적절한지 보는 가장 좋은 임상 지표는 소변량(effective circulating volume과 가장 밀접) – 정연준 교수님 매년 출제·강조. 핍뇨 ≤30 mL/h.'
_HVF='Hypovolemic shock 치료: 2 large-bore IV, isotonic nonsugar·nonprotein solution – lactated Ringer’s(=하트만) 또는 normal saline + sodium bicarbonate 1–2 ampule. 포도당은 삼투성 이뇨로 악화·소변량 혼란, 초기엔 혈액제제 피함, colloid는 논란. 0.45% 식염수는 등장액 아님.'
_SEPT='Early septic shock: hyperdynamic(warm, red, vasodilatory) – 피부 분홍·따뜻, 간헐적 고열·오한, 핍뇨, 빈맥, 저혈압, 과호흡, 불안·혼돈. 수술 후 5일째 고열·오한·빈맥·저혈압 + 따뜻하고 홍조 → septic shock.'
_NEU='Neurogenic shock: 탈신경 부위 혈관 확장 → 정맥 저류 → 저혈압, 사지 dry·warm·pink, 서맥(혹은 빈맥) / 치료: 수액(mainstay, balanced salt) → 빨리 교정 안 되면 vasoconstrictor(필수적, norepinephrine), 다리 거상·Trendelenburg, 저체온 방지.'
_BRADY='정연준 강의록(cardiogenic shock 부정맥 교정): bradycardia(<60) → atropine(1st) or pacemaker, isoproterenol 2nd.'
_ECG='그림 문항(심전도)'
Y=[
# ================= 진영호 교수님 (응급의학과) =================
(A,'shk-fluidcl',2025,'객77','쇼크의 초기 처치를 위한 수액제제로 다량의 생리식염수 투여에 따른 hyperchloremic metabolic acidosis를 피하기 위해 투여를 고려해야 할 대체 수액제제는?',
 ['플라스마라이트 - 알부민','플라스마라이트 - 스타치 제제','프라스마라이트 - 락테이티드 링거액','락테이티드 링거액 - 혈장 제제','락테이티드 링거액 - 5% 덱스트로스스'],[3],'여러 번 출제된 킹야. 강의록 「consider using lactated ringer’s or plasmalyte to avoid hyperchloremic metabolic acidosis」. '+_CL,[],JY),
(A,'shk-fluidcl',2023,'객15','쇼크의 초기 처치를 위한 수액제제로 다량의 생리식염수 투여에 따른 hyperchloremic metabolic acidosis를 피하기 위해 투여를 고려해야할 대체 수액제제는?',
 ['플라스마라이트 - 알부민','플라스마라이트 - 스타치 제제','플라스마라이트 - 락테이티드 링거액','락테이티드 링거액 - 혈장 제제','락테이티드 링거액 - 5% 덱스트로스'],[3],_CL,[],JY),
(A,'shk-fluidcl',2021,'객17','쇼크의 초기 처치를 위한 수액제제로 다량의 생리식염수를 사용한 경우 Hyperchloremic metabolic acidosis가 발생할 수 있다. 이를 피하기 위해 투여를 고려해야 할 대체 수액제제는?',
 ['플라스마라이트 - 알부민','플라스마라이트 - 스타치 제제','플라스마라이트 - 락테이티드 링거액','락테이티드 링거액 - 혈장 제제','락테이티드 링거액 - 5% 덱스트로스'],[3],'진영호 교수님 킹야. '+_CL,[],JY),
(A,'shk-fluidcl',2020,'객44','shock의 초기 처치시 생리적 식염수로 인해 생기는 hyperchloremic metabolic acidosis를 방지하기 위해서 투여할 수 있는 것으로 옳은 것을 고르시오.',
 ['플라스마라이트/알부민','플라스마라이트/스타치 제제','플라스마라이트/락테이트 링거액','락테이트 링거액/5DW','락테이트 링거액/혈장제제'],[3],_CL,[],JY),
(A,'shk-fluidcl',2019,'객19','쇼크의 초기 처치 때 수액제제로 사용된 다량의 생리식염수로 인한 Hyperchloremic metabolic acidosis를 피하기 위해 대체 투여를 고려해야할 수액제제는?',
 ['플라스마라이트 - 알부민','플라스마라이트 - 스타치 제제','락테이티드 링거액 - 혈장 제제','락테이티드 링거액 - 플라스마라이트','락테이티드 링거액 - 5% 덱스트로스'],[4],'킹야(선지 순서만 바뀜). '+_CL,[],JY),
(A,'shk-fluidcl',2018,'객8','쇼크의 초기 처치 때 수액제제로 사용된 다량의 생리식염수로 인한 Hyperchloremic metabolic acidosis를 피하기 위해 대체 투여를 고려해야할 수액제제는?',
 ['플라스마라이트 - 알부민','플라스마라이트 - 스타치 제제','락테이티드 링거액 - 혈장 제제','락테이티드 링거액 - 플라스마라이트','락테이티드 링거액 - 5% 덱스트로스'],[4],_CL,[],JY),
(A,'shk-fluidcl',2017,'객24','Shock의 초기 처치시 생리적 식염수로 인해 생기는 hyperchloemic metabolic acidosis 를 방지하기 위해서 대체로 투여할 수 있는 것으로 옳은 것을 고르시오.',
 ['normal saline + colloid','normal saline + plasmalyte',"lactated ringer's + plasmalyte","lactated ringer's + 혈장제제","lactated ringer's + colloid"],[3],_CL,[],JY),

(A,'shk-plr10',2025,'객78','쇼크환자에 대한 순환기계 최적화 여부 결정에 passive leg raising test가 도움이 된다. 검사 결과에 따른 stroke volume이 prechallenge baseline에 비해 어느정도 증가해야 반응성이 있다고 판단할 수 있는가?',
 ['5%증가','10%증가','15%증가','20%증가','25%증가'],[2],'2023 야마와 똑같은 문제. PLR: baseline – 반좌위 45°로 3분 측정 → challenge – 침대를 수평으로, 다리 45° 올려 3분 측정 → SV가 baseline 대비 10% 이상 증가하면 fluid responsive. 하지·복부 혈액 약 300 mL가 중앙으로(300 mL bolus 효과).',[],JY),
(A,'shk-plr10',2023,'객16','쇼크환자에 대한 순환기계 최적화 여부 결정에 passive leg raising test가 도움이 된다. stroke volume이 baseline에 비해 어느 정도 증가해야 반응성이 있다고 판단하는가?',
 ['5%','10%','15%','20%','25%'],[2],'기존 야마(「최적화 여부 결정에 PLR이 도움」)의 정답 선지를 확실히 아는지 묻는 문제 – 되게 강조하신 파트. 환자 45°로 눕혀 SV 측정 → head down·다리 거상 → SV 10% 이상 증가면 volume 부족. BP가 안 오르면 우선 수액, volume을 다 채우고 나서 vasopressor.',[],JY),

(A,'shk-plr',2022,'객10','쇼크환자에 대한 순환기계 최적화를 위한 방법 중 수액 투여가 중요하다. 옳은 설명은?',
 ['최적화 여부 결정에 passive leg raising test가 도움이 됨','수액은 hyperlactatemia를 피하기 위해 생리식염수 사용','crystalloids 보다 colloids가 치료에 유익','수액투여에 앞서 혈관수축제 투여','처음 투여량은 시간당 10 ㎖/㎏'],[1],_PLR,['담당교수님 칸 「~1」(참고: 진영호 교수님 강의록)'],JY),
(A,'shk-plr',2021,'객19','쇼크환자에 대한 순환기계 최적화를 위한 방법 중 수액 투여가 중요하다. 옳은 설명은?',
 ['최적화 여부 결정에 passive leg raising test가 도움이 됨','수액은 hyperlactatemia를 피하기 위해 생리식염수 사용','crystalloids보다 colloids가 치료에 유익','수액투여에 앞서 혈관수축제 투여','처음 투여량은 시간당 10mL/kg'],[1],_PLR,[],JY),
(A,'shk-plr',2020,'객46','쇼크환자에 대한 순환기계 최적화를 위한 방법 중 수액 투여가 중요하다. 옳은 것은?',
 ['Passive leg raising test가 최적화 여부 결정에 도움이 됨','수액은 hyperlactatemia를 피하기 위해 생리식염수 사용','Crystalloid 보다 colloids 가 치료에 유익','수액 투여에 앞서 혈관수축제 투여','처음 투여량은 시간 당 10ml/kg'],[1],'기존 야마와 거의 동일. '+_PLR,[],JY),
(A,'shk-plr',2020,'객48','쇼크환자에 대한 순환기계 최적화를 위한 방법 중 수액 투여가 중요하다. 옳은 것은?',
 ['passive leg raising test가 최적화 여부 결정에 도움이 됨.','수액은 hyperlactemia를 피하기 위해 생리식염수 사용','crystalloid보다 colloids가 치료에 유익','수액투여에 앞서 혈관수축제 투여','처음 투여량은 시간당 20ml/kg'],[1],'2020 학습부: 객48은 두 문제가 복원됨(다른 하나는 RV 경색 심전도 문제). ⑤ 교수님이 작년 해설강의에서 30 mL/kg라고 하셨다고 함. '+_PLR,[],JY),
(A,'shk-plr',2019,'객21','쇼크환자에 대한 순환기계 최적화를 위한 방법 중 수액 투여가 중요하다. 옳은 것은?',
 ['수액은 hyperlactatemia를 피하기 위해 생리식염수 사용','passive leg raising test가 최적화 여부 결정에 도움이 됨','cystalloid보다 colloids가 치료에 유익','수액투여에 앞서 혈관수축제 투여','처음 투여량은 시간당 20ml/kg'],[2],'⑤ 교수님이 풀이 때 직접 30 mL/kg라고 하셨음. '+_PLR,[],JY),
(A,'shk-plr',2018,'객11','쇼크환자에 대한 순환기계 최적화를 위한 방법 중 수액 투여가 중요하다. 옳은 것은?',
 ['passive leg raising test가 최적화 여부 결정에 도움이 됨','수액은 hyperlactatemia를 피하기 위해 생리식염수 사용','crystalloid 보다 colloids가 치료에 유익','수액투여에 앞서 혈관수축제 투여','처음 투여량은 시간당 10ml/kg'],[1],'2017 임상의학입문2 2차 26번과 거의 동일(17야마에서는 2·5번이 정답 – 야마 답 잘못). ⑤ 처음 투여량은 시간당 20 mL/kg라고 수업·피드백 때 말씀(sepsis는 30 mL/kg in 3h). '+_PLR,[],JY),
(A,'shk-plr',2017,'객26','shock 환자의 순환기계.최적화를 위한 수액투여 결정으로 옳은 것은?',
 ['hyperlactemia 방지위해 생리식염수 투여','passive letg rasing test.가 투여결정에 도움된다','crystal.용액보다 colloid 용액을 사용한다','수액투여전 혈관수축제 사용','시간당 20mg/kg.투여'],[1],'학습지 표기 정답 ①(해설 끝에 「정답 : ①」). 해설 본문은 「Passive leg raising (+) → fluid resuscitation indicate」 – 옳은 선지는 ②. '+_PLR,['학습지 정답 ①은 선지 순서를 바꾸지 않고 옮긴 듯 – ② PLR이 옳은 설명(2018 학습지 해설: 「17야마 답 잘못」)'],JY),

(A,'shk-type',2025,'객79','중증환자의 혈액학적 변화를 감시하는 모니터 상에 전부하(preload) 감소, 전신혈관저항(SVR) 증가, 심박출량(CO) 감소 등이 지속된다. 이 환자에 대한 쇼크의 원인 질환이나 상태로 옳은 것은?',
 ['혈복강(hemoperitoneum)','심근경색','척수쇼크','패혈성 쇼크','아나필락시스'],[1],'계속 SVR 감소(distributive)만 물어보시다가 이번엔 SVR 증가 쇼크. 혈복강 = 저혈량성. 심근경색은 preload 증가, 척수쇼크·패혈성·아나필락시스는 SVR 감소. '+_TYPE,[],JY),
(A,'shk-type',2023,'객22','중증환자의 혈역학적 변화를 감지하는 모니터상에 전부하 감소, 전신혈관저항 감소, 심박출량 감소 또는 증가 등이 지속된다. 이 환장 대한 쇼크의 원인 질환이나 상태로 옳은 것은?',
 ['화상','심근경색','척수 쇼크','긴장성 기흉','아나필락시스'],[5],'전부하·SVR 모두 감소 = 분포성(distributive) – 신경성·패혈성·아나필락시스. '+_TYPE,[],JY),
(A,'shk-type',2022,'객11','중증환자의 혈역학적 변화를 감지하는 모니터상에 중 전부하 감소, 전신혈관저항 감소, 심박출량 감소 또는 증가 등이 지속된다. 이 환자에 대한 쇼크의 원인 질환이나 상태로 옳은 것은?',
 ['위장관 출혈','패혈성 쇼크','폐색전증','심근경색','척수쇼크'],[2],_TYPE,[],JY),
(A,'shk-type',2021,'객20','중증환자의 혈역학적 변화를 감시하는 모니터상에 전부하(preload)감소, 전신혈관저항(SVR)감소, 심박출량(CO)감소 또는 증가 등이 지속된다. 이 환자에 대한 쇼크의 원인 질환이나 상태로 옳은 것은?',
 ['과다한 위장관 출혈','폐혈성 쇼크','폐색전증','심근경색','척수쇼크'],[2],'Shock 4가지 type의 hemodynamic change·etiology 정리 – distributive가 그동안 가장 많이 출제. '+_TYPE,[],JY),
(A,'shk-type',2019,'객22','쇼크에 따른 혈액학적 변화로 전부하(preload)감소, 전신혈관저항(SVR)감소, 심박출양(CO)감소 또는 증가를 보이는 쇼크에 해당하는것은?',
 ['GI bleeding으로 인한 shock','heart failure로 인한 shock','pulmonary embolism 으로 인한 shock','Burn 으로 인한 shock','septic shock'],[5],'그동안 쇼크 종류를 묻다가 이번엔 그 예를 출제. '+_TYPE,[],JY),
(A,'shk-type',2017,'객27','쇼크에 따른 혈액학적 변화로 전부하(preload)감소, 전신혈관저항(SVR)감소, 심박출량(CO)감소 또는 증가를 보이는 쇼크의 형태는?',
 ['Hypovolemic','Cardiogenic','Obstructive','Distributive','Cryptogenic'],[4],'16년도 야마와 동일. '+_TYPE,[],JY),
(A,'shk-type',2016,'객27','쇼크에 따른 혈액학적 변화로 전부하(preload)감소, 전신혈관저항(SVR)감소, 심박출량(CO)감소 또는 증가를 보이는 쇼크의 형태는?',
 ['Hypovolemic','Cardiogenic','Obstructive','Distributive','Cryptogenic'],[4],_TYPE,[],JY),

(A,'shk-anaph',2025,'객80','아나필락시스 쇼크의 특징이다. 옳은 것은?',
 ['국소두드러기가 전신 아나필락시스로 진행하지는 않는다','증상은 보통 노출 후 즉시 시작된다.','거의 모든 환자에게 재발이 일어난다.','Hoarseness는 후두부종 때문이다','증상발현이 빠를수록 경증이다'],[4],'23야마를 살짝 변형(19야마와 워딩만 조금 다름). '+_ANA,[],JY),
(A,'shk-anaph',2023,'객23','아나필락시스 쇼크의 특징이다. 옳은 것은?',
 ['국소 두드러기가 전신 아나필락시스로 진행할 수 있다.','증상은 보통 노출 후 10분 이내에 시작한다.','거의 모든 환자에게 재발이 일어난다.','hoarseness는 혀의 부종 때문이다.','증상 발현이 빠를수록 경증이다.'],[1],'빈출 야마. 경과: First(소양증·홍조·두드러기) → Next(throat fullness·불안·chest tightness·SOB·현기증) → Finally(의식변화·호흡부전·순환 허탈). '+_ANA,[],JY),
(A,'shk-anaph',2021,'객21','아나필락시스 쇼크에 대한 설명이다. 옳은 것은?',
 ['국소 두드러기도 전신 아나필락시스로는 진행할 수 있다.','증상은 보통 노출 10분 후에 나타난다.','거의 모든 환자에서 재발이 일어난다.','호흡곤란은 혀의 부종 때문이다.','증상 발현이 빠를 수록 경증이다.'],[1],'강의록 내용이 그대로 선지로. '+_ANA,[],JY),
(A,'shk-anaph',2020,'객47','아나필라틱 쇼크에 대한 설명이다. 옳은 것은?',
 ['국소 두드러기도 전신 아나필락시스로 진행할 수 있다.','증상은 보통 노출 10분 후에 나타난다.','거의 모든 환자에서 재발이 일어난다.','호흡곤란은 혀의 부종 때문이다.','증상 발현이 빠를 수록 경증이다.'],[1],_ANA,[],JY),
(A,'shk-anaph',2019,'객23','아낙필락시스 쇼크의 특징이다. 옳은 것은?',
 ['국소 두드러기가 전신 아낙필락시스로는 진행할 수 없다.','증상은 보통 노출 후 10분 이내에 시작된다.','거의 모든 환자에서 재발이 일어난다','Hoarseness는 후두 부종 때문이다.','증상 발현이 빠를수록 경증이다.'],[4],'킹야. '+_ANA,[],JY),
(A,'shk-anaph',2018,'객14','아낙필락시스 쇼크의 특징이다. 옳은 것은?',
 ['국소 두드러기가 전신 아낙필락시스로는 진행할 수 있다','증상은 보통 노출 후 10분 이내에 시작된다.','거의 모든 환자에서 재발이 일어난다','Hoarseness는 혀의 부종 때문이다','증상 발현이 빠를수록 경증이다'],[1],'작년과 똑같이 나옴. '+_ANA,[],JY),
(A,'shk-anaph',2017,'객30','아낙필락시스 쇼크의 특징이다. 옳은 것은?',
 ['국소 두드러기가 전신 아낙필락시스로는 진행할 수 있다','증상은 보통 노출 후 10분 이내에 시작된다.','거의 모든 환자에서 재발이 일어난다','Hoarseness는 혀의 부종 때문이다','증상 발현이 빠를수록 경증이다'],[1],'보기 내용이 조금씩만 바뀌고 거의 그대로 종종 출제. '+_ANA,[],JY),
(A,'shk-anaph',2016,'객30','아나필락시스 쇼크의 특징이다. 옳은 것은?',
 ['국소 두드러기는 전신 아나필락시스로는 진행하지 않는다.','증상은 보통 노출 후 10분 이내에 시작된다.','거의 모든 환자에게서 재발이 일어난다','Hoarseness는 후두부종의 증거이다.','증상발현이 빠를수록 경증이다.'],[4],_ANA,[],JY),

(A,'shk-h1',2025,'객81','Surviving Sepsis-3 Guideline update 중 Hour-1 bundle에 대한 내용이다. 옳지 않은 것은?',
 ['lactate의 반복 측정','불응성 쇼크에 스테로이드 투여','신속한 Broad spectrum 항생제 사용','수액투여 중 저혈압이 지속되는 경우 혈관수축제 투여','Lactate ≥4 mmol/L때 정질액 30ml/Kg 신속투여'],[2],'23년 기출과 완전히 동일. ② 스테로이드는 pros & cons가 많아 틀린 선지(해설강의 김소은 교수님). '+_H1,[],JY),
(A,'shk-h1',2023,'객24','Surviving Sepsis Guideline 2018 update 중 Hour-1 bundle 내용이다. 옳지 않은 것은?',
 ['lactate의 반복 측정','불응성 쇼크에 스테로이드 투여','신속한 Broad spectrum 항생제 사용','수액 투여 중 저혈압이 지속되는 경우 혈관수축제 투여','Lactate ≥ 4mmol/L일 때 정질액 30mL/kg 신속투여'],[2],'수업 때도 여기서 한 문제 출제했다고 확실하게 말씀. '+_H1,[],JY),
(A,'shk-h1',2021,'객24','Surviving Sepsis Guideline 2018 update 중 Hour-1 bundle 내용이다. 옳지 않은 것은?',
 ['lactate의 반복 측정','항생제는 배양균 확인 후 투여','Broad spectrum 항생제 사용','저혈압 때 정질액 30ml/kg 신속투여','수액 투여 중 저혈압이 지속되는 경우 혈관수축제 투여'],[2],'수업시간에도 중요하다고 언급, 2018 업데이트 이후 계속 출제 – 표 내용이 거의 그대로 선지. ② 배양 결과 전이라도 경험적 광범위 항생제. '+_H1,[],JY),
(A,'shk-h1',2020,'객49','Surviving sepsis guideline 2018 update 중 Hour-1 bundle 내용이다. 옳지 않은 것은?',
 ['lactate의 반복 측정','항생제는 배양균 확인 후 투여','broad spectrum 항생제 사용','저혈압 때 정질액 30ml/kg 신속투여','수액투여 중 저혈압이 지속되는 경우 혈관수축제 투여'],[2],_H1,[],JY),
(A,'shk-h1',2019,'객26','Surviving Sepsis Guideline 2018 update 중 Hour-1 bundle 내용이다. 옳지 않은 것은?',
 ['lactate의 반복 측정','항생제는 배양균 확인 후 투여','Broad spectrum 항생제 사용','저혈압 때 정질액 30ml/kg 신속투여','수액투여 중 저혈압이 지속되는 경우 혈관수축제 투여'],[2],_H1,[],JY),

(A,'shk-ptx',2022,'객12','24세 된 남자가 교통사고 후 흉통과 호흡곤란을 주소로 응급실에 왔다. 진찰결과 환자는 경정맥 팽대와 더불어 얼굴에 청색증을 보이며, 맥박수 분당 120회, 혈압 70/40mmHg, 좌측 폐 호흡음 감소 등을 보인다. 우선 시행할 처치로 옳은 것은?',
 ['rapid IV fluid','pericardiocentesis','tracheal intubation','closed thoracostomy','needle decompression'],[5],'정확한 복원은 아님(작년 야마와 최대한 비슷하게). '+_PTX,[],JY),
(A,'shk-ptx',2021,'객22','24세 된 남자가 교통사고 후 흉통과 호흡곤란을 주소로 응급실에 왔다. 진찰결과 환자는 경정맥 팽대와 더불어 얼굴에 청색증을 보이며, 맥박수 분당 120회, 혈압 70/40 mmHg, 좌측 폐 호흡음 감소 등을 보인다. 우선 시행할 처치로 옳은 것은?',
 ['rapid Iv fluid','pericardiocentesis','tracheal intubation','closed thoracostomy','needle decompression'],[5],'매년 내시는 킹야 – obstructive shock의 다른 질환으로 바꿔 낼 수도. '+_PTX,[],JY),
(A,'shk-ptx',2019,'객24','24세 된 남자가 교통사고 후 흉통과 호흡곤란을 주소로 응급실에 왔다. 진찰 결과 환자는 빈맥, 저혈압, 저산소증과 좌측 폐호흡음 감소 등을 보인다 우선 시행할 처치로 옳은 것은?',
 ['흉강 튜브 감압술','needle 감압술','기관 내 삽관','신속 수액투여','심낭막 천자'],[2],_PTX,[],JY),
(A,'shk-ptx',2018,'객15','24세 된 남자가 교통사고 후 흉통과 호흡곤란을 주소로 응급실에 왔다. 진찰 결과 환자는 경정맥 확장과 더불어 청색증 을 보이며 맥박수 분당 120회, 혈압 70/40mmHg, 좌측 폐 호흡음 감소 등을 보였다. 우선 해야 할 처치로 옳은 것은?',
 ['rapid IV fluid','pericardiocentesis','tracheal intubation','closed thoracostomy','needle decompression'],[5],'수업 때 venous return 감소로 경정맥 확장 소견을 보인다고 하심. '+_PTX,[],JY),
(A,'shk-ptx',2017,'객31','24세 남성이 교통사고후 발생한 흉통과 호흡곤란을 주소로 내원하였다. 남성은 경정맥 확장과 청색증을 보였으며, 맥박은 120회/분 혈압은 70/40mmHg이고, 좌측 폐호흡음이 감소하였다. 다음 환자에게 가장 먼저 해야 할 처치는?',
 ['흉강 튜브삽입','Needle 감압술','기관내 삽관','신속한 수액투여','심낭막 천자'],[2],_PTX,[],JY),
(A,'shk-ptx',2016,'객31','24세 된 남자가 교통사고 후 흉통과 호흡곤란을 주소로 응급실에 왔다. 진찰 결과 환자는 빈맥, 저혈압, 저산소증과 좌측 폐호흡음 감소 등을 보인다. 우선 시행할 처치로 옳은 것은?',
 ['흉강 튜브삽입','Needle 감압술','기관내 삽관','신속 수액투여','심낭막 천자'],[2],'Feedback 시간에 tension pneumothorax → needle 감압술 우선이라고 설명. '+_PTX,[],JY),

(A,'shk-ne',2021,'객23','고혈압 병력이 있는 45세 된 남자가 식은 땀을 흘리고 복부통증을 호소하며 왔다. 피부는 차갑고 축축하였으며 혈압은 70/50mmHg, 맥박은 130회/분이었다. 링거액 2리터를 신속 주입 후 혈압 75/45 mmHg로 여전하였으며 심전도는 다음과 같다. 우선 처치로 옳은 것은?',
 ['도파민','도부타민','아트로핀','노르에피네프린','나이트로글리세린'],[4],'킹야. '+_NE,[_ECG],JY),
(A,'shk-ne',2020,'객45','고혈압 병력이 있는 45세 남자가 식은땀을 흘리며 복부통증을 호소하며 응급실에 왔다. 피부는 차갑고 축축하였으며, 혈압은 70/50mmHg, 맥박은 130회/분 이었다. 링거액 2L를 신속 주입 후에도 혈압은 75/45mmHg로 여전하였으며, 심전도는 다음과 같다. 우선 처치로 옳은 것은 ?',
 ['Dopamine','Dobutamine','Atropine','Norepinephrine','Nitroglycerin'],[4],'킹야. '+_NE,[_ECG],JY),
(A,'shk-ne',2019,'객25','고혈압 병력이 있는 45세 남자가 식은땀을 흘리며 복부통증을 호소하며 응급실에 왔다. 피부는 차갑고 축축하였으며, 혈압은 70/50mmHg, 맥박은 130회/분 이었다. 링거액 2L를 신속 주입 후에도 혈압은 75/45mmHg로 여전하였으며, 심전도는 다음과 같다. 우선 처치로 옳은 것은?',
 ['dopamine','dobutamine','atropine','norepinephrine','nitroglycerin'],[4],'킹야(해설강의·18년도 야마). ECG는 P·QRS·T가 다 보이는 빈맥. '+_NE,[_ECG],JY),
(A,'shk-ne',2018,'객9','고혈압 병력이 있는 45세 된 남자가 식은 땀을 흘리며 복부통증을 호소하며 왔다. 피부는 차갑고 축축하였으며, 혈압은 70/50 mmHg, 맥박은 130회/분이었다. 링거액 2리터를 신속 주입 후 혈압은 75/45 mmHg로 여전하였으며 심전도는 다음과 같다. 우선 처치로 옳은 것은?',
 ['도파민','도부타민','아트로핀','노르에피네프린','나이트로글리세린'],[4],'해설강의: volume 넣어줬고 이제 혈관수축시킬 차례(승압제 표로 설명). '+_NE,[_ECG],JY),
(A,'shk-ne',2017,'추가객1','고혈압 병력이 있는 45세 남자, 복부통증 호소, 피부 차갑고 촉촉, 혈압은 70/50mmHG, 맥박은 빨리 뛰었다. 링거액 2리터 주입후 혈압은 75/45mmHg로 여전함. 심전도는 다음과 같을 때 우선적인 처치는?',
 ['도파민','도부타민','아트로핀','노르에피네프린','니트로글리세린'],[1],'학습지 정답 ①(복원자 해설: cardiogenic shock으로 보고 dopamine vs dobutamine 중 dobutamine은 BP drop 위험 → dopamine). 같은 문제의 다른 해 정답은 모두 ④ 노르에피네프린.',[_ECG,'(추가복원) 문항'],JY),

(A,'shk-rvmi',2020,'객48','고혈압 병력이 있는 55세된 남자가 식은 땀을 흘리고 짓누르는 듯한 가슴 통증을 호소하며 왔다. 피부는 차갑고 축축하였으며 혈압은 80/50 mmHg, 맥박은 분당 50회, 심전도는 다음과 같다. 우선 처치로 옳은 것은?',
 ['도파민','아트로핀','베타 차단제','신속 수액 투여','나이트로글리세린'],[4],'교수님 강의록 예제(「What Type of Shock is This?」 55세 HTN·DM, crushing 흉통 → Cardiogenic)와 거의 같음. 자주 나온 야마. '+_RV,[_ECG,'2020 객48은 두 문제가 복원됨(다른 하나는 PLR 문제)'],JY),
(A,'shk-rvmi',2018,'객10','고혈압 병력이 있는 55세된 남자가 식은 땀을 흘리고 짓누르는 듯한 가슴 통증을 호소하며 왔다. 피부는 차갑고 축축하였으며 혈압은 80/50 mmHg, 맥박은 분당 50회, 심전도는 다음과 같다. 우선 처지로 옳은 것은?',
 ['도파민','아트로핀','베타 차단제','신속 수액 투여','나이트로글리세린'],[4],_RV,[_ECG],JY),
(A,'shk-rvmi',2016,'객25','고혈압 병력이 있는 55세 남성이 식은땀을 흘리며 짓누르는듯한 가슴통증을 호소하였다. 피부는 차갑고 축축하였으며 혈압은 80/50mmHg, 맥박은 50회/분이었다. 심전도는 다음과 같다. 올바른 조치는?',
 ['도파민','아트로핀','베타 차단제','신속 수액투여','나이트로글리세린'],[4],'피드백 시간: ST elevation이 보이는 heart failure 환자, 혈압이 매우 낮아 먼저 수액. '+_RV,[_ECG],JY),

(A,'shk-auto',2021,'객18','쇼크에 따른 inadequate systemic oxygen delivery에 대한 신체의 자율적 반응이다. 옳은 것은?',
 ['빈 호흡','혈관 확장','심박수 감소','소변 배출 증가','심근 수축력 증가'],[5],'킹야 변형. '+_AUTO,[],JY),
(A,'shk-auto',2020,'객43','쇼크에 따른 신체의 inadequate systemic oxygen delivery에 대한 신체의 자율적 반응이다. 옳게 연결된 것은?',
 ['혈관수축 - 심박수 증가 - 심근 수축력 증가','혈관 확장 - 심박수 증가 - 심근 수축력 증가','혈관 수축 - 심박수 감소 - 심근 수축력 증가','혈관 확장 - 심박수 감소 - 소변 배출 증가','혈관 저류 - 혈관 수축 - 소변 배출 증가'],[1],'17·18·19 기출. '+_AUTO,[],JY),
(A,'shk-auto',2019,'객20','쇼크에 따른 inadequate system oxygen delivery에 대한 신체의 자율적 반응이다. 옳은 것은?',
 ['혈관 수축, 심박수 증가, 심박축력 증가','혈관 확장, 심박수 증가, 심박축력 증가','혈관 수축, 심박수 감소, 심근수축력 증가','혈관 확장, 심박수 감소, 소변 배출 증가','혈액 저류, 혈관 수축, 소변 배출 증가'],[1],'꾸준히 나오는 야마. '+_AUTO,[],JY),
(A,'shk-auto',2018,'객7','쇼크에 따른 inadequate systemic oxygen delivery에 대한 신체의 자율적 반응이다. 옳게 연결된 것은?',
 ['혈관 수축 - 심박수 증가 - 심근수축력 증가','혈관 확장 - 심박수 증가 - 심근수축력 증가','혈관 수축 - 심박수 감소 - 심근수축력 증가','혈관 확장 - 심박수 감소 - 소변 배출 증가','수분 저류 - 혈관 수축 - 소변 배출 증가'],[1],'빈출. '+_AUTO,[],JY),
(A,'shk-auto',2017,'객23','쇼크에 따른 inadequate systemic oxygen delivery에 대한 신체의 자율적 반응이다. 옳은 것은?',
 ['혈관 수축, 심박수 증가, 심근수축력 증가','혈관 확장, 심박수 증가, 심근수축력 증가','혈관 수축, 심박수 감소, 심근수축력 증가','혈관 확장, 심박수 감소, 소변배출 증가','혈액 저류, 혈관 수축, 소변배출 증가'],[1],_AUTO,[],JY),

(A,'shk-qsofa',2018,'객12','패혈증을 정의하는 임상적 criteria 중 장기기능부전의 지표로 옳은 것은?',
 ['호흡수 분당 22회 이상 - 의식변화','호흡수 분당 30회 이상 - 수축기혈압 100mmHg 이하','호흡수 분당 22회이상 - 수축기혈압 80mmHg 이하','호흡수 분당 30회 이상 - 수축기혈압 80mmHg 이하','의식변화 - 수축기혈압 80mmHg 이하'],[1],'qSOFA: 호흡수 ≥22/min, altered mentation, 수축기혈압 ≤100 mmHg – 3가지 중 2가지 이상. 진영호 교수님은 기출 중심·수업 강조 내용에서 출제.',[],JY),
(A,'shk-qsofa',2017,'객28','패혈증을 정의하는 임상적 criteria 중 장기기능부전의 지표는?',
 ['호흡수 분당 22회 이상–의식변화','호흡수 분당 30회 이상–수축기혈압 100mmHg 이하','호흡수 분당 22회 이상-수축기혈압 80mmHg 이하','호흡수 분당 30회 이상-수축기혈압 80mmHg 이하','의식변화-수축기혈압 80mmHg 이하'],[1],'qSOFA: RR ≥22, altered mentation, SBP ≤100.',[],JY),

(A,'shk-ssc17',2018,'객13','surviving sepsis guideline 2017에서 제시하는 치료방법으로 옳은 것은?',
 ['수혈은 혈색소가 10.0 g/dl 이하일 때 사용','목표로 하는 혈압은 MAP 60 mmHg','수액은 첫 6시간 내에 30 ml/kg 투여','승압제는 에피네프린 우선 사용','항생제는 배양균 확인 후 투여'],[],'시험 후 교수님 해설시간에 답이 없는 잘못된 문제로 확인(모두 틀린 선지, 17년도 기출과 똑같음). ① Hb 7.0 이하 ② MAP 65 ③ 첫 3시간 내 30 mL/kg ④ norepinephrine 우선 ⑤ 배양 확인 전이라도 broad-spectrum 우선.',['학습지 정답: 없음(교수님 확인) – 채점 제외'],JY),
(A,'shk-ssc17',2017,'객29','surviving sepsis guideline 2017에서 제시하는 치료방법으로 옳은 것은?',
 ['수혈은 혈색소가 10.0 g/dl 이하일때 사용','목표로 하는 혈압은 MAP 60 mmHg','수액은 첫 6시간 내에 30 ml/kg 투여','승압제는 에피네프린 우선 사용','항생제는 배양균 확인 후 투여'],[4],'학습지 정답 ④?: 「답이 없다고 생각했으나 굳이 고르자면 Add epinephrine if NE inadequate」. SSC: Hb <7.0, MAP 65, 첫 3h 30 cc/kg, NE 우선(dopamine 피함, NE 부족 시 epinephrine 추가), broad-spectrum.',['학습지 정답 「④?」(복원자 추정)'],JY),

(A,'shk-egdt',2016,'객29','septic shock의 조기목표치료 monitoring 방법은?',
 ['CAP-MAP-Sv02','CAP-SBP-Sv02','CAP-MAP-PC02','CAP-MAP-Hb','CAP-SBP-PO2'],[],'학습지 정답 칸 「풀이 참조」인데 풀이가 비어 있음(참고: 진영호 교수님 강의록 septic shock treatment algorithm). 조기목표치료(EGDT) 목표: CVP 8–12 mmHg, MAP ≥65 mmHg, ScvO2 ≥70% – 「CAP」는 CVP의 복원 오타로 보임.',['학습지에 정답 없음'],JY),

(A,'shk-ssc12',2012,'객27','65세 남자가 패혈성 쇼크로 왔다. 생리식염수 2L정주한 후 MAP 52 mmHg 였다. 옳은 설명은?',
 ['신기능 유지를 위하여 저용량 dopamine을 사용','norepinephrine과 dopamine 중 하나를 일차로 사용','vasopressin이 norepinephrine 보다 우수','적어도 6L이상의 생리식염수를 정주한 후 혈압상승제 사용','epinephrine이 lactate 생성을 낮추므로 가장 선택적인 약물'],[1],'복원자 풀이(인터넷 + 해리슨): ① 저용량 dopamine(1–3 μg/kg/min)이 신장 보호 목적으로 종종 사용된다(○) ② NE이 first choice, dopamine은 부정맥 위험 낮은 환자에서만 대안 ③ vasopressin 병용 28일 생존율 차이 없음 ④ MAP 목표 미달이면 바로 혈관수축제 ⑤ epinephrine은 내장혈관 수축으로 lactate 제거를 줄임.',['담당교수님 칸 「모르겠습니다」'],NA),

# ================= 정연준 교수님 (소아외과) – 구역 shockped =================
(P,'shk-hypo',2021,'객13',C21+'가장 가능성이 높은 원인은?',
 ['Hypovolemic shock','Neurogenic shock','Cardiogenic shock','Septic shock, early','Septic shock, late'],[1],'킹야. Hypovolemic shock의 증상 중 하나가 복부팽만. 보상기전으로 adrenergic discharge(창백한 피부 등)가 가장 빨리 나타나는 것도 자주 출제.',[],JJ),
(P,'shk-hypo',2019,'객17',C19+'다음 중 가장 가능성이 있는 원인은?',
 ['Hypovolemic shock','Neurogenic shock','Cardiogenic shock','Septic shock, early','Septic shock, late'],[1],'2018 객1과 동일. 저혈압·빈맥은 저혈량성 쇼크의 특징.',[],JJ),
(P,'shk-hypo',2018,'객1',C18+'다음 중 가장 가능성이 있는 원인은?',
 ['Hypovolemic shock','Neurogenic shock','Cardiogenic shock','Septic shock, early','Septic shock, late'],[1],'자주 나오는 문제. 복부팽만 + lab: lactate↑, K↑, pH↓, PaCO2↓ → hypovolemic. 혈역학: CVP·PCWP·CO·CI·SvO2 ↓, SVR ↑. 음주 상태면 소변량·피부소견은 믿을 수 없어 BP가 가장 도움, head injury와 shock 공존 시 BP↓ pulse↓.',[],JJ),

(P,'shk-cvp',2021,'객14',C21+'이 환자에게서 중심정맥압을 측정하기 위해 혈관을 확보하려고 한다. 가장 널리 이용되며 유지하기가 쉽고 환자에게 불편감이 덜한 정맥은?',
 ['외경정맥','내경정맥','쇄골하정맥','대퇴정맥','액와정맥'],[3],'4개 정맥 모두 알아두기. '+_CVP,[],JJ),
(P,'shk-cvp',2019,'객13','환자에게서 중심정맥압을 측정하기 위해 카테터를 삽입하였다. 가장 부작용이 적지만 성공률도 적은 혈관은?',
 ['외경정맥(External jugular vein)','내경정맥(internal jugular vein)','쇄골하정맥(subclavian vein)','대퇴정맥(Femoral vein)','액와정맥(Axillary vein)'],[1],'항상 쇄골하정맥이 야마였는데 최초로 외경정맥 출제 – 맞힌 학생들은 강의록의 「외경정맥 부작용 거의 없다」 빨간 밑줄을 봤다고. 수업 때 말씀하신 내용으로 파라야마 많이 출제. '+_CVP,['학습지 정답 상자 번호는 「객2」로 표기(객13의 상자)'],JJ),
(P,'shk-cvp',2016,'객18',C16+'위 환자의 경우(교통사고 환자) 중심정맥관 삽입술을 시행할 시 드레싱 및 관리가 편하고 환자가 덜 불편하고 기도유지 과정에서도 시행할 수 있는 중심정맥은?',
 ['외경정맥','내경정맥','쇄골하정맥','대퇴정맥','슬와정맥'],[3],_CVP,[],JJ),
(P,'shk-cvp',2015,'객47','말초혈관확보가 어렵고 안정적인 정맥로 확보, 혈액학적 징후감시, 혈액채취의 수단등으로 중심정맥관 삽입술을 시행한다. 기흉의 위험성은 있으나 드레싱 및 관리가 편하고 환자가 덜 불편하고 기도유지 과정에서도 시행할 수 있는 중심정맥은?',
 ['외경정맥','내경정맥','쇄골밑정맥','대퇴정맥','슬와정맥'],[3],'2014 야마, 수업시간에도 많이 언급(2014 임상의학입문4 객39와 비슷). '+_CVP,[],JJ),

(P,'shk-drunk',2021,'객15',C21+'환자의 현재 상태를 파악하는데 가장 도움이 되는 증상 혹은 징후는?',
 ['소변량','혈압','피부소견','맥박수','호흡수'],[2],'Hypovolemic shock에서 drunken state: alcohol에 의한 혈관확장과 vasopressin 분비 억제로 소변량과 피부소견은 믿을 수 없고 BP 측정이 가장 도움.',[],JJ),

(P,'shk-ag',2021,'객16',C21+'환자의 대사성산증 원인을 규명하기 위한 AG를 구하시오?',
 ['1','4','16','24','28'],[4],'AG = 130 − 90 − 16 = 24. '+_AG,[],JJ),
(P,'shk-ag',2020,'객42',C20+'상기환자의 대사성산증의 원인을 규명하기 위해 Anion gap(AG)는 얼마인가?',
 ['5','8','22','26','31'],[4],'135 − 90 − 19 = 26. '+_AG,['보기 숫자는 정답을 제외하곤 복원자 임의'],JJ),
(P,'shk-ag',2018,'객6',C18+'상기환자의 대사성산증의 원인을 규명하기 위해 Anion Gap(AG)는 얼마인가?',
 ['3','8','21','27','32'],[4],'강의록 51슬라이드에 계산법 그대로. 135 − 90 − 18 = 27(K로 낚시). '+_AG,[],JJ),
(P,'shk-ag',2017,'객21','위 환자의 대사성 산증을 규명하기 위한 anion gap을 구하면? (앞에 문제와 연결되는 문제로 Na⁺ 135mEq/L, Cl⁻ 90mEq/L, HCO3⁻ 20mEq/L 이 주어졌습니다.)',
 ['1','6','21','25','30'],[4],'135 − 90 − 20 = 25. '+_AG,[],JJ),

(P,'shk-first',2020,'객41',C20+'위 환자에게 가장 먼저 나타나는 소견을 고르시오.',
 ['피부가 차갑고 창백','소변량 감소','저혈압','의식저하','호흡수 감소'],[1],'2019 객15·2018 객3·2017 객18 관련, 2016 객17·2015 객45·2013 객52와 일치. '+_FIRST,['정답 보기는 ①이었고, 나머지 보기 순서는 옳지 않을 수 있음(복원자)'],JJ),
(P,'shk-first',2016,'객17',C16+'상기 상태에서 가장 빨리 나타나는 증상 또는 증후는?',
 ['저혈압','호흡수증가','의식저하','창백한 피부','소변량감소'],[4],'15 문제와 동일. 교감신경 작용으로 피부 혈관이 가장 먼저 수축 → 창백한 피부. '+_FIRST,[],JJ),
(P,'shk-first',2015,'객45',C15+'객45. 상기 상태에서 가장 빨리 나타나는 증상 또는 징후는?',
 ['저혈압','호흡수증가','의식저하','창백한 피부','소변량 감소'],[4],'13년도와 동일. '+_FIRST,[],JJ),
(P,'shk-first',2013,'객52',C13+'다음 상태에서 가장 빨리 나타나는 증상 or 징후는?',
 ['저혈압','호흡수증가','의식저하','창백한 피부','소변량 감소'],[4],_FIRST,[],JJ),

(P,'shk-comp',2019,'객15',C19+'위 환자에게 맥박수가 증가하고 얼굴 및 피부가 창백하게 되었다. 보상기전으로 가장 가능성이 있는 것은?',
 [],[],'정답: ① catecholamine discharge(선지는 ①만 복원). '+_HVC,['선지 ②–⑤ 복원 안 됨 → 주관식으로'],JJ),
(P,'shk-comp',2018,'객3',C18+'위 환자에게 맥박수가 증가하고 얼굴 및 피부가 창백하게 되었다. 보상기전으로 가장 가능성이 있는 것은?',
 ['Adrenergic discharge','Angiotensin 분비','Respiration of interstitial fluid into vascular space','Resorption of intracellular space into extracellular space','Transcapillary refilling'],[1],_HVC,[],JJ),
(P,'shk-comp',2017,'객17',C17+'상기 상태에서 가장 빨리 나타나는 보상기전은?',
 ['adrenergic discharge','angiotesnin 분비','resorption of interstial fluid into vascular space','resorption of intracellular space into extracellular space','transcapillary refilling'],[1],'강의록 54쪽 compensatory 기전: adrenergic discharge → vasoactive hormone → hyperventilation → … → interstitial fluid·ICF 재흡수 → 신장의 수분·전해질 보존. '+_HVC,[],JJ),

(P,'shk-redis',2019,'객16',C19+'이 환자에서 circulatory redistribution이 발생하여 혈관 수축이 거의 일어나지 않은 부위는?',
 ['피부','간','신장','장','뇌'],[5],'해설 강의에서 교수님이 「당연히 뇌」라고 하심. '+_HVC,['학습지 정답 상자 번호는 「객2」로 표기(객16의 상자)'],JJ),
(P,'shk-redis',2017,'객18',C17+'상기 환자에서 혈류가 상대적으로 유지되는 부분은?',
 ['피부','간','심장','대장','근골격계'],[3],'심장은 상대적으로 혈류가 일정하게 유지된다고 수업시간에 말씀(1학년 생리학에서도 강조). '+_HVC,[],JJ),

(P,'shk-gut',2018,'객4',C18+'상기환자에서 병태생리적으로 가장 중요한 역할을 하는 장기는?',
 ['피부(skin)','간(liver)','심장 (heart)','장(gut)','뇌(brain)'],[4],'강의록 41p: Gut – central organ in pathophysiology of shock(정상 내장 혈류 CO의 15–20%) – ① 저산소 점막 허혈 → 상피 장벽 붕괴 → 세균·독소 translocation → 전신 염증·MODS ② 재관류 손상(산소 라디칼).',[],JJ),
(P,'shk-gut',2014,'객40','Shock 환자의 병태생리에서 가장 중요한 역할을 하는 장기(central organ)은 무엇인가?',
 ['Gut','Lung','Heart','Liver','Kidney'],[1],'PPT pathophysiology 중 Role of gut: 「Gut: Central organ in pathophysiology of shock」 그대로.',[],JJ),

(P,'shk-fluidhv',2019,'객18',C19+'다음 중 위의 쇼크 환자에게 투여해야 할 수액으로 가장 적절한 것은?',
 ['알부민','농축적혈구','0.45%생리식염수+1~2amples of sodium bicarbonate','5%포도당','하트만용액'],[5],'lactated Ringer’s = 하트만. normal saline은 0.9% – 0.45%는 틀림. '+_HVF,[],JJ),
(P,'shk-fluidhv',2018,'객5',C18+'이 환자에게 우선적으로 투여해야 할 수액은?',
 ['알부민','농축적혈구','5% 포도당용액','0.45% 생리식염수','락테이티드 링거 용액'],[5],'강의록 슬라이드 69. '+_HVF,[],JJ),
(P,'shk-fluidhv',2017,'객19',C17P+'위 환자에게 우선적으로 해야 할 처치는?',
 ['알부민','농축된 적혈구','링거 젖산 용액','5% 포도당 용액','0.45% 생리식염수'],[3],'강의록 69page. '+_HVF,[],JJ),
(P,'shk-fluidhv',2016,'객19',C16+'상기 환자에서 중심 정맥압이 2cm H20였다. 우선적으로 해야 할 처치는?',
 ['알부민','농축 적혈구','링거 젖산 용액','5% 포도당 용액','0.45% 생리식염수'],[3],_HVF,[],JJ),
(P,'shk-fluidhv',2016,'객24','Hyoivolemic shock시(환자 case로 상황을 설명해주심), 사용해야 할 이상적인 fluid는?',
 ['colloid solution','lactated Ringer’s solution','glucose solution','0.9% Sodium Chloride solution','normal blood'],[2],'강의록 slide 69. '+_HVF,[],JJ),
(P,'shk-fluidhv',2010,'주4','hypovolemic shock시, volume replacement에 이용하는 가장 이상적인 fluid의 종류를 기재하시오.',[],[],'정답: lactated Ringer’s solution(또는 normal saline + 1–2 ampules of sodium bicarbonate) – isotonic nonsugar, nonprotein solution. '+_HVF,['참고: 정연준 교수님 Shock print p.12(담당교수님 칸 없음)'],NA),

(P,'shk-allen',2019,'객14','allens test를 수행하였다. 우측은 10초 이내로 좌측은 30 초 이내로 정상 혈액 순환으로 회복되었다. 이때 동맥혈 채혈과 정상 혈압 체크를 위해 카테터를 삽입하는 곳은?',
 ['우측 radial a','우측 ulnar a','좌측 radial a','좌측 ulnar a','우측과 좌측의 brachial a'],[1],'Allen test 정상 범위 5–15초 – 우측이 10초 이내로 돌아오므로 우측 radial a.',[],JJ),
(P,'shk-art',2016,'객21','60세 남자환자가 보행자 교통사고 후 복부팽만을 주소로 응급실로 왔다. 혈압은 70/50 mmHg, 맥박 110회/분, 호흡 수 28회/분, Hb 8.0g/dL 이였다. 동맥혈검사에서 pH 7.30, PaO2 85mmHg, PaCO2 28mmHg,HCO3 20mEq/L, lactic acid 24mg/dL 이였다.\n상기환자에서 지속적인 혈압측정과 동맥혈 체혈을 위해 동맥카테터를 거치하려고 한다. 가장 적절한 동맥은?',
 ['ulnar artery','radial artery','brachial artery','dorsalis pedis artery','femoral artery'],[2],'직접 혈압 측정: superficial artery, no end artery – radial·ulnar·brachial·axillary·femoral·dorsalis pedis·superficial temporal이 된다고 강의록에 있으나 수업 때 요골동맥 강조, 시험 후 피드백에서 답 확인.',[],JJ),
(P,'shk-pcwp',2018,'객2',C18+'상기 환자의 monitoring에서 Left atrial pressure를 측정할 수 있고 left vent.end-diastolic pressure 및 volume을 반영할 수 있는 방법은?',
 ['Direct arterial blood pressure','CVP(central venous pressure)','PCWP(pulmonary capillary wedge pressure)','Arterial blood gas analysis','Pulse oxymeter'],[3],'강의록 33p PCWP: LA pressure와 거의 일치, pulmonary venous pr·LVEDP 및 volume 반영, volume replacement 시 CVP보다 이점, Swan-Ganz catheter.',[],JJ),

(P,'shk-uo',2017,'객20',C17P+'19번의 처치가 잘 되었는지 판단하는 기준은?',
 ['맥박수','동맥혈압','소변량','산소포화도','혈중 이산화탄소 농도'],[3],'매년 출제·강조. '+_UO,[],JJ),
(P,'shk-uo',2016,'객20',C16+'이 환자에게 19번의 처치를 시행한 후, 다음과 같은 소견이 관찰되었다. 환자의 수액공급이 충분한지를 판정하는 가장 좋은 임상적인 지표는?',
 ['맥박이 1분당 80회','호흡수가 분당 24회','혈압이 120/70mmHg','pH 7.45','소변양이 시간 당 50mL'],[5],'매년 출제되는 K야마. '+_UO,[],JJ),
(P,'shk-uo',2015,'객46',C15+'상기 환자에게 2000ml 수액(Hartmann’s solution)을 공급하고 다음과 같은 소견이 관찰되었다. 환자의 수액공급이 충분한지를 판정하는 가장 좋은 임상적인 지표는?',
 ['맥박 분당 80회','호흡수 분당 24회','소변양 시간당 50mL','체온 37.5℃','혈압 120/90mmHg'],[3],'교수님이 매우 강조하신 내용. '+_UO,[],JJ),
(P,'shk-uo',2013,'객53',"교통사고 후 응급실에 도착한 환자의 혈압이 90/60mmHg이었다. 이 환자에게 2000ml 수액(hartman 's solution)을 공급하고 나서 혈압이 120/70 mmHg로 되었다. 다음 중 이 환자의 수액공급이 충분한지를 판정하는 가장 좋은 임상적인 지표는?",
 ['맥박이 1분당 80회','호흡수가 분당 24회','소변양이 시간당 50ml','체온이 37.5 C','중심정맥압(CVP) 2mmHg'],[3],_UO,['학습지 정답 상자 번호는 「객65」로 표기(객53의 상자)'],JJ),
(P,'shk-uo',2012,'객65',"교통사고 후 응급실에 도착한 환자의 혈압이 90/60mmHg이었다. 이 환자에게 2000ml 수액(hartman 's solution)을 공급하고 나서 혈압이 120/70 mmHg로 되었다. 다음 중 이 환자의 수액공급이 충분한지를 판정하는 가장 좋은 임상적인 지표는?",
 ['맥박이 1분당 80회','호흡수가 분당 24회','소변양이 시간당 50ml','체온이 37.5 C','중심정맥압(CVP) 2mmHg'],[3],'hemorrhagic shock 소생: 수액 2 L(소아 20 mL/kg), 수혈, 지혈 – 수액요법 적절성 평가는 소변량. '+_UO,[],JJ),
(P,'shk-uo',2011,'객27',"교통사고를 당한 후 응급실에 도착한 환자의 혈압이 90/60mmHg이었다. 이 환자에게 200ml 수액(Hartmann's solution)을 공급하고 나서 혈압이 120/70mmHg로 되었다. 다음 중 이 환자의 수액공급이 충분한지를 판정하는 가장 좋은 임상적인 지표는 ?",
 ['맥박이 1분당 95회','호흡수가 분당 25회','소변양이 시간당 60ml','체온이 37.5도','중심정맥압(CVP) 2mmHg'],[3],'참고: 정연준 교수님 강의록 ppt35. '+_UO,['담당교수님 칸 없음(참고: 정연준 교수님 강의록)'],NA),

(P,'shk-cvp12',2017,'객22',C17P+'위 환자가 호흡곤란 증세가 보여서 동맥혈검사를 했다. Ph7.35, Hco3- 22, Po2 50mmHg, PCo2 50mmHg의 수치를 보였다. 검사 후 Ventilation support를 시행했는데도 중심정맥압은 12mmHg였다. 이런 현상이 일어난 이유에 해당하지 않는 것은?',
 ['수액량이 부족하기 때문이다.','Ventilator 문제이다.','기흉 때문이다.','심낭압전 때문이다.','영점조절을 잘못했기 때문이다.'],[1],'정상 CVP 1–8 mmHg(5±2 cmH2O), 12 cmH2O 이상은 우심 기능부전. CVP 상승: hyperdynamic septic shock, cardiogenic shock, PE, volume overload, ventilator 부착, 복압 상승, mediastinal compression, flail chest, hydrothorax, pneumothorax, 영점 오류(심낭압전은 강의록엔 없고 구글링). 수액 부족이면 CVP는 낮아짐.',[],JJ),

(P,'shk-brady',2016,'객22','평소에 부정맥이 있던 65세 환자가 대장암 수술 후 맥박이 40회/min으로 떨어지고 혈압은 90/60mmHg였다. 가장 먼저 투여해야 할 약물은?',
 ['Atropine','Isoproterenol','dopamine','Epinephrine','norepinephrine'],[1],_BRADY,[],JJ),
(P,'shk-brady',2015,'객48','평소에 arrythmia가 있던 65세 환자가 대장암 수술 후 맥박이 40회/min으로 떨어지고 혈압은 90/60mmHg였다. 가장 먼저 투여해야 할 약물은?',
 ['Atropine','Isoproterenol','dopamine','Epinephrine','norepinephrine'],[1],_BRADY,[],JJ),
(P,'shk-brady',2012,'객63','평소에 arrhythmia가 있던 65세 환자가 EKG 모니터링 도중 맥박이 40회/min으로 떨어지고 혈압은 90/60mmHg였다. 가장 먼저 투여해야할 약물은?',
 ['Atropine','Isoproterenol','Dopamine','Epinephrine','Norepinephrine'],[1],'복원자 풀이: 저혈압보다 부정맥(서맥) 교정이 우선 – chronotropic agents: atropine 1st, isoproterenol 2nd for bradycardia. '+_BRADY,[],JJ),

(P,'shk-tx16',2016,'객26','쇼크환자에 대한 치료 중 옳은 것은?',
 ['hyperlac~~~를 피하기 위해 생리식염수 사용','수액투여에 앞서 혈관수축제를 투여','colloide는 치료에 도움되지 않음','혈관수축제로는 도파민이 적합','심근 수축제는 사용이 불필요'],[3],'정연준 교수님 파트인데 강의록에서 찾기 힘듦 – 해설강의 때 콜로이드는 치료에 도움이 되지 않는다고 말씀.',['담당교수님 칸 비어 있음(참고: 정연준PF Shock 강의록)'],JJ),
(P,'shk-sirs',2016,'객28','성인 전신염증반응증후군(SIRS)의 criteria이다. 옳지 않은 것은?',
 ['체온: < 36℃ 또는 > 38℃','심박수: 90회/분 이상','호흡수: 20회/분 이상(PCO2 < 32mmHg)','백혈구: <4,000 또는 >12,000/mm3','혈당 : >120 mg/dL (당뇨가 없을 때)'],[5],'SIRS: 체온 >38 또는 <36℃, HR >90, RR >20 또는 PaCO2 <32 mmHg, WBC >12,000 또는 <4,000 또는 >10% immature(band) – 혈당 항목 없음.',['학습지 정답 상자 번호는 「객17」로 표기(객28의 상자), 담당 칸 비어 있음(참고: 정연준PF Shock 강의록)'],JJ),
(P,'shk-sirs',2010,'주5','systemic inflammatory response syndrome이라고 할 수 있는 criteria를 기술하시오',[],[],'정답(2개 이상): 체온 38℃ 이상 혹은 36℃ 이하 / HR >90 / RR >20 혹은 PaCO2 <32 mmHg / WBC >12,000 또는 <4,000 또는 >10% immature(band).',['참고: 정연준 교수님 shock 강의록 13p(담당교수님 칸 없음)'],NA),

(P,'shk-septic',2015,'객49','대장암으로 전위전방 절제술 (low anterior resection)을 받은 65세 남자 환자가 수술 후 5일째 고열에 오한, 빈맥이 나타나고 혈압이 80/60 mmHg 이었다. 환자의 피부는 따뜻하고 홍조를 띠고 있었다. 다음 중 이 환자의 상태로 가장 의심 할 만한 것은?',
 ['hypovolemic shock','neurogenic shock','cardiogenic shock','septic shock','anaphylactic shock'],[4],'거의 매년 나오는 야마(Shock ppt 70, septic shock 66–80). '+_SEPT,[],JJ),
(P,'shk-septic',2014,'객42','위암으로 근치적 위아전절제술(radical subtotal gastrectomy)을 받은 65세 남자 환자가 수술 후 5일째 고열에 오한, 빈맥이 나타나고 혈압이 80/60 mmHg 이었다. 환자의 피부는 따뜻하고 홍조를 띠고 있었다면 다음 중 이 환자의 상태로 가장 의심 할 만 한 것은?',
 ['hypovolemic shock','neurogenic shock','cardiogenic shock','early septic shock','late septic shock'],[4],'Late septic shock(refractory, hypodynamic): 치료 지연·부적합·무반응 시 – 심한 저혈압·혈관수축, PVR↑ → CO↓. '+_SEPT,[],JJ),
(P,'shk-septic',2013,'객56','위암으로 근치적 위아전절제술 (radical subtotal gastrectomy)을 받은 65세 남자 환자가 수술 후 5일째 고열에 오한, 빈맥이 나타나고 혈압이 80/60 mmHg 이었다. 환자의 피부는 따뜻하고 홍조를 띠고 있었다면 다음 중 이 환자의 상태로 가장 의심 할 만 한 것은?',
 ['hypovolemic shock','neurogenic shock','cardiogenic shock','septic shock','anaphylactic shock'],[4],'임상의학입문4 12년 2차 #66과 같음. '+_SEPT,[],JJ),
(P,'shk-septic',2012,'객66','위암으로 근치적 위아전절제술(radical subtotal gastrectomy)을 받은 65세 남자 환자가 수술 후 5일째 고열에 오한, 빈맥이 나타나고 혈압이 80/60 mmHg 이었다. 환자의 피부는 따뜻하고 홍조를 띠고 있었다면 다음 중 이 환자의 상태로 가장 의심 할 만 한 것은?',
 ['hypovolemic shock','neurogenic shock','cardiogenic shock','septic shock','anaphylactic shock'],[4],_SEPT,[],JJ),
(P,'shk-septic',2011,'객28','대장암으로 저위전방절제술(low anterior resection) 수술을 받은 60세 남자 환자가 수술 후 5일째 고열에 오한, 빈맥이 나타나고 헐압이 80/60mmHg 이었다. 환자의 피부는 따뜻하고 홍조를 띠고 있었다면 다음 중 이 환자의 상태로 가장 의심할 만한 것은?',
 ['hypovolemic shock','neurogenic shock','cardiogenic shock','septic shock','anaphylactic shock'],[4],'정연준 교수님 ppt 71. '+_SEPT,['담당교수님 칸 없음(참고: 정연준 교수님 ppt)'],NA),

(P,'shk-neuro',2015,'객50','30세 남자 환자가 스키를 타다 목에 부상을 입고 응급실로 내원하였다. 내원 당시 혈압이 80/60mmhg 이었고 사지의 피부는 건조하고 따뜻한 소견을 보였다. 단순 흉부 방사선검사와 복부초음파에서 특별한 소견은 보이지 않았다. 하트만용액을 2리터 이상 빠르게 주입하였으나 혈압이 상승되지 않았다. 적절한 조치는?',
 ['교질액 수액의 투여','혈액제재 투여','norepinephrine 투여','digitalis 투여','steroid 투여'],[3],'출혈 소견(x-ray·US) 없고 저혈압 + dry & warm skin → neurogenic shock, 수액으로 빨리 교정 안 되면 vasoconstrictor. '+_NEU,[],JJ),
(P,'shk-neuro',2014,'객41','25세 남자환자가 3m 높이에서 떨어져서 응급실에 내원하였다. 당시 혈압은 90/50mmHg, 맥박 90회/분, 호흡수 25회/분, 의식은 정상, 배꼽하부에 감각이 없었고 하지 피부는 건조하고 따뜻하였다. 생리식염수 2L를 빠르게 주입하였으나 혈압이 상승되지 않았다. 다음 처치로 적절한 조치는 무엇인가?',
 ['아트로핀(atropine) 투여','도파민(dopamine) 투여','디지탈리스(digitalis) 투여','스테로이드(steroid) 투여','노르에피네프린(norepinephrine) 투여'],[5],'13-2차 57번, 12-2차 67번과 유사. '+_NEU,[],JJ),
(P,'shk-neuro',2013,'객57','30세 남자 환자가 스키를 타다 목에 부상을 입고 응급실로 내원하였다. 내원 당시 혈압이 80/60mmhg 이었고 사지의 피부는 건조하고 따뜻한 소견을 보였다. 단순 흉부 방사선검사와 복부초음파에서 특별한 소견은 보이지 않았다. 하트만용액을 2리터 이상 빠르게 주입하였으나 혈압이 상승되지 않았다. 적절한 조치는?',
 ['교질액 수액의 투여','혈액제재 투여','norepinephrine 투여','digitalis 투여','steroid 투여'],[3],'13년도 shock 강의록 ppt 84. Vasoconstrictor 적응증: neurogenic shock 필수적, cardiogenic 간혹, hypovolemic·traumatic은 지혈·수액 후. '+_NEU,[],JJ),
(P,'shk-neuro',2012,'객67',"55세 남자가 척추 마취하에서 서혜부탈장교정술을 받던 중 갑자기 혈압이 80/40mmHg, 맥박 130/min의 소견을 보였다. Hartmann's solution을 1리터 이상 빠르게 주입하였으나, 혈압이 상승되지 않았다. 적절한 조치는?",
 ['교질액 수액의 투여','혈액제재 투여','norepinephrine 투여','digittalis 투여','steroid 투여'],[3],'척추마취 중 생긴 neurogenic shock(anesthetics 사용 여부 확인 – 교수님이 spinal anesthetics 언급), 수업 중 vasoconstrictor로 norepinephrine 언급. '+_NEU,[],JJ),
(P,'shk-neurotx',2011,'객29','25세 남자 환자가 스키를 타다 목에 부상을 입고 응급실로 내원하였다. 내원 당시 혈압이 80/60mmHg 였고 사지의 피부는 dry, warm, pink 소견을 보였다.\n이 환자의 상태에서 치료 방법 중 적당하지 않은 것은?',
 ['혈액 투여 고려','epinephrine 투여',"Trendelenburg's position",'적당한 ventilation과 oxygenation','Hypothermia 방지'],[1],'정연준 pf. shock ppt 86. '+_NEU,['담당교수님 칸 없음(참고: 정연준 교수님 ppt)'],NA),

(P,'shk-def',2012,'객62','쇼크(shock)을 정의할 때 기전으로 가장 적절한 것은?',
 ['hypotension','inadequate blood volume','falling right atrial pressure','inadequate tissue perfusion','reduction in cardiac output'],[4],'shock: tissue hypoxia 또는 vital organ으로의 inadequate blood flow, 영양소 대사 불능으로 생기는 syndrome – 단순 저혈압이 아님. 99년도 야마.',['학습지 정답 상자 번호는 「객17」로 표기(객62의 상자)'],JJ),
(P,'shk-biochem',2012,'객64','다음 중 쇽(shock) 환자에서 볼 수 있는 생화학적 변화로 볼 수 없는 것은?',
 ['음성 질소 평형 (negative introgen balance)','간과 근육에서 glycogenolysis','insuline 생산 및 action의 항진','고칼륨증 (hyperkalemia)','혐기성'],[3],'hypoxia → anaerobic metabolism↑, 간·근육 glycogen·protein 분해↑ → hyperglycemia, fatty acid 이용↓ → cell destruction(고칼륨, 음성 질소 평형). insulin 항진은 반대 작용.',['⑤ 선지는 「혐기성」까지만 복원'],JJ),
(P,'shk-biochem',2011,'객26','다음 중 쇽(shock)환자에서 볼 수 있는 생화학적 변화로 볼 수 없는 것은?',
 ['음성 질소 평형 (negative nitrogen balance)','간과 근육에서 glycogenolysis 족진','insuline 생산 및 action 의 항진','고칼룝증 (hyperkalemia)','혐기성(anaerobic) 대사의 증가'],[3],'정연준 pf. p.37–41. 복원자: 「좀 아리까리하지만 과감하게 3번」.',['담당교수님 칸 없음(참고: 정연준 교수님 강의록)'],NA),
(P,'shk-surg',2011,'객24','쇽(shock)의 분류 중 외과에서 가장 흔히 발생한 쇽의 원인은?',
 ['hypovolemic shock','neurogenic shock','cardiogenic shock','septic shock','anaphylactic shock'],[1],'정연준 교수님 강의록 7p에 그대로 – 외과에서 가장 흔한 shock은 hypovolemic shock.',['담당교수님 칸 없음(참고: 정연준 교수님 강의록)'],NA),
(P,'shk-dopa',2011,'객25','다음 vasoactive drugs 중에서 용량에 따라 inotropic, vasoconstrictor 및 vasodilator activity를 볼 수 있는 약물은?',
 ['dobutamine','dopamine','epinephrine','norepinephrine','vasopressin'],[2],'pf.정연준 shock ppt 52슬라이드 표: dopamine very low dose 1–4(dopaminergic, vasodilator) / low dose 5–10(β1, inotropic) / high dose >10(α, vasoconstrictor). epinephrine은 inotropic·vasoconstrictor(용량별)뿐.',['담당교수님 칸 없음(참고: 정연준 교수님 ppt)'],NA),
(P,'shk-svo2',2010,'객65','항상 Venous oxygen content의 증가를 보이는 shock은 다음 중 어느 것인가?',
 ['Anaphylactoid shock','Hemorrhagic shock','Cardiogenic shock','Neurogenic shock','Septic shock'],[5],'Septic shock: primary cellular defect로 O2 이용 억제 + 혈관 확장 → A-V O2 difference narrow → venous blood 산소 농도 항상 높음.',['담당교수님 칸 없음(참고: 정연준 교수님 강의록)'],NA),
(P,'shk-headinj',2010,'주3','head injury와 hypovolemic shock이 공존된 경우, 혈압과 맥박수는 어떻게 변하는가?',[],[],'정답: 혈압 감소, 맥박수 감소(정연준 교수님 강의록 Diagnosis of hypovolemic shock: head injury와 shock 공존 시 BP↓ pulse↓, head injury만이면 BP↑ pulse↓ – Cushing).',['담당교수님 칸 없음(참고: 정연준 교수님 강의록)'],NA),
(P,'shk-sepsisdef',2010,'주6','sepsis의 정의를 간단히 기재하시오.',[],[],'정답(학습지): SIRS의 criteria가 있고 infection의 focus가 확실히 규명된 경우(정연준 교수님 shock p.13). SIRS 원인: infection 및 burn·aspiration pneumonia·pancreatitis 등 sterile insult.',['🔎 현재(Sepsis-3) 정의: 감염에 대한 조절되지 않은 숙주 반응으로 생긴 생명을 위협하는 장기 기능장애(정태오 강의록 Sepsis-3, 신현백 강의록 p.11)'],NA),
(P,'shk-cardio',2010,'주7','손상환자에서 cardiogenic shock이 공존된 경우, fluid infusion시에 hypovolemic shock과 감별이 되는 임상소견은 무엇인가?',[],[],'정답: fluid infusion 시 distended neck vein이 출현하고 shock의 소견이 계속된다(정연준 교수님 Shock 강의록 19쪽).',['담당교수님 칸 없음(참고: 정연준 교수님 강의록)'],NA),
]
