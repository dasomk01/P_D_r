# 2차 앱 해설 – 12/24 4–5교시 김경민 「내분비질환의 병리소견」 기준. 키 = 카드키(en- 없이).
# ① moved_by_sec.json 「12/24 · 내분비질환의 병리소견」 10장(1차 y_grow·y_tnod2·y_thy2에서 옮겨 온 카드) ② ex2_path.py EXB 6장(1차·2차 둘 다).
# 근거: 강의록 원본(영문) 108쪽(쪽 이미지 전부 확인) · STT 「1224 4-5교시 김경민」 전문(00:33–01:25:49).
_NO = '올해 2차 수업엔 없음 – 학습지 기준'
_FOLINV = ('정답 = 피막 침윤(capsular invasion) 또는 혈관 침윤(vascular invasion). 소포샘종과 소포암종은 세포 모양으로 구분할 수 없고, 침윤이 있어야 소포암종이다.\n'
           '강의록 원본 p.50: no reliable cytologic difference between FA and FC → capsular or vascular invasion · p.52 WHO 2022 minimally invasive / encapsulated angioinvasive(<4 limited, ≥4 extensive) / widely invasive · p.53 피막을 완전히 뚫어야 침윤(한글판 필기 「완전히 뚫어야 invasion」).\n'
           '교수님(STT 약 42:32·44:48): cytologic difference는 없고 가장 중요한 지점은 캡슐러 또는 vascular invasion이 있는지 그 유무. 캡슐을 조금 pushing한 것은 invasion이 아니고 완전히 뚫어야 한다.')
_PTC = ('정답 = 유두암종(papillary thyroid carcinoma, PTC). 사진의 유두 구조 + 핵 소견(염색질 청명화·핵 고랑·핵내 위봉입체)이 근거다.\n'
        '강의록 원본 p.41: 핵 소견 세 범주(① 크기·모양 ② 핵막 불규칙 – grooves, pseudo-inclusions ③ chromatin clearing) 중 2개 이상이어야 PTC · p.43–44: ground-glass nuclei(Orphan Annie eye)·nuclear groove·psammoma body 사진 · p.40: 갑상선암의 약 85%.\n'
        '교수님(STT 약 34:48·35:41): 3개 중 2개 이상을 보일 때만 PTC로 진단하고, 유두 패턴만으로는 진단하지 않는다. 사종체는 PTC만의 특징이 아니다(약 36:33).')
_HASHI = ('정답 = 하시모토 갑상선염(Hashimoto thyroiditis). 사진에 종자중심(germinal center)을 가진 림프구 침윤과 호산성 과립 세포질의 oncocytic cell(Hürthle cell)이 보인다.\n'
          '강의록 원본 p.26–27: diffuse enlargement · mononuclear inflammatory infiltrate with well-developed germinal centers · atrophic follicles · Oncocytic cells(Hürthle cells) · p.23: 요오드 충분 지역 기능저하증 1위, 45–65세, 여자 10–20배.\n'
          '교수님(STT 약 22:49–24:34): 림프 증식이 확실히 보이고 동그란 종자중심을 만들며, 파괴에 저항하려고 세포질이 많고 분홍색인 oncocytic cell로 바뀐다.')
_HYPOPIT = ('정답 = 뇌하수체 기능저하증(성장호르몬 결핍). 주산기 가사(낮은 Apgar)·성장 속도 저하·골 연령 지연이 단서.\n'
            '올해 2차 병리 수업은 기능저하증의 병리 원인만 다룸 – 강의록 원본 p.13: 전엽 실질 75% 이상 소실 · p.14: 종양, 외상성 뇌손상·지주막하 출혈, 수술·방사선, 졸중 · p.15: Sheehan·Rathke 낭·빈 안장·시상하부 병변·염증.\n'
            '교수님(STT 약 12:54–14:52). 저신장 감별(체질성 성장지연·특발성 왜소증 등)은 올해 2차 수업엔 없음 – 학습지 기준(1차 12/14 성장장애).')
