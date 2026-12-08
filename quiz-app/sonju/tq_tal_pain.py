# 탈야 – 12/8 두아람 「수술 후 통증치료」(43쪽) 중 강조 표시(★·TY·냄·빨간 글씨·손글씨 「시험」) 없이 강의록에 나와 있을 뿐인 슬라이드(슬라이드마다 고르게).
# 강의록 글자층 전부 + 페이지 이미지 p.1–43 전부 확인(12/8). 사실·숫자는 강의록 그대로.
# 영역 '탈야'(빌드가 그대로 둠). 키 tl-pain-01… 순서대로 자동 번호. 정답은 항상 1번 자리(빌드가 섞음).
# 강조 쪽(★ p.5·9·14·15·17·21·22·31·32·36·37·38·43, TY·냄 p.6·9·15·17·28·29·31)은 q29_pain·tq_star_pain 티야 – 여기서는 그 쪽의 「강조 안 된 줄」만 씀(쪽 번호에 표시).
_n = [0]
def K():
    _n[0] += 1
    return 'tl-pain-%02d' % _n[0]
_ST = {'5', '6', '9', '14', '15', '17', '21', '22', '28', '29', '31', '32', '36', '37', '38', '43'}
def T(p, t=None):
    e = any(x in _ST for x in p.split('·'))
    return '강의록 「수술 후 통증치료」 p.' + p + ' (탈야: 강조 표시 ' + ('있는 쪽의 강조 안 된 줄' if e else '없음') + ')' + (' · STT 12/8 1교시(두아람) 약 ' + t if t else '')
