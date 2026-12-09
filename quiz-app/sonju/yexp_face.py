# 🎓 올해 수업 기준 점검(12/3 1교시 신진용 「Facial Injuries」 강의록·STT) – 성형외과 입문 야마 전부. 묶음별(CLS) + 카드별(EXP).
# plast2(노시균 재건성형)는 올해 노시균 강의록·STT가 아직 Somed에 없어 「확인 필요」로만 둠.
_NS='🔎 올해 노시균 교수님 「성형외과 입문」(12/2 6교시) 자료가 아직 Somed에 없어 강의록·STT로 확인하지 못함 – 학습지 정답 그대로(확인 필요). 신진용 12/3 강의록엔 해당 내용 없음.'
CLS = {
 'face-fn': '🔎 강의록 p.18 「Distal to the lateral canthus line: major motor branch repair is generally not required / Posterior injuries: … repair (within 48 hours)」·p.24 「Distal branches are fine and hard to identify … posterior … repair immediately」·STT 약 08:15·11:42 → 학습지 ④ 그대로 맞음. ③은 p.25 「(parotid duct) Lies superficial to the facial nerve → vulnerable」로 「안면신경이 더 깊다」는 앞부분은 맞지만 p.23 「Deep cheek laceration: always evaluate for facial nerve injury」라 「손상 위험이 낮다」고 할 수 없어 ④ 유지.',
 'face-ocr': '🔎 강의록 p.48(V1 구심 → 미주신경 원심: bradycardia·arrhythmias·hypotension·asystole)·p.49(nausea, bradycardia, hypotension 빨간 글씨, ideally within 8 hours) → ④ hypertension이 틀림, 그대로 맞음. ⚠️ STT 약 22:30은 「하이퍼텐션이 생기는」으로 받아 적혔는데 강의록 두 쪽 모두 hypotension이라 오인식(또는 말실수)으로 봄.',
 'face-parotid': '🔎 강의록 p.18 그림(같은 그림 – a 이주·b 윗입술 중간, 고근)·p.25 「middle third of a line from the tragus to the midpoint of the upper lip; crosses the masseter / Buccal branch … often injured together」·STT 약 08:06 「버칼 브랜치하고 … 페로티드 덕트 두 가지를 주의」 → 2023 ③·2022 ③ 그대로 맞음.',
 'face-mand': '🔎 강의록 p.61 「Condyle (36%) – Body – Angle – Symphysis – Ramus – Alveolus – Coronoid」 → 2022 ④(Condyle) 맞음 / 2023은 선지 ①이 condyle인데 학습지 정답 칸 ④ → ①로 수정(ansfix).',
 'face-npwt': '🔎 올해 12/3 「안면 손상」 수업엔 NPWT 없음(2019–2021 신진용 「성형외과 입문」 창상 수업 내용) – 학습지 정답 ③(괴사조직, VAC 금기) 유지.',
 'face-blister': '🔎 올해 신진용 수업엔 화상 물집 없음(김찬영 화상 p.28은 수포 제거 판단만, STT 11/30 약 38:05). 신진용 강의록 p.10은 찰과상에 hydrocolloid·foam 사용(STT 약 03:46 「듀오덤같이 덤으로 끝나는」) – 화상 물집엔 쓰지 말라는 건 2019 수업 내용 → 학습지 ① 유지.',
 'face-intent': '🔎 올해 수업엔 없음(2019 티야) – 학습지 ② 유지.',
 'face-debr': '🔎 올해 강의록 p.5 「Irrigation and debridement: … meticulous removal of hematoma and embedded foreign material」만 – 학습지 ③ 유지.',
 'face-r9': '🔎 올해 수업엔 없음(2019 티야, 성인 rule of nines) – 등 18 + 한쪽 팔 앞 4.5 = 22.5%, 학습지 ④ 유지.',
 'face-rstl': '🔎 올해 수업엔 RSTL 언급 없음(2019 「단답형으로 낼 것」) – 답 RSTL.',
 'face-fxgen': '🔎 올해 강의록엔 안면골 골절 빈도·수술 시기·소아 금속판 언급 없음(p.33 유형 표만) – 학습지(표준성형외과학) ⑤ 유지.',
 'face-pedfx': '🔎 올해 강의록엔 소아 골절 내용 없음(p.49 「Especially in children」 trapdoor만) – 학습지 ① 유지.',
 'face-tripod': '🔎 강의록 p.54 「tripod fracture」·p.55 골절선(frontozygomatic suture·infraorbital rim·zygomaticomaxillary buttress)·STT 약 25:11 「맥실라랑 … 프론탈본과 … 자이고매틱 아치랑 이어지는 부위 이 세 군데」 → nasal bone 불포함, ⑤ 그대로 맞음.',
 'face-pano': '🔎 올해 강의록은 CT(axial·coronal·sagittal p.35, 3D p.67) 중심, p.60에 파노라마 사진만 – 학습지 ④ panoramic 유지.',
 'face-zmc': '🔎 강의록 p.55 「Forms the inferolateral orbit (~1/5) / Periorbital and globe injuries are commonly associated」·p.57 infraorbital nerve 감각저하·p.59 medial→lateral rotation 정복·STT 약 25:11–26:27 → ① 그대로 맞음(2011은 학습지 정답 미기재 → ①로 채움).',
 'face-nasal': '🔎 강의록 p.40 「Septal fracture or dislocation … extension to the NOE complex」 – 비중격(vomer·ethmoid)은 포함, 광대뼈는 별도 ZMC. ②「sagittal bone」은 없는 뼈라 문제 복원이 불완전 – 정답 미기재라 채점 제외(⑤가 가장 그럴듯).',
 'face-nasaltx': '🔎 강의록 p.43 displaced + deformity/obstruction → closed reduction, severe comminution 등 → open approach·STT 약 19:12 「대부분 … Closed Reduction」 → ①로 채움(ansfix).',
 'face-orbit': '🔎 강의록 p.35·50(axial에서 medial orbital wall)·p.45–47(복시·운동 제한·함몰은 「may」) – 「반드시」 선지는 모두 틀림, ②(내벽이 얇음)는 강의록 문장 없음 → 정답 미기재라 채점 제외(확인 필요).',
 'face-mandx': '🔎 강의록 p.63(malocclusion), p.65(IAN·mental nerve 감각이상), p.60(악간고정) → ①③④⑤ 틀림. ②만 남지만 「제3소구치」는 없는 치아 – 정답 미기재라 채점 제외.',
 'face-ftsg': _NS, 'face-tieover': _NS, 'face-ftsgdonor': _NS, 'face-mclass': _NS, 'face-mflap': _NS, 'face-micro': _NS,
 'face-free': _NS, 'face-flapgraft': _NS, 'face-chronic': _NS+' 학습지 해설 근거(「3개월」)로는 ②가 틀린 선지 – 채점 제외.', 'face-flapdef': _NS, 'face-skinbs': _NS, 'face-sore': _NS,
 'face-graftpri': _NS,
}
EXP = {
 'y-face-mand-2023': {'cls':'🔎 강의록 p.61 condyle 36% 가장 흔함 → 선지 ① 관절돌기. 학습지 정답 칸 ④는 2022 객26(④ Condyle)을 옮겨 적은 오류로 보고 ①로 수정.'},
}
