# 📷 12/24 김경민 병리 사진 티야(tq_path_img.py) 영역 판정 – 모두 티야.
# 근거: 사용자 12/26 「김경민 티야는 사진문제를 좀 넣어줘 … 티야에다가 모든 병을 답으로 고를 수 있게 사진소견을」 · 「영상교수님들(김경민·황승배·임석태) 티야에 모든 사진 다 볼 수 있게 문제로」.
# 각 줄 = 사진이 나온 원본 쪽 + 교수님이 그 사진을 짚어 설명한 STT 시각(+티야방).
T = '티야'
OVR = {
'tp-path-01': (T, '[사진] 원본 p.11 – STT 약 11:22 「Reticulin fiber를 검은색으로 염색 … Adenoma 쪽을 보면 fiber가 없어지는 것이 진단에 도움」'),
'tp-path-02': (T, '[사진] 원본 p.12 – STT 약 11:22 「SF1은 주로 고나도트로프와 연관된 전사인자 … 어떤 호르몬을 분비하는지」'),
'tp-path-03': (T, '[사진] 원본 p.27 – STT 약 24:34 「Lymphoid Proliferation이 확실히 보이고 … 점유(종자) 센터 … oncocytic cell들로 변한 것」'),
'tp-path-04': (T, '[사진] 원본 p.31 – STT 약 27:50 「macrophage가 합쳐지면서 Multinucleated giant cell을 형성하는 … 가장 특징적」'),
'tp-path-05': (T, '[사진] 원본 p.37–38 – STT 약 30:51–31:46 「큰 follicle, 작은 follicle … PTC의 핵의 특징을 보이지 않아야 진단」'),
'tp-path-06': (T, '[사진] 원본 p.42 – STT 약 35:41 「Fibrovascular Core를 Tumor Cell로 둘러싸는 Papillary Structure … Nuclear Feature가 보일 때만 진단」 · 티야방 12/24 4교시(p.41)'),
'tp-path-07': (T, '[사진] 원본 p.43 – STT 약 35:41–36:33 「핵이 텅 비어 보이는 clearing … 커피 모양으로 금이 간 nuclear groove … psammoma body」 · 티야방 「PTC의 nuclear feature 여러번 강조」'),
'tp-path-08': (T, '[사진] 원본 p.44 – STT 약 37:29·55:02 「핵 안에 동그랗게 인클루전 … 세포검사 진단 때도 가장 중요하게 보는 소견이 inclusion」'),
'tp-path-09': (T, '[사진] 원본 p.47–48 – STT 약 40:43–41:36 「가운데 동그란 것이 Follicular Adenoma … 얇게 Fibrous Capsule로 둘러싸여」 · 티야방 12/24 4교시(p.46)'),
'tp-path-10': (T, '[사진] 원본 p.51 – STT 약 43:17 「왼쪽 그림은 adenoma, 캡슐로 잘 둘러싸여 있고 invasion이 없는 패턴」'),
'tp-path-11': (T, '[사진] 원본 p.51 – STT 약 43:17 「오른쪽 같은 경우 캡슐을 뚫고 나오는 부분이 있으면 carcinoma」 · 티야방 12/24 4교시(p.50)'),
'tp-path-12': (T, '[사진] 원본 p.52 – STT 약 43:17–43:52 「invasion의 extent에 따라 minimal invasive와 widely invasive … 4개보다 안 되면 limited」'),
'tp-path-13': (T, '[사진] 원본 p.53 – STT 약 43:52–44:48 「캡슐을 완전히 뚫어야 invasion이라고 인정 … Pushing했다고 invasion이라고 보지는 않고」'),
'tp-path-14': (T, '[사진] 원본 p.57 – STT 약 47:34 「에오지노플릭한 메테리얼 … 아밀로이드 … 콩고레드 애플 그린 … 진단에 가장 도움이 되는 게 칼시토닌 염색」 · 티야방 형성평가 Q1'),
'tp-path-15': (T, '[사진] 원본 p.60 – STT 약 50:11 「동그란 네스트 형태 인슐라 … 트라베큘라 … 솔리드 … tumor necrosis 사진」'),
'tp-path-16': (T, '[사진] 원본 p.63 – STT 약 51:51 「스핀들한 모양 … 자인트 셀 … pleomorphism이 심한 패턴 … squamous differentiation」'),
'tp-path-17': (T, '[사진] 원본 p.73 – STT 약 58:42 「endocrine 섬의 염증 그래서 인슐라이티스 … 아트로피 … 비셀이 없어지는」'),
'tp-path-18': (T, '[사진] 원본 p.73 – STT 약 59:38 「염증은 insulate에서는 보이지 않고 amyloid deposition이 보여지는 패턴이 Type 2의 특징」'),
'tp-path-19': (T, '[사진] 원본 p.78 – STT 약 01:03:33 「정상에서는 GBM이 300–400 nm … DM으로 involve되면 GBM이 굉장히 두꺼워지면서」'),
'tp-path-20': (T, '[사진] 원본 p.78 – STT 약 01:02:57·01:03:33 「메산지움 쪽 sclerosis가 둥그러지면 Kimmelstiel-Wilson 노들 … 둥그렇게」'),
'tp-path-21': (T, '[사진] 원본 p.95 – STT 약 01:16:33 「B9이기 때문에 주로 solitary하게 생기게 되겠고 경계는 좋고 사이즈는 5 cm」'),
'tp-path-22': (T, '[사진] 원본 p.96 – STT 약 01:16:33 「리피드가 많은 셀들 투명하게 … eosinophilic한 cytoplasm … fasciculata / reticularis」'),
'tp-path-23': (T, '[사진] 원본 p.97 – STT 약 01:17:28 「carcinoma 쪽은 아데노마보다는 사이즈가 크고 necrosis나 hemorrhage가 많이 관찰」'),
'tp-path-24': (T, '[사진] 원본 p.98 – STT 약 01:17:28 「솔리드·트라베큘라·큰 네스트 … reticulin fiber structure가 없어지는 패턴이 carcinoma에서」'),
'tp-path-25': (T, '[사진] 원본 p.99 – STT 약 01:18:26 「카시노마이기 때문에 캡슐러나 베스큘러 인베이전이 많이 보일 수 있다」'),
'tp-path-26': (T, '[사진] 원본 p.105 – STT 약 01:23:01 「노란색, 갈색 빛 … 포타슘 다이크로메이트로 처리하면 짙은 갈색 … catecholamine이 oxidation」'),
'tp-path-27': (T, '[사진] 원본 p.106 – STT 약 01:23:01–01:23:53 「젤발렌 패턴이 가장 흔한 패턴 … 전자현미경에는 글래뉼들이 보여지는 것」'),
}