Z = '탈야'
TQ = {'q29_pain': [
# ── p.2·4 학습목표·개요
(Z,K(),'강의록 「수술 후 통증치료」의 학습 목표로 제시된 것이 아닌 것은?',
 ['암성 통증의 WHO 5가지 투여 원칙을 설명한다','수술 후 통증의 특성을 이해한다','수술 후 통증 조절의 중요성에 대해 이해한다','수술 후 통증의 평가도구 및 평가법에 대해 설명한다','자가통증조절의 개념과 방법에 대해 이해한다'],1,
 '강의록 p.2 학습 목표: 1. 수술 후 통증의 특성 2. 수술 후 통증 조절의 중요성 3. 수술 후 통증의 평가도구 및 평가법 4. 자가통증조절의 개념과 방법. p.3 선수 학습: 통증의 정의와 병태생리학적 분류.',
 ['정답 – 학습 목표에 없음(학습지 손지선 강의 내용).','p.2 1.','p.2 2.','p.2 3.','p.2 4.'],T('2·3')),
# ── p.7 Biopsychosocial model 그림
(Z,K(),'강의록 「Biopsychosocial model of pain」 그림에서 심리적 요인(Psychological factors)에 든 것은?',
 ['Catastrophizing(파국화)·Pain coping·Mood/affect·Gender roles','Genetics·Pain modulation·Nociception·Brain function','Cultural factors·Social environment·Discrimination·Economic factors','Nociception·Pain·Suffering·Pain behavior','Transduction·Transmission·Modulation·Perception'],1,
 '강의록 p.7 그림: Biological factors – Genetics, Pain modulation, Nociception, Brain function / Social factors – Cultural factors, Social environment, Discrimination, Economic factors / Psychological factors – Mood/affect, Catastrophizing, Pain coping, Gender roles. 오른쪽: 정서적·정신과적 요인, 종교적 요인, 인지·사회심리학적 요인. STT 약 05:30.',
 ['정답 – p.7.','생물학적 요인.','사회적 요인.','Loeser 모델(p.6).','통증 전달 과정 단계(p.34).'],T('7','05:30')),
# ── p.8 첫 줄 – physiologic vs pathologic(강조는 네 번째 줄)
(Z,K(),'수업에서 담석의 담낭통·위염의 통증처럼 병원에 가게 하는 「warning sign」 역할의 통증을 부른 이름은?',
 ['생리적 통증(physiologic pain)','병적 통증(pathologic pain)','만성 통증(chronic pain)','신경병성 통증(neuropathic pain)','통각가소성 통증(nociplastic pain)'],1,
 '강의록 p.8 Physiologic vs pathologic pain(첫 줄). STT 약 07:25 「GB 스톤 … 담낭통이 생기지 않으면 담낭이 터질 때까지 내가 모를 거잖아 … 인체에 어떤 방어적인 작용을 하는 통증 … warning sign을 주는 통증 … physiologic한 pain … 만성적인 통증 자체가 … 질병이 되는 것 … pathologic pain」, 약 06:27 「이거는 듣기만 하되」.',
 ['정답.','통증 자체가 질병인 것.','시간에 따른 분류.','신경계 손상.','2025 강의에 추가된 개념(노시플라스틱).'],T('8','06:27–07:25')),
# ── p.10 Ascending pathway 그림(인쇄 빨간 이름표는 tq_star_pain)
(Z,K(),'강의록 「Ascending nociceptive pathway」 그림에서 통증이 대뇌로 올라가는 경로 순서로 옳은 것은?',
 ['통각수용기 → 말초신경(감각) → 척수 후각 → 척수시상로 → 시상 → 체성감각피질','통각수용기 → 척수시상로 → 말초신경 → 척수 후각 → 시상 → 체성감각피질','시상 → 척수시상로 → 척수 후각 → 말초신경 → 통각수용기','통각수용기 → 시상 → 척수 후각 → 말초신경 → 체성감각피질','척수 전각 → 말초 운동신경 → 통각수용기 → 시상'],1,
 '강의록 p.10 그림: 유해자극(Noxious stimuli) → 통각수용기(Peripheral nociceptor) → 말초신경-감각(Primary afferent neuron) → 척수(Dorsal ganglion, synapse) → 척수시상로 → Thalamus(sensory relay center) → Somatosensory cortex(locate pain) / Limbic system(emotional response), Hypothalamus(stress response), Reticular formation(awareness, alert). Primary afferent neurons conduct encoded signals to neurons in the dorsal horn.',
 ['정답 – p.10.','순서 뒤바뀜.','하행 순서.','순서 뒤바뀜.','운동 경로.'],T('10','13:31')),
# ── p.11 Descending pathway
(Z,K(),'강의록 「Descending antinociceptive pathway (pain modulation)」 그림에 나온 구조물이 아닌 것은?',
 ['Substantia nigra(흑질)','Periaqueductal gray matter(중뇌)','Locus ceruleus(교뇌)','Nucleus raphe-magnus(연수)','Dorsolateral funiculus(척수)'],1,
 '강의록 p.11 그림: Midbrain – Periaqueductal gray matter / Pons – Locus ceruleus / Medulla – Nucleus raphe-magnus / Dorsolateral funiculus / Dorsal root ganglion cell / Spinal cord. STT 약 13:31 「디센딩 패스웨이 … Pain modulation 통증을 조절한다는 뜻이에요」.',
 ['정답 – 그림에 없음.','p.11.','p.11.','p.11.','p.11.'],T('11','13:31')),
# ── p.16 평가해야 할 요소
(Z,K(),'강의록 「Part 1. 통증의 평가」에서 평가해야 할 요소 6가지에 들지 않는 것은?',
 ['통증 유발 검사실 수치(laboratory value)','위치(location)','양상(nature)','지속시간(duration)과 간격(interval)','악화 또는 완화요인(aggravating or relieving factor)'],1,
 '강의록 p.16: 1) 위치(location) 2) 양상(nature) 3) 강도(intensity) 4) 지속시간(duration) 5) 간격(interval) 6) 악화 또는 완화요인. STT 약 18:01 「어디가 아프고 어떤 게 아프고 얼마나 아프고 … 간격은 … 어떤 거 할 때 더 아프고 … charting의 기본 요소」.',
 ['정답 – 통증 평가용 실험실 검사는 없음(p.14).','p.16 1).','p.16 2).','p.16 4)·5).','p.16 6).'],T('16','18:01')),
# ── p.18–19 강도 – Medical recording
(Z,K(),'「많이 아파요 / 참을만큼 아파요 / 조금 아파요」 같은 환자 표현을 그대로 쓰지 않고 통증 평가 도구로 수치화하는 이유로 수업에서 설명한 것은?',
 ['다른 의료진이 보더라도 객관적으로 평가·소통할 수 있게 하려고','환자의 주관적 표현이 항상 과장되어 있어서','통증 점수로 진통제 용량을 자동으로 정하려고','혈액 검사 결과와 맞춰 보려고','법적으로 언어 표현은 기록할 수 없어서'],1,
 '강의록 p.18 「얼마나 아픈가요? 많이 아파요/참을만큼 아파요/조금 아파요/안아파요 → Medical recording??」, p.19 약물복용·치료 후 얼마나 완화되었나요?, p.20 통증의 정도를 객관적으로 평가할 수 있도록 정량화·수치화. STT 약 22:23 「다른 사람이 본다거나 다른 의료진이 본다거나 할 때 좀 더 객관적인 방법」, 약 47:17 「평가를 객관적으로 잘 해 가지고 서로 의료진과의 소통」.',
 ['정답.','강의록에 없음.','강의록에 없음.','통증 평가 실험실 검사는 없음.','강의록에 없음.'],T('18·19·20','22:23')),
# ── p.20 평가 도구 목록
(Z,K(),'통증 강도(intensity) 평가 도구와 한글 이름의 연결로 옳지 않은 것은?',
 ['VRS(Verbal rating scale) – 시각 통증 등급','VAS(Visual analog scale) – 시각 통증 등급','NRS(Numeric rating scale) – 숫자 통증 등급','VRS(Verbal rating scale) – 언어 통증 등급','FRS(Face pain rating scale) – 얼굴 통증 등급'],1,
 '강의록 p.20: 시각 통증 등급(VAS), 숫자 통증 등급(NRS), 언어 통증 등급(VRS), 얼굴 통증 등급(FRS)(VAS·NRS 초록 밑줄).',
 ['정답(틀린 연결) – VRS는 언어 통증 등급.','p.20.','p.20.','p.20.','p.20.'],T('20','22:23')),
# ── p.25 기록
(Z,K(),'통증의 변화를 기록하는 방법으로 강의록에 든 예로 옳은 것은?',
 ['「7/10 → 4/10」처럼 pain score를 그대로 기록하거나 「시술 후 70% 감소함」처럼 감소 정도를 기록','「많이 좋아졌어요」처럼 환자 표현만 그대로 기록','「통증 약간 감소」처럼 의사의 인상만 기록','통증 점수는 기록하지 않고 진통제 투여 시각만 기록','「시술 후 70% 감소함」은 「시술 후 70% 잔존하는 통증」과 같은 뜻으로 기록'],1,
 '강의록 p.25: 1) Pain score를 있는 그대로 기록 ex) 7/10 → 4/10 2) Pain intensity reduction 정도를 기록 ex) 시술 후 70% 감소함 / 시술 후 30% 잔존하는 통증. STT 약 25:10 「7.4점 표현하기도 하고 … 몇 프로 감소했다 … 객관적으로」.',
 ['정답.','p.19 표현 – 수치화 필요.','객관적 기록 아님.','강의록에 없음.','70% 감소 = 30% 잔존 – 숫자 함정.'],T('25','25:10')),
# ── p.28 Regional·Others 열
(Z,K(),'강의록 「Multimodal approach」 표에서 「Others」 칸에 든 방법이 아닌 것은?',
 ['Continuous epidural analgesia','Trans cutaneous electrical nerve stimulation(TENS)','Acupuncture','Exercise/activity','Psychological approach'],1,
 '강의록 p.28: Systemic analgesics(Opioid, Non-opioid – NSAIDs·Acetaminophen·Anticonvulsant·Anesthetics) / Regional analgesic technique(Single dose neuraxial opioids, Continuous epidural analgesia, Peripheral regional analgesia, Intraarticular and local infiltration analgesia) / Others(TENS, Acupuncture(침술), Exercise/activity, Psychological approach). STT 약 32:07 「침술 요법이나 … 루틴하게 하지는 않지만 … 심리적인 서포트」.',
 ['정답 – Regional analgesic technique 칸.','Others.','Others.','Others.','Others.'],T('28','31:13–32:07')),
# ── p.29 진통보조제·기타 / 중추성
(Z,K(),'진통보조제와 기타 약물에 대한 강의록·수업 내용으로 옳은 것은?',
 ['TCA 같은 항우울제는 특히 만성통증에서 진통 효과가 있다','Nefopam은 기전이 명백히 밝혀진 NSAIDs 계열 약이다','Gabapentin은 스테로이드 계열 진통보조제다','Ketamine·dexmedetomidine은 약한 마약성 진통제다','Dexamethasone은 항경련제 계열 진통보조제다'],1,
 '강의록 p.29 진통보조제 – 항우울제(TCAs, SNRI, 파랑 「만성통증」), 항경련제(Gabapentin, carbamazepine), 스테로이드(Dexamethasone, prednisolone, hydrocortisone) / 기타 Ketamine, dexmedetomidine / 중추성 진통제 Nefopam(파랑 「기전 명확X」). STT 약 34:00 「네포팜 … 중추에 작용 … 기전이 명백히 밝혀진 약은 아닙니다」, 약 35:33 「TCA … 진통효과가 있습니다」.',
 ['정답.','중추성 진통제, 기전 불명확.','항경련제.','기타(마취제) – 마약성 아님.','스테로이드.'],T('29','34:00–36:26')),
# ── p.30 WHO 사다리
(Z,K(),'WHO 3단계 진통제 사다리에서 2단계(moderate pain)의 약물 조합은?',
 ['약한 마약 ± 비마약성 진통제 ± 진통보조제','비마약성 진통제 ± 진통보조제','강한 마약 ± 비마약성 진통제 ± 진통보조제','강한 마약 단독','약한 마약 + 강한 마약'],1,
 '강의록 p.30 그림 5. WHO 3단계 진통제 사다리: 1단계 mild pain – 비마약성 진통제 ± 진통보조제 / 2단계 moderate pain – 약한마약 ± 비마약성 진통제 ± 진통보조제 / 3단계 severe pain – 강한마약 ± 비마약성 진통제 ± 진통보조제. STT 약 36:26–37:18 「진통제 사다리라는 개념 … 약한 통증일 때는 … 오피오이드 쓰지 않고 … 단계가 좀 올라갈수록」.',
 ['정답.','1단계.','3단계.','사다리에 없음.','사다리에 없음.'],T('30','36:26–37:18')),
# ── p.33 Opioid receptor 표
(Z,K(),'강의록 opioid receptor 표에서 Mu(μ) 2 수용체의 기능으로 적힌 것이 아닌 것은?',
 ['Spinal analgesia(척수 진통)','Sedation','Respiratory depression','Pruritus','Urinary retention'],1,
 '강의록 p.33: Mu 1 – analgesia / Mu 2 – sedation, vomiting, respiratory depression, pruritus, euphoria, anorexia, urinary retention, physical dependence / Kappa – analgesia, sedation, dyspnea, psychomimetic effects, miosis, respiratory depression, euphoria, dysphoria / Delta – analgesia, spinal analgesia.',
 ['정답 – Delta 칸.','Mu 2.','Mu 2.','Mu 2.','Mu 2.'],T('33')),
# ── p.40–41 Regional analgesic technique(국소마취제 빨간 글씨는 tq_star_pain)
(Z,K(),'수술 후 부위 진통(regional analgesic technique)으로 수업에서 예로 든 것의 연결로 옳은 것은?',
 ['무릎 수술 – 대퇴신경 차단(femoral nerve block)','발 수술 – 상완신경총 차단(brachial plexus block)','무릎 수술 – 상완신경총 차단','어깨 수술 – 좌골신경 차단(sciatic nerve block)','무통분만 – 대퇴신경 카테터'],1,
 '강의록 p.40: 수술적 손상 또는 절개 부위에 해당하는 국소부위 / 관련한 말초신경(상완신경, 좌골/대퇴 신경) / 경막외 카테터를 통한 블록, p.41 사진(창상 카테터, 목 부위 카테터, epidural space). STT 약 31:13 「무릎 수술했다 그럴 때 페모랄 너브블락 … 발 수술 … 사이아틱 너브블락 … TKR … intraarticular」, 약 46:24 「무통분만이 … 에피듀랄 … 브라키알 … 카테터를 넣어가지고 지속적으로」.',
 ['정답.','발 수술은 좌골신경.','무릎은 대퇴신경.','어깨는 상완신경총.','무통분만은 경막외 카테터.'],T('40·41','31:13 · 46:24')),
# ── p.42 환자/가족 교육
(Z,K(),'강의록 「환자/가족 교육」 내용으로 옳지 않은 것은?',
 ['모든 환자에게 같은 내용의 표준화된 교육만 한다','환자 및 환자 가족의 특성에 맞춘 개별화된 교육','통증 조절에 대한 여러 option 제시','통증치료의 계획과 목표를 자세히 기록','제공된 진통요법의 효과를 기록하고 계획 조정'],1,
 '강의록 p.42: 환자 및 환자 가족의 특성에 맞춘, 개별화된 환자 교육 / 통증 조절에 대한 여러 option 제시 / 통증치료의 계획과 목표를 자세히 기록 / 제공된 진통요법에 대한 효과를 기록, 이에 따른 계획 조정 / 사회심리적 지지.',
 ['정답(틀린 설명) – 개별화된 교육.','p.42.','p.42.','p.42.','p.42.'],T('42','47:17')),
]}