N2 = {
# ── ① 1차에서 옮겨 온 카드 ──
'y-grow-hypopit-2016': _HYPOPIT,
'y-grow-hypopit-2015': _HYPOPIT,
'y-tnod-folinv-2025': _FOLINV,
'y-tnod-folinv-2014': _FOLINV,
'y-tnod-folinv-2011': ('정답 ④ 라(피막 침윤)만. 소포암종은 피막·혈관 침윤으로 진단하고, 핵 고랑·BRAF는 유두암종(PTC) 소견이며 Hürthle cell 변화는 하시모토 등에서도 보인다.\n'
                       '강의록 원본 p.50: 소포암종은 PTC 핵 소견과 psammoma가 없고, 침윤으로 진단 · p.39: BRAF V600E = PTC · p.26: oncocytic(Hürthle) cell은 하시모토 소견.\n'
                       '교수님(STT 약 42:32): calcinoma로 진단하려면 invasion이 있어야 한다. 핵 소견이 있으면 PTC로 가야 한다(약 39:48).'),
'y-tnod-ptchist-2023': _PTC,
'y-tnod-ptchist-2016': _PTC + '\n세침흡인세포검사(그림A)도 같은 핵 소견 – 교수님(STT 약 53:16): 세포검사 문제는 PTC 핵 소견이 있는지 없는지만 확인하면 된다.',
'y-tnod-ptchist-2013': _PTC + '\n초음파의 석회화는 사종체(psammoma body)와 연결 – 유두 끝 괴사가 석회화한 것(STT 약 36:33).',
'y-thy-hashihist-2022': _HASHI,
'y-thy-hashihist-2019': _HASHI,
# ── ② 1차·2차 둘 다(ex2_path EXB) ──
'y-hpf-cell-2023': ('정답 ② Somatotrope : Pit-1.\n강의록 원본 p.9: Somatotroph PIT1 · Lactotroph PIT1, ERα · Thyrotroph PIT1, GATA3 · Corticotroph TPIT · Gonadotroph SF1, GATA3, ERα.\n'
                    '교수님(STT 약 09:31·11:22): 어떤 호르몬을 내는지 전사인자를 염색해서 분류하고, SF1은 고나도트로프의 전사인자다.'),
'y-hpf-cell-2022': ('정답 ② Somatotroph – PIT1 양성, GH의 표적은 간(IGF-1)과 뼈.\n강의록 원본 p.9: Somatotroph adenoma – PIT1 – GH – gigantism(소아)·acromegaly(성인) · p.6: somatotroph가 전엽의 50%로 가장 많음.\n'
                    '교수님(STT 약 04:40·09:31): 성장호르몬 분비 세포의 비율이 가장 높고, 전사인자 염색으로 선종을 분류한다.'),
'y-hpf-cause-2025': ('정답 ① Pituitary apoplexy – 뇌하수체 안 갑작스러운 출혈이라 혈관성 원인.\n강의록 원본 p.14: Pituitary apoplexy – sudden hemorrhage into the pituitary gland, 극심한 두통·눈돌림신경 압박 복시·급성 기능저하, 심하면 급사 · p.14–15: 선종(종양), Rathke 낭(낭종), 사르코이드증·결핵(염증·감염)은 혈관성이 아님.\n'
                     '교수님(STT 약 07:37·12:54): 선종 안에 드물게 급성 출혈이 생기면 응급 상황 = pituitary apoplexy.'),
'y-tnod-ret-2021': ('정답 ⑤ RET. 수질암종의 유전성(MEN-2A·2B·가족성 수질암)을 확인하려면 RET 생식세포 돌연변이 검사.\n강의록 원본 p.55: 약 70% 산발성, 나머지 MEN-2A·2B·FMTC, RET point mutations · p.39: BRAF = PTC, TP53 = 저분화·역형성.\n'
                    '교수님(STT 약 45:46): 소수는 multiple endocrine neoplasia 같은 유전성 증후군과 연관되고, 주로 RET mutation이 보인다.\n칼시토닌·CEA는 종양 표지자(유전성 확인 검사 아님) – 학습지 기준.'),
'y-tnod-ret-2011': ('정답 ④ RET.\n강의록 원본 p.39: medullary – RET point mutation · PTC – BRAF V600E·RET 재배열 · follicular – RAS · 저분화·역형성 – TP53.\n'
                    '교수님(STT 약 33:05·45:46): 수질암은 주로 RET mutation.\nMET·TSH-R은 올해 수업에 없음 – 학습지 기준.'),
'y-thy-hashi-2016': ('정답 ④(옳지 않음) – 하시모토의 갑상선은 미만성으로 커지지만 「soft」하다는 것은 학습지 기준으로 틀린 문장.\n강의록 원본 p.23: 요오드가 충분한 지역(iodine-sufficient areas)에서 기능저하증의 가장 흔한 원인 · p.25: 중년 여자의 통증 없는 갑상선 비대 · p.26: diffuse enlargement.\n'
                     '교수님(STT 약 19:48–21:57): 천천히 파괴돼 결국 thyroid failure까지 간다.\n갑상선이 단단한지 부드러운지·초기 기능항진(hashitoxicosis)은 올해 2차 수업엔 없음 – 학습지 기준(확인 필요).'),
}
