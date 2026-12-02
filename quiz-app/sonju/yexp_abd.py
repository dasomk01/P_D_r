# 🎓 올해 수업 기준 점검 – 복부 손상 야마 전부. 하기원 11/30 3교시 「위장관 hollow viscus 손상」 강의록(34쪽, 페이지 이미지로 확인)·STT(00:36–39:48)로 다시 점검.
# abd2(유희철 담당 실질장기·혈관·FAST)는 12/1 4교시 유희철 강의록 「[2026 야첵] 복부손상(1T)_유희철」(96쪽 야첵판, 쪽 번호 = 이 PDF 쪽; 표·그림·필기 쪽은 페이지 이미지로 확인)·STT(01:21–44:11)로 다시 점검.
# 정답 변경 없음. 채점 제외 2장(ansfix_liver.py): 2025 객19(황홍필, 유지)·2016 객9(올해 강의록 p.14 알고리즘 vs p.83 Summary 해석 갈림).
_P='🔎 유희철 12/1 강의록·STT: '
CLS = {
 'abd-gen': '🔎 강의록 p.2(수술이 가장 적절)·p.4 ⭐(흉기는 수술실에서 개복하면서 제거, 필기 「바로 빼면X」)·p.7·19 ⭐(CT는 혈역학적 안정상태에서만)·p.6–7(후복막 천공 복막 자극 적어 진단 어려움 – 십이지장·대장)·p.19(진통제 요하는 둔상 최소 48시간 외과적 관찰). STT 약 06:27 「바로 빼면 안 돼요」, 12:46 「이건 중요한데 … stable 할 경우에만 촬영」, 24:17 「이게 중요하다고 계속 같은 얘기」. → 2025 ⑤·2023 ⑤·2022 ③ 그대로 맞음.',
 'abd-tx': '🔎 강의록 p.9(보존적 치료 – 천공 없이 혈종만, 안정된 고형장기, 위장관 감압·색전술 / delayed bowel perforation·delayed hemoperitoneum 주의·경고 빨간 밑줄)·p.10(불안정 → 지혈 최우선)·p.11(Definitive repair/DCS 선택)·p.20(G I·II 일차봉합, III–V 절제 후 문합)·p.23 ⭐(대장 천공 수술 지연 시 sepsis)·p.24(혈역학적 상태로 장루·문합 결정). STT 약 16:26 「반드시 설명 … 차팅」, 27:34 「굉장히 중요한 건데 … 50% 이상」. → 2025·2023 ③, 2022 ② 그대로 맞음.',
 'abd-hvperf': '🔎 강의록 p.2(위장관 파열 → 복강 내 오염)·p.17(국내 소장천공 둔상 74%)·p.18(rigidity·muscle guarding·rebound tenderness → 탐색술). STT 약 23:26–24:17 rigidity = 범복막염 특이 소견. 경운기 핸들 = p.5 「자동차·자전거의 핸들」 둔상. → ③ 개복수술·⑤ 위·소장 천공 복막염 그대로 맞음(출제는 유희철).',
 'abd-decub': '🔎 강의록 p.7 「단순 방사선 촬영의 복강 내 유리기체 free air」, p.19 「외상성 장천공 환자의 20% 정도에서만 확인」 – 측와위 촬영법 자체는 하기원 수업에 없음(유희철 출제). → 학습지 정답 그대로(2021 ⑤·2019 ⑤·2018 ②·2017 ⑤).',
 'abd-colon': '🔎 강의록 p.24: 수술법 선택 – 파열부위·범위, 환자상태, 변으로 인한 오염 정도, 수술까지 지연된 시간 / 혈역학적 상태가 가장 중요: 장루형성·문합여부 결정 / 단순 일차봉합은 대개 권유되지 않음. STT 약 28:13–29:52 「vital sign이 좋지 않으면 장루도 만들어야 되고 문합을 차라리 하지 않으면 … 살릴 가능성이 훨씬 올라간다」. 직장 손상 세부 술식(2019)은 하기원 수업에 없음. → 정답 그대로(2019 ⑤·2018 ⑤·2016 ④).',
 'abd-gastric': '🔎 강의록 p.15: 일차봉합술 – 천공의 크기가 작고 주위 조직 손상이 적을 때 / 유문부 성형술 – 단순봉합 시 협착 가능성 / 위 절제 – 광범위·봉합 불가. 1시간 내 1.5 cm 전정부 천공 → 일차봉합 + 배액(학습지 정답 ② 유지). 다만 전정부(유문 근처)라 「협착 가능성」이 있으면 유문부 성형술을 함께 할 수 있다는 점은 올해 강의록 추가 내용.',
 'abd2-ivaccess': _P+'정맥로 확보 내용 없음. p.77 「Aggressively administer blood replacement therapy」·「radial arterial line」 – 공격적 수혈(③ 쪽)은 맞지만 femoral artery 수혈은 근거 없음, ②는 혈액 아닌 수액. 황홍필 출제(올해 담당 아님), 학습지 정답 「③?」 → 채점 제외 유지(ansfix_liver).',
 'abd2-sepsis': _P+'p.84에 이 기출이 실려 있음(정답 laparotomy). p.80 IAP grade IV > 25 mmHg(방광 25 mL N/S로 측정) – 이 환자 Foley 압 25 mmHg + 핍뇨·쇼크 → p.81 복부구획증후군 「감압술 시행」, STT 약 41:46 「반드시 감압술을 시행을 해주는 것이 원칙」 + 복막염(누출)·패혈성 쇼크 원인 제거 → ⑤ Laparotomy 그대로 맞음.',
 'abd2-aaa': _P+'대동맥류 파열·REBOA는 직접 설명 없음(p.88 DCS 슬라이드 인용 논문 제목에 「Resuscitative Endovascular Balloon Occlusion of the Aorta」만). p.73 suprarenal aorta 사망률 60%, p.74 Zone I 「반드시 ex」, p.77 aggressive blood replacement·radial arterial line. 학습지 정답 2025 ⑤·2023 ④ 유지(올해 수업으로 뒤집을 근거 없음).',
 'abd2-sma': _P+'p.34에 이 기출 실림. 강의 원칙 – 불안정 + 복막자극(p.40 ③ peritoneal signs = 개복 적응증, p.14 불안정 → laparotomy) → ⑤ 개복(괴사 장 절제) 유지.',
 'abd2-prim': _P+'p.8 ATLS primary survey ABCDE(생리적 안정과 중요한 출혈 우선), p.26 초음파는 검사자 숙련도 영향, p.27 「CT should not be performed in unstable patients」, STT 약 14:53 「vital sign이 stable한 사람을 검사에 넘겨야지」 → 2025 ①(a·c)·2023 ① 그대로 맞음. (하기원 p.7 ⭐도 같음)',
 'abd2-ct': _P+'p.27 Abdominal CT – most frequently used for stable abdominal trauma, more sensitive than FAST, gold standard for intraparenchymal injury(p.15에 2023 객47 실림) → 2023 ④ 맞음. 2016 객9는 p.14 알고리즘(먼저 FAST)과 p.83 Summary·p.29(안정 둔상·closed head injury → CT)가 갈려 채점 제외(ansfix_liver). 한영민 교수님(12/2 학생 직접 질문)은 「안정 환자는 CT를 찍을 수 있으면 FAST 굳이 필요 없다」 – 교수마다 기준이 달라 더더욱 정답을 정할 수 없음.',
 'abd2-nom': _P+'⭐ p.40·56 비수술적 치료 기준 5가지 중 ① hemodynamic stability ③ absence of peritoneal signs(개복 적응증)가 빨간 글씨, STT 약 25:11 「가장 중요한 게 빨간 걸로 쓰여 있죠. 헤모다이나믹 스테이블. 그다음에 복강 내 동반장기 손상」, 약 19:16 「복강 내 동반된 장기 손상이 없어야 됩니다」 → 생체징후 안정·지속 출혈 + 동반 타 장기 손상 2가지(2021·2019·2018 ②④, 2023 ⑤, 2017·2016 주관식 공개 답) 그대로 맞음. p.41에 2023 객49 실림(증례 1과 같은 사진).',
 'abd2-fast': _P+'p.14 알고리즘(이미지 확인): 안정·불안정 모두 FAST 먼저(형광펜). p.21 비침습·비숙련자도 쉽게·복강내 출혈 바로 평가, STT 약 13:15 「응급실에서 외상 환자에서는 반드시 실행」 → 2022·2020·2018 ⑤ 그대로 맞음.',
 'abd2-fastsite': _P+'p.21 4 site: 검상하부(pericardial – tamponade)·우상복부(Morison pouch)·좌상복부·골반(Douglas), p.26 췌장·후복막 장기 평가 제한, STT 약 14:01 「후복막 장기 쪽에 … 잘 안 보일 수도」 → 2022 ④·2020 ③ 맞음.',
 'abd2-pringle': _P+'p.45 Pringle 빨간 강조, p.46 간으로의 혈류를 일시적으로 차단, p.47에 이 기출 그림, STT 약 21:42 「hepatoduodenal 콤플렉스를 … 15분 … 5분」, 약 30:57 Pringle(inflow)·Kocher(십이지장·췌두부) 구분 → ① 맞음.',
 'abd2-pelvis': _P+'p.2에 이 기출 실림. p.76 Zone III – 둔상 골반 골절은 external fixation 또는 angiographic embolization, STT 약 36:29 「외부 픽세이션을 해서 더 이상 혈관 손상이 발생하지 않게」 → ③ 골반 고정 맞음(응급 개복 아님).',
 'abd2-lap': _P+'p.36에 이 기출 실림. p.14 알고리즘 – 불안정 + FAST 양성 → laparotomy, p.40 ③ peritoneal signs는 개복 적응증(수액 후 100/50이라도 fluid + 압통·반발통) → ③ 응급개복술 맞음.',
}
EXP = {
 'y-abd-gen-2023': {'cls': '🔎 강의록 p.19·STT 약 25:03: 진통제를 요하는 둔상은 최소 48시간 외과적 관찰 → 2023 복원 ④ 「지켜본다」는 글자 그대로면 맞는 말. 같은 문제 2025 ④는 「귀가한다」(틀림)라 복원 표현 차이로 보고 학습지 정답 ⑤ 유지(⑤는 강의록 p.6·7 그대로 맞음). 시험에서는 「귀가」·「지켜본다」를 꼭 구분해 읽을 것.'},
 'y-abd-hvperf-2021': {'cls': '🔎 CT 사진에 복벽 아래 다량의 free air(기복증)와 복강 내 액체 – 하기원 강의록 p.19 CT 소견(free air, fluid collection). 범발성 압통·반사통 = p.18 탐색술 적응. → ③ 유지.'},
}
