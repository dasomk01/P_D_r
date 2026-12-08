# 티야방 문서(손주술 티야방 – 손지선·신진용·오영민·이내호 탭) 티야 항목 중 앱에 같은 사실을 묻는 카드가 없던 것만 새 티야 카드로(근거: 문서의 [TY]·교수님 강조 멘트, 사실은 강의록·STT와 대조).
T = '티야'
def SRC(who, pg, ment): return '[티야방] 손주술 티야방 문서 ' + who + ' p.' + pg + ' · ' + ment
SJ1 = '12/04(금) 1교시 주은서'
SJ2 = '12/04(금) 2교시 김수아'
SY = '12/03(목) 1교시 김유연'
OY = '11/30(월) 1교시 이종은'
LN = '11/30 4교시 김원재'

TQ = {
'q26_preop': [
(T,'tb2-sjs-01','마취통증의학과 업무영역 중 「중환자관리」에 대해 손지선 교수님이 「핵심 키워드」라고 한 것은?',
 ['진통·진정(sedation) 깊이 조절과 섬망 관리','수액·전해질 균형과 신기능 유지','ABC(Airway·Breathing·Circulation) 관리','병원 감염 관리와 항생제 선택','영양 공급과 조기 재활 치료'],3,
 'ICU 환자와 병실 환자의 차이는 인공호흡기가 필요한가이고, 환기에 익숙한 마취과가 중환자 관리를 맡아 왔다 → 핵심은 ABC 관리. 나머지 보기도 중환자 진료에 들어가지만 교수님이 「핵심 키워드」로 꼽은 것은 아니다. 마취 자체도 「마취제 투여 + 생명 유지(ABC)」가 마취과의 역할(강의록 p.4).\n근거: 티야방 문서(주은서) p.2–3(강의록) · 교수님: 「중환자 관리라는 업무 영역의 핵심 키워드는 결국은 ABC 관리예요」(약 01:58).',
 ['ICU에서 하는 일이지만 핵심 키워드로 꼽지 않음.','중환자 관리의 일부일 뿐.','정답 – 인공호흡기·기도·순환 관리 = 마취과가 익숙한 영역.','핵심 키워드 아님.','핵심 키워드 아님.'],
 SRC(SJ1,'2–3','교수님 「중환자 관리 … 핵심 키워드는 결국은 ABC 관리」'),[]),
(T,'tb2-sjs-02','강의록·수업(⭐)에서 정의한 저산소혈증(hypoxemia)의 기준으로 옳은 것은?',
 ['PaO2 60 mmHg 미만 또는 SpO2 90% 미만','PaCO2 45 mmHg 초과','PaO2 100 mmHg 미만 또는 SpO2 98% 미만','PaO2 80 mmHg 미만 또는 SpO2 95% 미만','PaO2 80 mmHg 미만이면서 PaCO2 45 mmHg 초과'],4,
 '⭐ 저산소혈증 = 동맥혈 산소분압(PaO2) 80 mmHg 미만 또는 산소포화도(SpO2) 95% 미만(둘 중 하나). 함정: 60/90은 호흡부전에서 흔히 쓰는 숫자로 강의 기준이 아님, PaCO2 45 mmHg 초과는 저환기 기준(산소 쪽이 아니라 이산화탄소 쪽으로 판단), 「이면서」로 묶으면 저환기와 섞은 것.\n근거: 티야방 문서(김수아) 2교시(쪽 표기 없음, 강의록(후) 저산소혈증 부분) · 교수님: 「동맥혈 산소분압이 80 mmHg 미만이거나, 산소포화도가 95% 미만인 경우에 저산소혈증이 있다고 정의」.',
 ['호흡부전에서 쓰는 숫자 – 강의 기준 아님.','저환기 기준(PaCO2).','너무 높게 잡은 기준.','정답 – 80 mmHg 또는 95%.','저산소혈증과 저환기를 섞음(「또는」이 맞음).'],
 SRC(SJ2,'쪽 표기 없음(2교시 저산소혈증, 강의록 굵은 글씨·수치 ⭐)','교수님 「PaO2 80 mmHg 미만이거나 SpO2 95% 미만 → 저산소혈증」'),[]),
(T,'tb2-sjs-03','회복실 환자의 동맥혈 가스: PaCO2 41 mmHg, PaO2 76 mmHg, SpO2 94%. 강의록·수업 기준의 판정과 다음 생각으로 옳은 것은?',
 ['저산소혈증 없음, 저환기 있음 – 환기 보조가 우선','저산소혈증 있음, 저환기 없음 – 션트 등 다른 원인을 찾는다','저산소혈증·저환기 모두 있음 – 저환기가 원인','저산소혈증·저환기 모두 없음 – 정상으로 관찰','SpO2가 90% 이상이라 저산소혈증 아님 – 퇴실 가능'],2,
 '⭐ PaO2 76(<80)·SpO2 94%(<95) → 저산소혈증 있음. PaCO2 41(≤45) → 저환기 없음. 저환기 없이 산소만 떨어지면 대부분 션트(폐포가 확장 안 돼 산소를 못 받은 혈류가 섞임) → 「저환기 때문인지 션트인지 구분해야」. 함정: SpO2 90%를 기준으로 쓰면 정상으로 오판.\n근거: 티야방 문서(김수아) 2교시(쪽 표기 없음) · 교수님: 「이산화탄소 분압이 45 mmHg보다 높으면 저환기」, 「80 mmHg 미만이거나 95% 미만 … 저산소혈증」, 「단순히 저환기 때문인지, 아니면 션트가 생긴 건지를 구분해야」.',
 ['PaCO2 41은 저환기 아님, PaO2 76은 저산소혈증.','정답 – 저환기 없는 저산소혈증 → 션트 의심.','PaCO2 45 이하라 저환기 아님.','PaO2 <80, SpO2 <95라 저산소혈증.','기준은 95% – 90%는 강의 기준 아님.'],
 SRC(SJ2,'쪽 표기 없음(2교시 저환기·저산소혈증·션트 ⭐)','교수님 「PaCO2 45 초과 = 저환기 / PaO2 80·SpO2 95 미만 = 저산소혈증 / 저환기인지 션트인지 구분」'),[]),
],
'q23_face': [
(T,'tb2-sjs-04','뺨 깊은 열상 후 환자가 볼을 부풀리거나 입을 오므리지 못하고 웃을 때 입꼬리가 잘 올라가지 않는다. 손상된 안면신경 분지와 그 지배근의 짝으로 옳은 것은?',
 ['Zygomatic – orbicularis oculi·buccinator','Marginal mandibular – mentalis·buccinator','Temporal – frontalis·zygomaticus','Cervical – platysma·orbicularis oris','Buccal – orbicularis oris·buccinator·zygomaticus'],5,
 '마지막 티야 「facial br.별 담당 근육, 손상 시 어떤 신경 손상인지」. Buccal br. → orbicularis oris(입 오므리기), buccinator(볼 부풀리기·씹을 때 볼 긴장), zygomaticus(입꼬리 올리기). 이하선관과 나란히 주행해 함께 잘 다친다. 나머지 짝: temporal – frontalis·orbicularis oculi·corrugator / zygomatic – orbicularis oculi / marginal mandibular – mentalis·depressor labii inferioris·depressor anguli oris / cervical – platysma.\n근거: 티야방 문서(김유연) p.9·23 · 교수님: 마지막에 준 티야 「Facial br.별 담당하는 근육, 해당 근육 손상 시 어떤 신경이 손상되는지」.',
 ['Zygomatic은 orbicularis oculi(눈 감기) – buccinator 아님.','Marginal mandibular은 mentalis·아랫입술 내림근 – buccinator 아님.','Temporal은 frontalis 등 – zygomaticus 아님.','Cervical은 platysma만.','정답 – buccal br.'],
 SRC(SY,'9, 23','마지막에 준 티야 「facial br.별 담당 근육·손상 시 어떤 신경 손상」'),[]),
(T,'tb2-sjs-05','안면골 골절이 의심되는 환자의 영상 평가에 대해 신진용 교수님이 「중요」하다고 한 내용으로 옳은 것은?',
 ['단순 X선을 먼저 찍고 이상이 있을 때만 CT를 찍는다','MRI가 1차 검사이며 골절선은 T2에서 가장 잘 보인다','CT가 1차 검사이며 axial·coronal·sagittal 세 단면을 모두 본다','CT는 coronal 한 단면만 보면 안와 골절 평가가 충분하다','초음파로 안와 바닥 결손 크기를 먼저 잰다'],3,
 '안면 골절 의심 → CT가 1st tool, 세 plane 모두 중요(작성자 정리: axial이 가장 중요). 강의록 p.35: axial – 광대활(zygomatic arch)·안와 내벽 / coronal – 안와 바닥·하내측 / sagittal – 안와 바닥 결손 앞뒤 길이. 함정: coronal 한 단면만으로 충분하다는 보기(광대활·내벽은 axial에서 봄).\n근거: 티야방 문서(김유연) p.33–34 · 교수님: 「중요: 안면 골절 의심 시 CT가 1st tool」, 「세 plane 모두 중요」.',
 ['CT가 처음부터 1차 검사.','골절 평가는 CT – MRI 아님.','정답.','세 단면 모두 봐야 함 – 광대활·내벽은 axial.','강의에서 말한 방법 아님.'],
 SRC(SY,'33–34','교수님 「안면 골절 의심 시 CT가 1st tool, 세 plane 모두 중요」'),[]),
(T,'tb2-sjs-06','광대 부위를 세게 맞은 환자의 뺨에서 계단 모양 함몰(step-off)이 만져지고, 같은 쪽 뺨·윗입술 감각이 둔하다. 의심할 골절과 교수님이 말한 치료로 옳은 것은?',
 ['하악 관절돌기 골절 – 악간고정 후 관찰','비골 골절 – 폐쇄 정복 후 외부 부목','안와 바닥 골절 – 응급 정복으로 하직근을 풀어줌','관골(ZMC) 골절 – 정복 후 관골전두·관골상악 봉합선 금속판 고정','관골(ZMC) 골절 – 단단한 관골 몸통 자체에 금속판 고정'],4,
 '마지막 티야: 「zygomatic fracture는 어떻게 해줘야 하는지, stepping(계단형 함몰)이 cheek 쪽에서 만져지면서 감각이 둔하면 해당 골절을 의심」. 뺨·윗입술 감각 저하 = infraorbital n. 손상. 치료 = 관골 정복 + zygomaticofrontal·zygomaticomaxillary 봉합선(suture line) 금속판 고정. 함정: 관골 몸통은 얼굴에서 가장 단단해 부러지지 않고 3–4개 이음부(tripod)가 부러짐 → 몸통에 판을 대는 것이 아님.\n근거: 티야방 문서(김유연) p.54·57 · 교수님: 마지막에 준 티야 「관골 골절 시 마비 부위, 관골 골절 처치」.',
 ['아랫입술·턱 감각(mental n.)이 아님.','코 변형·코막힘이 아님.','상방 주시 제한·OCR 소견이 없음.','정답.','몸통은 단단해 부러지지 않음 – 이음부(봉합선)에 고정.'],
 SRC(SY,'54, 57','마지막에 준 티야 「관골 골절 시 마비 부위·처치, cheek stepping + 감각 둔하면 의심」'),[]),
],
'q14_spine': [
(T,'tb2-sjs-07','오영민 교수님이 「구조를 알고 있어야 할 내용」이라며 안쪽부터 층별로 짚은 두개경추 이행부 인대를, dens에서 척수 쪽(뒤쪽)으로 순서대로 나열한 것은?',
 ['Tectorial membrane → cruciate ligament → alar·apical ligament','Cruciate ligament → alar·apical ligament → tectorial membrane','Alar·apical ligament → cruciate ligament → tectorial membrane','Alar·apical ligament → tectorial membrane → cruciate ligament','Nuchal ligament → cruciate ligament → tectorial membrane'],3,
 'Dens에 바로 붙는 것: alar(양옆 → 후두과) · apical(dens tip). 그다음 cruciate ligament(뒤쪽 transverse ligament + vertical ligament). 그다음 tectorial membrane(뇌 쪽에서 내려와 cervical에서 PLL로 이행). nuchal ligament는 뒤쪽 바깥(extrinsic). 수업 끝 TY: 「앞에 ligament들이나 instability 정도가 있는 것들만 알면 좋을 것」.\n근거: 티야방 문서(이종은) 야첵 p.7–8 · 교수님: 「ligament는 이 구조를 좀 알고 있어야 할 내용이죠」(안쪽부터 순서대로 설명).',
 ['순서가 거꾸로.','Alar·apical이 dens에 가장 가까움.','정답.','Cruciate가 tectorial membrane보다 앞(dens 쪽).','Nuchal ligament는 척추관 밖 뒤쪽 – 순서에 안 들어감.'],
 SRC(OY,'야첵 7–8','교수님 「ligament는 이 구조를 좀 알고 있어야 할 내용」 + 수업 끝 TY 「ligament들 … 알면 좋을 것」'),[]),
(T,'tb2-sjs-08','오영민 교수님이 수업 끝(TY)에 정리한 상부 경추 정상 수치·측정에 대한 설명으로 옳지 않은 것은?',
 ['ADI(atlanto-dental interval)의 정상은 1–2 mm 정도다','LADI(lateral atlanto-dental interval)는 2 mm 이내여야 한다','C2에 대한 C1 lateral mass overhang의 합은 7 mm 미만이어야 한다','ADI는 open-mouth view에서 측정한다','LADI와 overhang은 open-mouth view에서 본다'],4,
 'ADI = C1 anterior arch 뒷면과 dens 사이 → lateral 사진에서 측정(정상 1–2 mm, 4 mm 이상이면 C1–2 instability, 강의록 p.28은 성인 3 mm 이상을 TAL 손상으로 봄). Open-mouth view(AP로는 이·상악에 가려 C1–2가 안 보임)에서는 LADI(2 mm 이내)와 C2에 대한 C1 overhang(합 7 mm 이상 = transverse ligament 손상, rule of Spence)을 본다.\n근거: 티야방 문서(이종은) p.16·17–18 및 수업 끝 TY 정상수치 정리 · 교수님: 「ADI는 … lateral에서 보는 사진」, 「LADI … 2mm 이내」, 「overhang이 7mm 이상이 되면 … unstable」.',
 ['정상 1–2 mm(수업).','2 mm 이내(수업·강의록 p.14 ±2 mm).','7 mm 이상이면 unstable.','정답(틀린 설명) – ADI는 lateral view.','Open-mouth view의 지표.'],
 SRC(OY,'16, 17–18 · 수업 끝 (TY)','TY 「시험 문제 두 개 … ligament들이나 instability 정도」 + 작성자 정상수치 정리(ADI 1–2 / LADI 2 / overhang 7)'),[]),
(T,'tb2-sjs-09','Odontoid 골절 없이 C1(atlas)만 골절된 환자(isolated C1 fracture)의 치료에 대해 교수님이 반복해서 말한 원칙으로 옳은 것은?',
 ['횡인대 상태와 관계없이 C1 골절은 모두 C1–2 유합술을 한다','횡인대가 파열되어도 overhang이 7 mm 미만이면 collar만으로 충분하다','다발 골절이 동반되어도 수술 없이 halo vest만 적용한다','횡인대가 정상이어도 골편이 조금이라도 벌어지면 즉시 occipitocervical fusion','횡인대가 정상이면 보존적 치료(halo 등), 파열이면 수술적 치료를 한다'],5,
 'Isolated C1 fracture: transverse ligament 정상 → 수술 필요 없음(7 mm 이상 벌어져 보여도 halo vest로 잘 치료됨) / transverse ligament rupture → 수술(C1–C2 수술), 여러 골절이 함께 있으면 occipitocervical fusion. Atlas 골절은 뼈보다 인대 손상이 의심될 때 수술이 많이 필요(강의록 p.24 표 – TAL disrupted: halo, C1–2 stabilization and fusion).\n근거: 티야방 문서(이종은) p.30 · 교수님: 「transverse ligament가 정상인 경우에는 수술적 치료를 할 필요는 없어요 … rupture가 있는 경우에는 수술이 필요」(작성자 「무한반복」).',
 ['인대가 정상이면 수술 안 함.','인대 파열이면 수술.','다발 골절은 occipitocervical fusion.','인대 정상이면 보존적 – 7 mm 넘어도 halo로 잘 치료됨.','정답.'],
 SRC(OY,'30','교수님 「횡인대 정상 – 보존적 / 파열 – 수술」(작성자 「무한반복」)'),[]),
],
'q17_hand': [
(T,'tb2-sjs-10','중수골 경부(neck) 골절의 수술 적응에 대한 이내호 교수님 설명으로 옳은 것은?',
 ['제5중수골은 약간의 각형성만 있어도 수술하지만, 제2·3중수골은 대부분 보존 치료','제2~5중수골 모두 각형성 정도와 관계없이 보존 치료가 원칙','제5중수골은 수술 적응이 많지 않지만, 제2·3중수골은 약간의 각형성만 있어도 수술','제4·5중수골은 각형성이 있으면 반드시 수술하고, 제2·3중수골은 수술 적응이 없음','제2~5중수골 모두 각형성이 30° 이상일 때만 수술하는 것이 원칙'],3,
 '경부 골절은 제5중수골(Boxer\'s fracture)이 가장 흔하지만 수술 적응은 많지 않다(정복은 Jahss maneuver). 반면 제2·3중수골 경부 골절은 조금이라도 angulation이 있으면 수술. 간부(shaft) 골절 수술 적응: malrotation, unacceptable angulation, comminuted, open fracture. 함정: 5번과 2·3번을 뒤바꾼 보기.\n근거: 티야방 문서(김원재) p.14 · 교수님: 「다섯 번째 boxer\'s fracture는 수술의 indication이 그렇게 많지는 않아요. 그런데 두 번째, 세 번째 metacarpal neck fracture는 만약에 조금이라도 angulation이 있으면 수술을 해줘야 된다」.',
 ['5번과 2·3번을 거꾸로.','2·3번은 약간의 각형성도 수술.','정답.','강의 설명과 반대.','강의에서 말한 기준 아님.'],
 SRC(LN,'14','교수님 「2·3번째 metacarpal neck은 조금이라도 angulation 있으면 수술을 해줘야 된다」'),[]),
(T,'tb2-sjs-11','이내호 교수님이 「여러분이 헷갈리는 게 하나 있다」며 짚은 요골동맥(radial artery) 주 가지(main branch)의 주행으로 옳은 것은?',
 ['손목 수장측을 곧장 지나 superficial palmar arch의 주 성분이 된다','경상돌기를 지나 손등 snuffbox로 돌아 손바닥에서 deep palmar arch를 이룬다','수근관(carpal tunnel) 안을 지나 손바닥에서 deep palmar arch를 이룬다','Guyon관을 지나 손바닥에서 superficial palmar arch를 이룬다','경상돌기를 지나 손등에서 끝나 dorsal carpal arch만 이룬다'],2,
 '요골동맥 주 가지 = radial styloid process를 지나 dorsal(손등)로 → anatomical snuffbox → 다시 손바닥으로 들어와 deep palmar arch 형성(+ 척골동맥 deep palmar branch). Superficial palmar arch = 척골동맥 주 가지 + 요골동맥 superficial palmar branch. 함정: 요골동맥이 손바닥 쪽으로만 가서 superficial arch를 만든다고 착각.\n근거: 티야방 문서(김원재) p.36 · 교수님: 「여기에서 여러분들이 헷갈리는 게 하나 있어요 … radial artery의 main branch는 … styloid process를 지나서 dorsal 쪽으로 … snuffbox … 다시 손바닥 쪽으로 … 이게 헷갈릴 거예요」.',
 ['Superficial arch 주 성분은 척골동맥.','정답.','수근관에는 굴곡건 9개와 정중신경 – 요골동맥 아님.','Guyon관은 척골동맥·척골신경.','손등에서 다시 손바닥으로 들어옴.'],
 SRC(LN,'36','교수님 「여러분들이 헷갈리는 게 하나 … 이게 헷갈릴 거예요」(요골동맥 주 가지 snuffbox 경유)'),[]),
(T,'tb2-sjs-12','손바닥 동맥궁(palmar arch)의 구성으로 강의록·수업과 맞는 것은?',
 ['Superficial palmar arch – 요골동맥 주 가지 + 척골동맥 deep palmar branch','Deep palmar arch – 척골동맥 주 가지 + 요골동맥 superficial palmar branch','Deep palmar arch – 척골동맥 주 가지 + 요골동맥 deep palmar branch','Superficial palmar arch – 요골동맥 주 가지 + 척골동맥 superficial branch','Superficial palmar arch – 척골동맥 주 가지 + 요골동맥 superficial palmar branch'],5,
 'Superficial palmar arch = 척골동맥 주 가지(main branch of ulnar a.) + 요골동맥 superficial palmar branch. Deep palmar arch = 요골동맥 주 가지(snuffbox를 돌아 손바닥으로 들어온 것) + 척골동맥 deep palmar branch. 함정: 주 가지를 요골·척골 반대로 짝지은 보기.\n근거: 티야방 문서(김원재) p.36 · 교수님: 「여러분들이 헷갈리는 게 하나 있어요 … 이게 헷갈릴 거예요」(요골동맥 주 가지 → deep palmar arch).',
 ['Superficial arch 주 성분은 척골동맥.','Deep arch 주 성분은 요골동맥.','Deep arch 주 성분은 요골동맥 – 척골동맥은 deep branch만.','요골동맥 주 가지는 deep arch로.','정답.'],
 SRC(LN,'36','교수님 「헷갈리는 게 하나 … radial artery main branch → snuffbox → deep palmar arch」'),[]),
],
}
