# 12/24 4–5교시 김경민 「내분비질환의 병리소견」 – 📷 사진 티야(사용자 12/26: 「사진 탈야할 수도 있으니 티야에 모든 병을 답으로 고를 수 있게 사진소견을 넣어줘」
#   「김경민·황승배·임석태 … 티야에 모든 사진 다 볼 수 있게 문제로」).
# 강의록 원본(영문) PDF 쪽 이미지에서 사진만 잘라 img/tp-path-*.jpg 로 넣음(라벨·사용자 필기 등 답이 보이는 글자는 지움). 그림 연결은 yimg_path_img.py, 영역(티야)은 area_path_img.py.
# 강의록에서 질환 사진이 나온 쪽은 모두 카드로 만듦: 원본 p.11·12(뇌하수체 선종) · 27(하시모토) · 31(육아종 갑상선염) · 37·38(소포결절병) · 42·43·44(PTC) · 47·48·51 왼쪽(소포샘종)
#   · 51 오른쪽·52·53(소포암종) · 57(수질암종) · 60(저분화암종) · 63(역형성암종) · 73(1형·2형 당뇨 췌도) · 78(당뇨병성 신병증) · 95·96(부신피질 샘종) · 97·98·99(부신피질 암종) · 105·106(크롬친화세포종).
# 뺀 사진: 정상 구조(p.5·6 뇌하수체, p.19 갑상선, p.69 췌장 섬, p.80 부신, p.102 부신 수질 – 질환 아님) · p.65 세포검사 4장(어떤 병인지 강의록·STT에 안 나옴)
#   · p.66·67·107 기초의학종합평가 사진(이미 형성평가 fh-path-1~3 그림 카드) · p.16·24·39·75·90 도식(사진 아님).
# 정답은 항상 1번 자리(빌드가 섞음). 선지별 해설 = 그 병의 「사진에서 구별되는 소견」.
L = '강의록 원본'
S = 'STT 12/24 4–5교시(김경민)'
def E(p, t=None):
    return L + ' p.' + p + (' · ' + S + ' 약 ' + t if t else '')

# 질환별 (선지 이름, 사진에서 구별되는 소견) – 선지별 해설에 그대로 씀
D = {
 # 뇌하수체
 'pa':  ('뇌하수체 선종(pituitary adenoma / PitNET)', '뇌하수체 선종: 균일한 다각형 세포(uniform, polygonal cell)가 판 모양으로 퍼지고, reticulin 염색에서 지지 그물(reticulin)이 없어짐(원본 p.10–11).'),
 'npit':('정상 뇌하수체 전엽(normal anterior pituitary)', '정상 전엽: 여러 세포가 섞인 작은 무리를 reticulin 그물이 촘촘히 받침(원본 p.6·11 위쪽).'),
 'es':  ('빈 안장 증후군(empty sella syndrome)', '빈 안장 증후군: 안장가로막(diaphragma sellae) 결손으로 CSF가 안장을 채워 뇌하수체가 눌려 납작해짐 – 종괴 조직이 아님(원본 p.16 그림).'),
 'shee':('쉬한 증후군(Sheehan syndrome)', '쉬한 증후군: 분만 후 허혈성 괴사(ischemic necrosis) – 세포가 죽어 없어진 괴사 소견이지 균일한 세포 증식이 아님(원본 p.15).'),
 # 갑상선
 'hash':('하시모토 갑상선염(Hashimoto thyroiditis)', '하시모토: 종자중심(germinal center)을 가진 림프구 침윤(mononuclear inflammatory infiltrate) + 세포질이 많고 분홍색인 호산성세포(oncocytic cell)(원본 p.26–27).'),
 'gran':('육아종 갑상선염(granulomatous thyroiditis)', '육아종 갑상선염: 대식세포가 합쳐진 다핵거대세포(multinucleate giant cell)가 콜로이드를 둘러싸는 육아종 염증(granulomatous inflammation)(원본 p.30–31).'),
 'fnd': ('갑상선 소포결절병(thyroid follicular nodular disease)', '소포결절병: 크고 작은 소포(large and small follicles)가 섞이고 콜로이드가 많음, 주변 정상과 비슷하고 뚜렷한 피막 없음, PTC 핵 소견 없음(원본 p.36–38).'),
 'ptc': ('갑상선 유두암종(papillary thyroid carcinoma)', 'PTC: 섬유혈관 심(fibrovascular stalk)을 종양세포가 덮은 유두 구조(papillary structure) + 간유리핵(ground-glass nuclei)·핵 고랑(nuclear grooves)·핵내 위봉입체(pseudo-inclusions), 사종체(psammoma bodies)(원본 p.41–44).'),
 'fa':  ('소포샘종(follicular adenoma)', '소포샘종: 얇은 섬유성 피막(fibrous capsule)에 완전히 싸인 둥근 결절, 피막·혈관 침윤 없음, PTC 핵 소견 없음(원본 p.46–48·51 왼쪽).'),
 'fc':  ('소포암종(follicular carcinoma)', '소포암종: 종양이 피막을 완전히 뚫는 피막 침윤(capsular invasion)이나 혈관 안 종양(vascular invasion) – 세포 모양은 소포샘종과 같음(원본 p.50–53).'),
 'mtc': ('수질암종(medullary thyroid carcinoma)', '수질암종: 다각형~방추형 세포 사이 호산성 아밀로이드(amyloid), 칼시토닌(calcitonin) 면역염색 양성, Congo red 사과녹색(apple-green), EM 분비 과립(원본 p.56–57).'),
 'pdtc':('저분화 갑상선암종(poorly differentiated thyroid carcinoma)', '저분화암종: 섬 모양(insular)·잔기둥(trabecular)·고형(solid) 성장 + 종양 괴사(tumor necrosis), PTC 핵 소견 없음(원본 p.59–60).'),
 'atc': ('역형성암종(anaplastic thyroid carcinoma)', '역형성암종: 분화가 없는 크고 다형성인 거대세포(pleomorphic giant cells)·육종 같은 방추세포(spindle cells), 편평 분화(squamous)도 가능(원본 p.62–63).'),
 # 내분비 췌장·당뇨
 't1':  ('1형 당뇨병 – 췌도염(insulitis)', '1형 당뇨병: 랑게르한스섬 안팎에 림프구가 몰려든 췌도염(insulitis), 섬 위축(islet atrophy)·β세포 소실(원본 p.73 왼쪽).'),
 't2':  ('2형 당뇨병 – 섬 아밀로이드(amyloid deposition)', '2형 당뇨병: 염증 없이 섬 안에 연분홍 무정형 아밀로이드가 쌓임(amyloid deposition), β세포 경도 소실(원본 p.73 오른쪽).'),
 'nisl':('정상 랑게르한스섬(islet of Langerhans)', '정상 섬: 외분비샘꽈리 사이에 연한 색 세포 무리 – 림프구 침윤·아밀로이드 없음(원본 p.69 (1)).'),
 'dnks':('결절성 사구체경화(Kimmelstiel-Wilson lesion)', '결절성 사구체경화: 메산지움(mesangium)에 둥근 PAS 양성 결절(Kimmelstiel-Wilson nodule)(원본 p.77–78 오른쪽 아래).'),
 'gbm': ('사구체 모세혈관 기저막 비후(capillary basement membrane thickening)', '기저막 비후: 전자현미경에서 사구체 기저막(GBM)이 정상(300–400 nm)보다 훨씬 두꺼움(markedly thickened GBM)(원본 p.78 왼쪽 아래).'),
 'nglo':('정상 사구체(normal glomerulus)', '정상 사구체: 얇은 모세혈관 고리가 열려 있고 메산지움 결절·기저막 비후 없음(원본 p.78 위).'),
 'aas': ('세동맥경화(arteriolosclerosis)', '세동맥경화: 당뇨병성 신병증의 「혈관」 병변 – 세동맥 벽이 두꺼워짐, 사구체 결절이 아님(원본 p.77).'),
 'athe':('죽상경화증(atherosclerosis)', '죽상경화증: 대동맥·큰·중간 동맥의 대혈관 병변(macrovascular disease) – 사구체·기저막 소견이 아님(원본 p.75).'),
 'mtcam':('수질암종의 칼시토닌 아밀로이드(amyloid)', '수질암종 아밀로이드: 갑상선 C세포 종양 사이질에 쌓이는 칼시토닌 유래 아밀로이드 – 췌장 섬 병변이 아님(원본 p.56–57).'),
 # 부신
 'aca': ('부신피질 샘종(adrenal cortical adenoma)', '부신피질 샘종: 단발(solitary)·경계 좋은(well-circumscribed) 5 cm 이하 노란 결절, 지방 많은 투명세포(lipid rich)와 호산성 세포(compact lipid poor)(원본 p.95–96).'),
 'acc': ('부신피질 암종(adrenal cortical carcinoma)', '부신피질 암종: 100 g 넘는 크고 얼룩덜룩한(variegated) 종괴에 괴사·출혈, 고형·넓은 잔기둥·큰 둥지 성장, reticulin 그물 소실, 피막·혈관 침윤(원본 p.97–99).'),
 'pheo':('크롬친화세포종(pheochromocytoma)', '크롬친화세포종: 경계 좋은 노란 황갈색(yellow-tan) 종괴, 중크롬산칼륨(potassium dichromate)에 짙은 갈색, Zellballen 모양, EM 분비 과립(원본 p.105–106).'),
 'acnh':('부신피질 결절 증식(adrenal cortical nodular hyperplasia)', '부신피질 결절 증식: 피막에 싸인 한 개 종괴가 아니라 양쪽 피질이 미만성·다결절로 두꺼워짐 – 경계가 안 보임(원본 p.86 · STT 약 01:25:03).'),
 'atro':('외인성 쿠싱의 부신피질 위축(cortical atrophy)', '외인성 쿠싱: 밖에서 들어온 스테로이드 때문에 ACTH가 눌려 부신피질이 얇게 위축됨 – 종괴가 없음(원본 p.86).'),
}

def C(k, stem, keys, basis, ok, src, notes=()):
    """keys[0] = 정답. 선지 = D 이름, 선지별 해설 = 정답은 '정답 – ' + ok, 나머지는 그 병의 사진 소견."""
    ch = [D[x][0] for x in keys]
    exps = ['정답 – ' + ok] + ['✖ ' + D[x][1] for x in keys[1:]]
    t = ('티야', k, stem, ch, 1, basis, exps, src)
    return t + (list(notes),) if notes else t

# tp-path-02: 선지가 질환이 아니라 선종 유형(전사인자)이라 C() 대신 직접 씀
T02 = ('티야', 'tp-path-02',
 '📷 뇌하수체 선종의 H&E(위)와 면역염색(아래, 전사인자 SF1) 사진이다. 아래 사진처럼 종양세포 핵이 갈색으로 염색될 때, 이 선종의 유형은?',
 ['생식샘자극호르몬세포 선종(gonadotroph adenoma)', '성장호르몬세포 선종(somatotroph adenoma)', '젖분비세포 선종(lactotroph adenoma)', '부신겉질자극호르몬세포 선종(corticotroph adenoma)', '갑상샘자극호르몬세포 선종(thyrotroph adenoma)'], 1,
 'SF1 핵 양성 = 생식샘자극호르몬세포 선종(gonadotroph adenoma, FSH·LH)이다. H&E만으로는 유형을 모르고, 전사인자(transcription factor) 면역염색으로 어떤 호르몬 계열인지 정한다.\n'
 '📷 사진 소견: 위 H&E – 비슷비슷한 둥근 핵의 세포가 판 모양(유형 구별 불가). 아래 SF1 면역염색 – 종양세포 핵이 거의 다 갈색(핵 양성).\n'
 '강의록 원본 p.9·12: Gonadotroph adenoma – SF1, GATA3, ERα – FSH, LH – mass effects · Somatotroph – PIT1 – GH · Lactotroph – PIT1, ERα – PRL · Corticotroph – TPIT – ACTH · Thyrotroph – PIT1, GATA3 – TSH.\n'
 '교수님(STT 약 09:31·11:22): 어떤 호르몬을 내는지는 전사인자를 염색해서 분류하고, SF1은 주로 gonadotroph와 연관된 전사인자라 이것으로 어떤 호르몬을 내는지 알 수 있다.',
 ['정답 – 사진 소견: SF1 핵 양성 → gonadotroph(FSH·LH), 증상은 주로 종괴 효과(mass effects).',
  '✖ 성장호르몬세포 선종: 전사인자 PIT1 양성(GH) – SF1이 아님(원본 p.9).',
  '✖ 젖분비세포 선종: PIT1·ERα 양성(PRL)(원본 p.9).',
  '✖ 부신겉질자극호르몬세포 선종: TPIT 양성(ACTH)(원본 p.9).',
  '✖ 갑상샘자극호르몬세포 선종: PIT1·GATA3 양성(TSH)(원본 p.9).'],
 E('9·12', '09:31·11:22'))

TQ = {'q39_path': [
# ── 뇌하수체 ──
C('tp-path-01', '📷 뇌하수체 부위 종괴의 조직 사진이다(왼쪽 H&E, 오른쪽 reticulin 염색 – 초록 원은 강의 자료의 표시). 진단으로 가장 알맞은 것은?',
  ['pa', 'npit', 'es', 'shee', 'pheo'],
  '뇌하수체 선종(pituitary adenoma)이다. H&E에서는 정상 세포와 비슷해 보여도, reticulin 염색에서 지지 그물이 없어진 것이 진단에 도움이 된다.\n'
  '📷 사진 소견: 왼쪽 H&E – 균일한 다각형 세포(uniform, polygonal cell)가 판(sheets) 모양으로 퍼짐. 오른쪽 reticulin(검은 섬유) 염색 – 위쪽 정상 샘은 그물이 세포 무리를 촘촘히 받치는데, 가운데 원 안(선종)은 그물이 거의 없음(reticulin 희박).\n'
  '강의록 원본 p.10–11: uniform, polygonal cell → sheets, cords · supporting connective tissue(reticulin) 희박 · 광학현미경으로는 유형 구별 불가 → 면역조직화학염색(IHC)으로 확인.\n'
  '교수님(STT 약 10:41–11:22): H&E만 보면 정상 샘세포처럼 보여 덩어리 정보 없이는 진단하기 어렵고, reticulin을 검게 염색하면 정상 쪽은 그물이 잘 받치지만 가운데 선종 쪽은 fiber가 없어진다.',
  '사진 소견: 균일한 다각형 세포가 판 모양, reticulin 그물이 가운데(선종)에서 없어짐.',
  E('10–11', '10:41–11:22')),
T02,
]}

TQ['q39_path'] += [
# ── 갑상선 염증 ──
C('tp-path-03', '📷 갑상선 절제 조직 사진이다(왼쪽 저배율, 오른쪽 위 고배율, 오른쪽 아래 비교용 부위). 진단으로 가장 알맞은 것은?',
  ['hash', 'gran', 'fnd', 'ptc', 'atc'],
  '하시모토 갑상선염(Hashimoto thyroiditis)이다. 정상 갑상선에는 거의 없는 림프조직이 종자중심(germinal center)을 만들며 늘어나고, 소포세포가 호산성세포(oncocytic cell)로 바뀐다.\n'
  '📷 사진 소견: 왼쪽 – 소포 사이에 짙은 보라색 림프구 침윤(mononuclear inflammatory infiltrate)이 띠처럼 퍼지고 동그란 종자중심이 보임. 오른쪽 위 – 림프구 사이 소포세포가 세포질이 많고 분홍색(eosinophilic, granular)인 호산성세포로 변함. 오른쪽 아래 – 비교용 정상 소포세포.\n'
  '강의록 원본 p.26–27: extensive infiltration by a mononuclear inflammatory infiltrate(small lymphocytes, plasma cells, well-developed germinal centers) · follicular cells – atrophy, oncocytic cells(abundant eosinophilic, granular cytoplasm).\n'
  '교수님(STT 약 24:34): 정상 갑상선은 소포로만 되어 있는데 하시모토에 걸리면 림프구 증식이 확실히 보이고, 동그란 종자중심도 생긴다. 오른쪽 아래 정상 소포세포에 비해 위쪽은 세포질이 많아지고 호산성인 oncocytic cell로 변했다.',
  '사진 소견: 종자중심을 가진 림프구 침윤 + 호산성세포(oncocytic cell).',
  E('26–27', '22:49–24:34')),
C('tp-path-04', '📷 통증이 있는 갑상선 종대 환자의 갑상선 조직 사진이다. 진단으로 가장 알맞은 것은?',
  ['gran', 'hash', 'fnd', 'mtc', 'atc'],
  '육아종 갑상선염(granulomatous thyroiditis, De Quervain thyroiditis)이다. 병 이름대로 육아종 염증(granulomatous inflammation)이 가장 특징적인 소견이다.\n'
  '📷 사진 소견: 염증세포 사이에 대식세포가 합쳐진 큰 다핵거대세포(multinucleate giant cell)가 보이고(오른쪽 가운데), 이 거대세포가 망가진 소포의 콜로이드를 둘러쌈. 둘레에 림프구·대식세포·형질세포가 모인 육아종.\n'
  '강의록 원본 p.29–31: 갑상선 통증의 가장 흔한 원인 · early – neutrophil microabscesses · later – lymphocytes, activated macrophages, plasma cells, multinucleate giant cells enclosing pools of colloid → granulomatous thyroiditis · late – fibrosis.\n'
  '교수님(STT 약 26:55–27:50): 활성화된 대식세포가 커지고 합쳐져 multinucleated giant cell을 만드는 육아종 염증이 가장 특징적이라 병 이름이 이렇게 붙었다.',
  '사진 소견: 다핵거대세포가 콜로이드를 둘러싼 육아종 염증.',
  E('29–31', '25:25–27:50')),
# ── 갑상선 양성 결절 ──
C('tp-path-05', '📷 여러 개의 결절로 커진 갑상선의 저배율 사진 두 장이다. 고배율에서 핵은 정상 소포세포와 같았다. 진단으로 가장 알맞은 것은?',
  ['fnd', 'fa', 'fc', 'ptc', 'hash'],
  '갑상선 소포결절병(thyroid follicular nodular disease, 다결절 갑상선종 multinodular goiter)이다. 크고 작은 소포가 섞인 비염증성 양성 증식이고, PTC 핵 소견이 없어야 진단한다.\n'
  '📷 사진 소견: 콜로이드가 가득 찬 크고 작은 소포(large and small follicles)가 마구 섞이고, 큰 소포는 낭(cystic space)처럼 늘어남. 뚜렷한 섬유성 피막으로 둘러싸인 한 개 종양이 아니고 주변 정상과 크게 다르지 않음. 침윤·유두 구조 없음.\n'
  '강의록 원본 p.35–38: multifocal non-inflammatory benign proliferation · admixture of large and small follicles · large follicles … colloid nodules · Nuclear features of papillary thyroid carcinoma are absent.\n'
  '교수님(STT 약 30:51–31:46): 큰 소포·작은 소포가 섞인 패턴이고 안쪽과 바깥쪽 정상과 크게 차이가 없는 것이 가장 큰 특징이다. 다만 고배율에서 PTC 핵 소견을 보이지 않아야 진단할 수 있다(진단에 가장 중요).',
  '사진 소견: 크고 작은 소포가 섞임, 피막으로 싸인 단일 종양 아님, PTC 핵 소견 없음.',
  E('35–38', '29:49–32:26')),
C('tp-path-06', '📷 갑상선 종양의 저배율 사진이다. 이 사진에서 보이는 구조를 이름에 붙인, 갑상선에서 가장 흔한 악성 종양은?',
  ['ptc', 'fc', 'mtc', 'pdtc', 'fnd'],
  '갑상선 유두암종(papillary thyroid carcinoma, PTC)이다. 섬유혈관 심을 종양세포가 둘러싼 유두 구조(papillary structure)가 많아 이름이 붙었다. 단, 진단은 유두 구조가 아니라 핵 소견(2개 범주 이상)으로 한다.\n'
  '📷 사진 소견: 가늘고 길게 가지 친 손가락 모양 구조가 빽빽함 – 가운데 섬유혈관 심(fibrovascular stalk)을 종양세포 한 층~여러 층이 덮음(papillary structure).\n'
  '강의록 원본 p.40–42: 갑상선암의 약 85% · Papillary structure: fibrovascular stalk covered by a single to multiple layers of neoplastic cells · 진단은 nuclear features(score 2–3).\n'
  '교수님(STT 약 33:57·35:41): fibrovascular core를 tumor cell이 둘러싼 패턴이 많이 보여 이름에 papillary가 들어갔지만, 그보다 더 중요한 것은 핵의 feature다. 유두 패턴만 보인다고 PTC로 진단하지 않는다.\n'
  '티야방(12/24 4교시): 「Fibrovascular 코어 … papillary structure … 그보다 더 중요한 것은 핵의 feature」.',
  '사진 소견: 섬유혈관 심을 종양세포가 덮은 유두 구조(papillary structure).',
  E('40–42', '33:57·35:41')),
C('tp-path-07', '📷 갑상선 종양의 고배율 사진 세 장이다(왼쪽, 오른쪽 위 – 화살표, 오른쪽 아래). 진단으로 가장 알맞은 것은?',
  ['ptc', 'fa', 'mtc', 'atc', 'fnd'],
  '갑상선 유두암종(PTC)이다. 세 사진은 PTC 핵 소견 – 염색질이 비어 보이는 간유리핵(ground-glass nuclei), 핵 고랑(nuclear grooves) – 과 사종체(psammoma body)다.\n'
  '📷 사진 소견: 왼쪽 – 핵이 크고 겹치며 속이 텅 빈 듯 투명(ground-glass, chromatin clearing). 오른쪽 위(화살표) – 커피콩처럼 핵에 길게 금이 간 핵 고랑(nuclear groove, 핵막 불규칙). 오른쪽 아래 – 동그란 층판 모양 보라색 석회화 = 사종체(psammoma body).\n'
  '강의록 원본 p.41·43: Nuclear features – ① size and shape(enlargement, elongation, overlapping, crowding) ② membrane irregularities(grooves, pseudo-inclusions) ③ chromatin(clearing) · nuclear score 2–3이면 진단.\n'
  '교수님(STT 약 35:41–36:33): 간유리핵은 염색질이 잘 안 채워져 핵이 텅 비어 보이는 clearing, 핵 고랑은 커피콩처럼 금이 간 membrane irregularity다. 사종체는 PTC만의 특징이 아니라 보일 수 있는 소견 정도(유두 끝 괴사 → 석회화).\n'
  '티야방(12/24 4교시): 「3개 특징 중 2개 이상을 보일 때만 PTC로 진단」 · 「PTC의 nuclear feature 여러 번 강조」.',
  '사진 소견: 간유리핵(clearing) + 핵 고랑(groove) → 핵 소견 2범주 이상, 사종체 동반.',
  E('41·43', '34:48–36:33')),
('티야', 'tp-path-08',
 '📷 갑상선 종양의 고배율 사진이다. 가운데 핵 안에 동그랗게 들어간 구조가 보인다. 이 소견의 이름과 의미로 옳은 것은?',
 ['핵내 위봉입체(intranuclear pseudo-inclusion) – PTC 핵막 불규칙 소견', '핵 고랑(nuclear groove) – 핵에 길게 금이 간 모양', '사종체(psammoma body) – 동그란 층판 석회화', '아밀로이드(amyloid) – 세포 밖에 쌓인 호산성 물질', '분비 과립(secretory granule) – 막에 싸인 과립'], 1,
 '핵 안에 세포질이 동그랗게 밀려 들어간 핵내 위봉입체(intranuclear pseudo-inclusion)로, 핵 고랑과 함께 핵막 불규칙(membrane irregularity) 범주의 PTC 핵 소견이다.\n'
 '📷 사진 소견: 크고 겹친 핵들 가운데, 한 핵 안에 경계가 뚜렷한 둥근 분홍빛 구멍(봉입체)이 있음. 주변 핵들도 염색질이 연하고 핵막이 울퉁불퉁함.\n'
 '강의록 원본 p.41·44: membrane irregularities – irregular nuclear membrane, grooves and pseudo-inclusions · p.44 호산성 위봉입체(intranuclear inclusions) 사진.\n'
 '교수님(STT 약 37:29·55:02): 핵 안에 동그랗게 inclusion이 들어간 패턴이 intranuclear pseudo-inclusion이고 groove와 함께 membrane irregularity 범주다. 세포검사로 진단할 때도 가장 중요하게 보는 소견이 inclusion이다.',
 ['정답 – 사진 소견: 핵 안의 둥근 봉입체 = 핵막 불규칙 → PTC 핵 소견.',
  '✖ 핵 고랑: 핵을 가로지르는 가는 선(커피콩 모양) – 동그란 구멍이 아님(원본 p.43 오른쪽 위).',
  '✖ 사종체: 세포 밖·유두 끝의 동그란 층판 석회화 덩어리, 짙은 보라색(원본 p.43–44).',
  '✖ 아밀로이드: 세포 사이 사이질에 쌓인 분홍 무정형 물질 – 수질암종(원본 p.57).',
  '✖ 분비 과립: 전자현미경에서 보이는 세포질 과립 – 수질암종·크롬친화세포종 EM(원본 p.57·106).'],
 E('41·44', '37:29·55:02')),
C('tp-path-09', '📷 갑상선 결절의 저배율(위)과 같은 결절의 고배율(아래) 사진이다. 피막 침윤·혈관 침윤은 없었다. 진단으로 가장 알맞은 것은?',
  ['fa', 'fnd', 'fc', 'ptc', 'mtc'],
  '소포샘종(follicular adenoma)이다. 얇은 섬유성 피막에 잘 싸인 양성 종양이 소포결절병과 구분되는 가장 중요한 점이고, 침윤이 없고 PTC 핵 소견이 없어야 한다.\n'
  '📷 사진 소견: 위 – 가운데 둥근 결절이 얇은 섬유성 피막(fibrous capsule)으로 둘러싸이고, 결절 안 소포가 바깥 정상 소포보다 훨씬 작아 정상과 확실히 구분됨. 아래 – 핵이 약간 크지만 투명(clearing)하지 않고 염색질·핵막이 정상에 가까움 → PTC 핵 소견 아님.\n'
  '강의록 원본 p.45–48: benign, encapsulated, follicular cell–derived neoplasm without invasion or the nuclear features of PTC · lack capsular or vascular invasion · RAS point mutation.\n'
  '교수님(STT 약 38:26·40:43–41:36): 소포결절병과 가장 구분할 수 있는 특징은 capsulation이 잘 되어 있는 것이다. 이 저배율 사진에서 가운데 동그란 것이 소포샘종이고 얇은 섬유성 피막으로 싸여 있다. 핵이 커져 있다고 PTC로 진단하지 않고 두 가지 이상 feature가 함께 보여야 한다.\n'
  '티야방(12/24 4교시): 「Nodular disease와 가장 구분할 수 있는 특징점은 Capsulation이 잘 되어 있는 것」.',
  '사진 소견: 얇은 섬유성 피막에 싸인 결절, 침윤 없음, PTC 핵 소견 없음.',
  E('45–48', '38:26–41:36')),
C('tp-path-10', '📷 갑상선 종괴의 육안 단면(위)과 피막 부위 현미경 사진(아래)이다. 진단으로 가장 알맞은 것은?',
  ['fa', 'fc', 'fnd', 'atc', 'ptc'],
  '소포샘종(follicular adenoma)이다. 육안에서 둥근 결절이 피막에 잘 싸여 있고, 현미경에서 피막을 뚫은 곳이 없다.\n'
  '📷 사진 소견: 위 – 정상 갑상선(짙은 적갈색) 옆에 매끈한 피막으로 둘러싸인 둥근 결절, 단면이 균일. 아래 – 결절 가장자리의 피막이 끊긴 곳 없이 매끈하게 이어짐(침윤 없음).\n'
  '강의록 원본 p.51 왼쪽(Follicular thyroid adenoma vs. carcinoma) · p.46: encapsulated, lack capsular or vascular invasion.\n'
  '교수님(STT 약 43:17): 왼쪽 그림은 adenoma로, 캡슐로 잘 둘러싸여 있고 invasion이 없는 패턴이다.',
  '사진 소견: 매끈한 피막에 싸인 둥근 결절, 피막을 뚫은 곳 없음.',
  E('51', '43:17')),
C('tp-path-11', '📷 갑상선 종괴의 육안 단면(위)과 피막 부위 현미경 사진(아래)이다. PTC 핵 소견은 없었다. 진단으로 가장 알맞은 것은?',
  ['fc', 'fa', 'fnd', 'ptc', 'hash'],
  '소포암종(follicular carcinoma)이다. 세포 모양으로는 소포샘종과 구별이 안 되고, 피막(또는 혈관) 침윤이 있으면 암종이다.\n'
  '📷 사진 소견: 위 – 여러 덩이로 갈라진 큰 종괴가 피막 밖으로 불룩 튀어나옴. 아래 – 종양이 피막을 뚫고 바깥으로 나온 부분(capsular invasion).\n'
  '강의록 원본 p.50–51: no reliable cytologic difference between follicular adenomas and minimally invasive follicular carcinomas → capsular and/or vascular invasion으로 구분.\n'
  '교수님(STT 약 42:32–43:17): invasion이 없으면 adenoma, 있으면 carcinoma. 오른쪽처럼 캡슐을 뚫고 나오는 부분이 있으면 carcinoma로 진단한다.\n'
  '티야방(12/24 4교시): 「cytologic difference가 follicular adenoma와 carcinoma는 없고 가장 중요한 지점은 capsular 또는 vascular invasion 유무」.',
  '사진 소견: 종양이 피막을 뚫고 나옴(capsular invasion), PTC 핵 소견 없음.',
  E('50–51', '42:32–43:17')),
C('tp-path-12', '📷 갑상선 종양 두 개의 육안 단면이다(왼쪽: 피막에 싸인 종괴, 오른쪽: 갑상선 실질 전체로 퍼진 종괴). PTC 핵 소견은 없고 현미경에서 피막·혈관을 뚫은 소견이 있었다. 진단으로 가장 알맞은 것은?',
  ['fc', 'fa', 'fnd', 'mtc', 'hash'],
  '소포암종(follicular carcinoma)이다. WHO 2022는 침윤 정도에 따라 최소 침윤형(피막 침윤만) → 피막 혈관침윤형(혈관 4개 미만 limited / 4개 이상 extensive) → 광범위 침윤형(육안으로 실질 침윤)으로 나눈다.\n'
  '📷 사진 소견: 왼쪽 – 피막이 보이는 종괴(육안은 샘종처럼 보여도 현미경 침윤이 있으면 암종). 오른쪽 – 노랗고 울퉁불퉁한 종양이 갑상선 실질을 육안으로 넓게 침윤(grossly apparent invasion → widely invasive).\n'
  '강의록 원본 p.52: Minimally invasive(capsular invasion only) · Encapsulated angioinvasive(vascular invasion: limited <4 foci / extensive ≥4 foci) · Widely invasive(grossly apparent invasion through the thyroid parenchyma).\n'
  '교수님(STT 약 43:17–43:52): 침윤 정도에 따라 minimally invasive와 widely invasive로 나누고, angioinvasive는 침범한 혈관이 4개보다 적으면 limited, 4개 이상이면 extensive.',
  '사진 소견: 침윤 정도만 다른 소포암종 – 오른쪽은 육안으로 실질 침윤(widely invasive).',
  E('52', '43:17–43:52')),
C('tp-path-13', '📷 피막에 싸인 갑상선 소포 종양의 피막 부위 사진이다(위 두 장, 아래 세 장). PTC 핵 소견은 없었다. 진단으로 가장 알맞은 것은?',
  ['fc', 'fa', 'fnd', 'ptc', 'pdtc'],
  '소포암종(follicular carcinoma)이다. 위 사진은 종양이 피막을 완전히 뚫은 피막 침윤(capsular invasion), 아래 사진은 피막 안 혈관 속으로 들어간 종양(vascular invasion)이다.\n'
  '📷 사진 소견: 위 – 종양세포 덩이가 섬유성 피막을 끝까지 뚫고 바깥으로 나감(단순히 밀어낸 것이 아님). 아래 – 피막 혈관 안에 종양세포 덩이가 떠 있거나 혈관벽에 붙음.\n'
  '강의록 원본 p.53: Capsular invasion(Yes/No/Not yet 그림) · Vascular invasion 사진.\n'
  '교수님(STT 약 43:52–44:48): 캡슐을 완전히 뚫어야 invasion이라고 인정하고, 캡슐을 조금 pushing한 것은 invasion이 아니다. 완전히 뚫어야 carcinoma로 진단한다.',
  '사진 소견: 피막을 완전히 뚫음(capsular invasion) + 혈관 안 종양(vascular invasion).',
  E('53', '43:52–44:48')),
# ── 갑상선 기타 악성 ──
C('tp-path-14', '📷 갑상선 종양의 H&E(왼쪽 큰 사진)와 오른쪽 위·가운데·아래의 특수검사 사진이다(위: 면역염색, 가운데: 특수염색 편광, 아래: 전자현미경). 진단으로 가장 알맞은 것은?',
  ['mtc', 'ptc', 'atc', 'gran', 'pdtc'],
  '수질암종(medullary thyroid carcinoma)이다. 소포세포가 아닌 부소포세포(C cell)에서 생겨 칼시토닌을 만들고, 이것이 아밀로이드로 쌓인다.\n'
  '📷 사진 소견: 왼쪽 H&E – 다각형 세포 둥지 사이에 분홍색 무정형 물질(아밀로이드)이 쌓임. 오른쪽 위 – 칼시토닌(calcitonin) 면역염색에서 종양 전체 갈색 양성. 가운데 – Congo red 편광에서 사과녹색(apple-green) = 아밀로이드. 아래 – 전자현미경의 막에 싸인 전자밀도 높은 과립(membrane-bound electron-dense granules).\n'
  '강의록 원본 p.54–57: parafollicular cells(C cells) 유래, calcitonin 분비 · polygonal to spindle-shaped cells(nests, trabeculae, follicles) · amyloid deposits derived from calcitonin · EM electron-dense granules.\n'
  '교수님(STT 약 47:34–48:20): 다각형 세포 사이 eosinophilic material이 아밀로이드이고, Congo red 염색 편광에서 apple green이면 아밀로이드다. 진단에 가장 도움이 되는 것은 칼시토닌 염색 양성이다.\n'
  '티야방(12/24 4교시, 형성평가 Q1): 「Eosinophilic material이 보임 → amyloid의 침착: MTC」.',
  '사진 소견: 세포 사이 아밀로이드 + 칼시토닌 양성 + Congo red 사과녹색 + EM 분비 과립.',
  E('54–57', '46:34–48:20')),
C('tp-path-15', '📷 갑상선 종양의 사진 네 장이다(왼쪽 위: 동그란 둥지, 오른쪽 위·왼쪽 아래: 고형·길게 늘어선 배열, 오른쪽 아래: 가운데가 죽은 부분). PTC 핵 소견은 없었다. 진단으로 가장 알맞은 것은?',
  ['pdtc', 'atc', 'mtc', 'fc', 'ptc'],
  '저분화 갑상선암종(poorly differentiated thyroid carcinoma, PDTC)이다. 섬 모양·잔기둥·고형 성장에 PTC 핵 소견이 없고, 유사분열 증가·종양 괴사·뒤엉킨 핵 중 하나 이상이 있으면 진단한다(Turin).\n'
  '📷 사진 소견: 왼쪽 위 – 동그란 종양 둥지가 섬처럼 떨어진 섬 모양 성장(insular). 오른쪽 위 – 고형 성장(solid). 왼쪽 아래 – 길게 줄지어 선 잔기둥 성장(trabecular). 오른쪽 아래 – 가운데가 연분홍으로 죽은 종양 괴사(tumor necrosis).\n'
  '강의록 원본 p.58–60: PDTC – solid/trabecular/insular growth, absence of nuclear features of PTC, mitotic count ≥3/2 mm² · tumor necrosis · convoluted nuclei 중 하나 이상.\n'
  '교수님(STT 약 49:16–50:11): 동그란 네스트로 있는 것을 섬 모양 insular라 하고, 길게 배열된 trabecular, solid에 가까운 패턴을 보이며, 진단에 필요한 조건 중 tumor necrosis 사진이다.',
  '사진 소견: insular·trabecular·solid 성장 + 종양 괴사, PTC 핵 소견 없음.',
  E('58–60', '48:20–50:11')),
C('tp-path-16', '📷 노인의 빠르게 커지는 갑상선 종괴 사진 네 장이다(왼쪽 위: 길쭉한 세포, 아래 두 장: 크고 모양이 제각각인 세포, 오른쪽 위: 다른 분화를 보이는 부위). 진단으로 가장 알맞은 것은?',
  ['atc', 'pdtc', 'mtc', 'gran', 'ptc'],
  '역형성암종(anaplastic thyroid carcinoma, ATC)이다. 분화가 없는 종양이라 생김새부터 악성도가 매우 높다 – 크고 다형성인 거대세포, 육종 같은 방추세포, 둘의 혼합, 편평 분화.\n'
  '📷 사진 소견: 왼쪽 위 – 육종처럼 길쭉한 방추세포(spindle cells, sarcomatous). 왼쪽 아래·오른쪽 아래 – 핵이 크고 모양이 제각각인 다형성 거대세포(large, pleomorphic giant cells). 오른쪽 위 – 편평 분화(squamous differentiation) 부위.\n'
  '강의록 원본 p.61–63: highly aggressive, undifferentiated · 65–75세 · large pleomorphic giant cells(osteoclast-like 포함) · spindle cells · mixed · squamous features(WHO 2022: 갑상선 편평세포암종은 ATC의 아형).\n'
  '교수님(STT 약 51:07–51:51): 커지고 spindle한 모양, giant cell 형태, pleomorphism이 심한 패턴이고, 여기는 squamous differentiation 부위로 갑상선에서 squamous carcinoma가 보이면 anaplastic 쪽으로 분류한다.',
  '사진 소견: 방추세포 + 다형성 거대세포 + 편평 분화 – 분화 없음.',
  E('61–63', '50:11–51:51')),
# ── 내분비 췌장·당뇨 ──
C('tp-path-17', '📷 당뇨병 환자의 췌장 사진이다(가운데 랑게르한스섬). 이 사진 소견과 맞는 것은?',
  ['t1', 't2', 'nisl', 'mtcam', 'hash'],
  '1형 당뇨병의 췌도염(insulitis)이다. 조절 T세포 기능 이상으로 섬에 염증이 생겨 섬이 위축되고 β세포가 없어진다.\n'
  '📷 사진 소견: 둘레 외분비샘꽈리(보라색) 사이의 섬(가운데 연한 부분)에 작고 둥근 짙은 핵의 림프구가 잔뜩 몰려듦(insulitis). 섬 세포는 줄어 있음. 아밀로이드 같은 무정형 물질 없음.\n'
  '강의록 원본 p.73: Type 1 DM – Islet cells: insulitis, islet atrophy, β-cell depletion · dysfunction in regulatory T cells.\n'
  '교수님(STT 약 58:42): 1형의 조직 소견은 내분비 섬의 염증 = 인슐라이티스, 염증으로 인한 위축, β세포가 없어지는 것이다.',
  '사진 소견: 섬 안팎 림프구 침윤(insulitis), 섬 위축.',
  E('73', '58:42')),
C('tp-path-18', '📷 비만한 성인 당뇨병 환자의 췌장 사진이다(가운데 랑게르한스섬). 이 사진 소견과 맞는 것은?',
  ['t2', 't1', 'nisl', 'mtcam', 'dnks'],
  '2형 당뇨병의 섬 아밀로이드 침착(amyloid deposition)이다. 인슐린 저항성 때문에 β세포가 과로하다 지쳐 없어지고, 염증 대신 아밀로이드가 쌓인다.\n'
  '📷 사진 소견: 섬 자리(가운데)를 연분홍 무정형 물질(아밀로이드)이 채우고 섬 세포는 가장자리에 조금만 남음. 림프구 침윤(염증) 없음.\n'
  '강의록 원본 p.73: Type 2 DM – Islet cells: no insulitis, amyloid deposition, mild β-cell depletion · insulin resistance, failure of compensation by β-cells.\n'
  '교수님(STT 약 59:38): 2형은 염증으로 파괴되는 것이 아니고 인슐린을 과도하게 내다 지쳐 없어지는 패턴이라, 섬에 염증은 없고 amyloid deposition이 보이는 것이 조직학적 특징이다.',
  '사진 소견: 섬 안 아밀로이드, 염증 없음.',
  E('73', '59:38')),
('티야', 'tp-path-19',
 '📷 오래된 당뇨병 환자의 신장 사구체 전자현미경 사진이다(B = 기저막, U = 요공간 쪽). 이 사진의 소견은?',
 [D['gbm'][0], '정상 사구체 기저막(300–400 nm)', D['dnks'][0], '아밀로이드 침착(amyloid deposition)', '막에 싸인 전자밀도 과립(secretory granules)'], 1,
 '당뇨병성 신병증의 사구체 모세혈관 기저막 비후(capillary basement membrane thickening)다. 고혈당으로 생긴 최종당화산물(AGEs)이 세포가 기저막 기질을 많이 만들게 해 기저막이 두꺼워진다(당뇨 미세혈관병의 가장 주요한 특징).\n'
 '📷 사진 소견: B로 표시된 회색 띠(사구체 기저막)가 구불구불하며 매우 두꺼움(markedly thickened GBM) – 정상(300–400 nm, 원본 p.78 왼쪽 위)과 비교하면 여러 배.\n'
 '강의록 원본 p.76–78: diffuse thickening of basement membranes, most evident in the capillaries · Capillary Basement Membrane Thickening · Normal GBM 300–400 nm vs. Markedly thickened GBM.\n'
 '교수님(STT 약 01:02:07·01:03:33): AGE가 기저막 기질을 많이 만들게 해 basement membrane thickening이 가장 주요한 특징이고, 정상 GBM은 300–400 nm인데 DM에서는 굉장히 두꺼워진다. 두꺼워져도 오히려 더 약해진다(새는 혈관).',
 ['정답 – 사진 소견: 전자현미경에서 기저막(B)이 정상보다 훨씬 두꺼움.',
  '✖ 정상 GBM: 얇고 고른 띠(300–400 nm)(원본 p.78 왼쪽 위).',
  '✖ ' + D['dnks'][1],
  '✖ 아밀로이드: 2형 당뇨 췌도·수질암종에서 보는 세포 밖 무정형 물질 – 기저막 띠 비후가 아님(원본 p.57·73).',
  '✖ 분비 과립: 수질암종·크롬친화세포종 세포질 안의 검은 점 과립(원본 p.57·106).'],
 E('76–78', '01:02:07–01:03:33')),
('티야', 'tp-path-20',
 '📷 오래된 당뇨병 환자의 신장 조직(PAS 염색) 사진이다. 이 사진의 소견은?',
 [D['dnks'][0], D['nglo'][0], D['aas'][0], D['athe'][0], '2형 당뇨병 섬 아밀로이드(amyloid deposition)'], 1,
 '당뇨병성 신병증의 결절성 사구체경화(nodular glomerulosclerosis, Kimmelstiel-Wilson lesion)다. 메산지움 경화가 둥그렇게 뭉치면 Kimmelstiel-Wilson 결절이라 부른다.\n'
 '📷 사진 소견: 사구체 안 메산지움 자리에 PAS로 진한 자주색인 둥근 결절이 여러 개(Kimmelstiel-Wilson nodule), 모세혈관 고리는 결절 둘레로 밀려남. 모세혈관 벽(기저막)도 두꺼움.\n'
 '강의록 원본 p.77–78: Glomerular lesions – ① capillary basement membrane thickening ② diffuse mesangial sclerosis ③ nodular glomerulosclerosis(Kimmelstiel-Wilson lesion) · renal vascular lesions – arteriolosclerosis.\n'
 '교수님(STT 약 01:02:57·01:03:33): 메산지움 쪽 sclerosis가 둥그레지면 Kimmelstiel-Wilson 결절이라 부르는 동그란 nodular sclerosis 형태로 보이고, 광학현미경에서도 메산지움에 둥그렇게 생긴 결절로 보인다.',
 ['정답 – 사진 소견: 메산지움에 둥근 PAS 양성 결절(KW nodule).',
  '✖ ' + D['nglo'][1],
  '✖ ' + D['aas'][1],
  '✖ ' + D['athe'][1],
  '✖ 섬 아밀로이드: 췌장 랑게르한스섬의 무정형 물질 – 신장 사구체 결절이 아님(원본 p.73).'],
 E('77–78', '01:02:57–01:03:33')),
# ── 부신 ──
C('tp-path-21', '📷 부신 절제 검체의 육안 사진이다(자 눈금 cm). 진단으로 가장 알맞은 것은?',
  ['aca', 'acc', 'pheo', 'acnh', 'atro'],
  '부신피질 샘종(adrenal cortical adenoma)이다. 단발·경계 좋은 5 cm 이하의 작은 노란 결절이 전형적이다.\n'
  '📷 사진 소견: 부신에 붙은 둥근 결절 하나, 크기 약 2–3 cm(자 눈금), 경계가 매끈하고 단면이 노란색(지방 많은 피질세포) – 출혈·괴사 없음.\n'
  '강의록 원본 p.95: Macroscopic – solitary, well-circumscribed, measuring ≤50 mm, weighing <50–100 g.\n'
  '교수님(STT 약 01:16:33): 양성이라 주로 solitary하게 생기고 경계가 좋고 크기는 5 cm 정도까지다.',
  '사진 소견: 단발·경계 좋은 작은 노란 결절, 출혈·괴사 없음.',
  E('95', '01:16:33')),
C('tp-path-22', '📷 부신 종양의 현미경 사진이다(위: 세포질이 투명한 세포, 아래: 세포질이 진한 분홍색인 세포). 종괴는 작고 경계가 좋았다. 진단으로 가장 알맞은 것은?',
  ['aca', 'acc', 'pheo', 'acnh', 'atro'],
  '부신피질 샘종(adrenal cortical adenoma)이다. 정상 부신피질 세포를 닮은 세포 – 지방 많은 투명세포(lipid rich, 속상대 닮음)와 호산성 세포(compact lipid poor, 망상대 닮음) – 로 되어 있다.\n'
  '📷 사진 소견: 위 – 세포질이 맑고 투명한(clear) 지방 많은 세포가 정상 피질처럼 둥지·기둥으로 배열(lipid rich cells, zona fasciculata 닮음). 아래 – 세포질이 진한 분홍색인 큰 호산성 세포(compact lipid poor, large oncocytic cells, zona reticularis 닮음). 고형·괴사 없음.\n'
  '강의록 원본 p.96: Composing cells – lipid rich cells(resembling the zona fasciculata) · compact lipid poor cells(large oncocytic cells with intensely eosinophilic cytoplasm, resembling the zona reticularis).\n'
  '교수님(STT 약 01:16:33): 정상 부신피질 세포로 되어 있고, lipid가 많아 투명한 세포는 fasciculata 쪽, eosinophilic한 lipid poor cell은 reticularis 쪽에 많은 세포다.',
  '사진 소견: 정상 피질을 닮은 투명세포(lipid rich) + 호산성 세포(lipid poor).',
  E('96', '01:16:33')),
C('tp-path-23', '📷 부신 종괴의 육안 사진 세 장이다(위: 절반으로 자른 큰 종괴, 아래 두 장: 단면). 무게는 약 300 g이었다. 진단으로 가장 알맞은 것은?',
  ['acc', 'aca', 'pheo', 'acnh', 'atro'],
  '부신피질 암종(adrenal cortical carcinoma)이다. 100 g이 넘는 큰 단발 종괴로, 단면이 얼룩덜룩하고 괴사·출혈이 흔하다.\n'
  '📷 사진 소견: 위 – 자 눈금보다 훨씬 큰 종괴, 단면에 적갈색 출혈과 괴사가 섞임. 아래 – 노란색~황갈색과 붉은색이 뒤섞인 얼룩덜룩한(variegated) 단면, 결절이 있어 종양 안 이질성을 보임.\n'
  '강의록 원본 p.97: Large, solitary heterogenous tumors > 100 g · yellowish-tan variegated cut surface with nodularity · necrosis and hemorrhage frequent(high-grade) · gross extension into large veins.\n'
  '교수님(STT 약 01:17:28): carcinoma는 adenoma보다 크고 necrosis나 hemorrhage가 많이 관찰된다.',
  '사진 소견: 크고 얼룩덜룩한 단면 + 출혈·괴사.',
  E('97', '01:17:28')),
C('tp-path-24', '📷 부신피질 종양의 H&E(위)와 reticulin 염색(아래 왼쪽: 비교용 정상·샘종, 아래 오른쪽: 이 종양) 사진이다. 진단으로 가장 알맞은 것은?',
  ['acc', 'aca', 'pheo', 'acnh', 'atro'],
  '부신피질 암종(adrenal cortical carcinoma)이다. 샘종과 달리 고형·넓은 잔기둥·큰 둥지로 자라고, 그래서 reticulin 그물이 없어진다(Reticulin algorithm의 전제 조건).\n'
  '📷 사진 소견: 위 – 정상 피질 배열 없이 빽빽한 고형(solid) 성장. 아래 왼쪽 – reticulin 그물이 작은 세포 무리를 하나하나 감싼 정상(보존). 아래 오른쪽 – 그물이 끊기고 없어짐(loss of reticulin framework).\n'
  '강의록 원본 p.98·100: solid, broad trabecular, or large nested growth → loss of reticulin framework · Reticulin algorithm: altered reticulin framework + mitotic count >5/10 mm² · tumor necrosis · vascular invasion 중 하나 → malignancy.\n'
  '교수님(STT 약 01:17:28·01:19:09): carcinoma는 정상 부신에서 안 보이는 solid·trabecular·큰 nest 패턴을 보이고, reticulin을 염색하면 정상·adenoma는 잘 유지되는데 carcinoma에서는 구조가 없어진다.',
  '사진 소견: 고형 성장 + reticulin 그물 소실.',
  E('98·100', '01:17:28–01:19:09')),
C('tp-path-25', '📷 부신피질 종양 가장자리의 현미경 사진이다(위: 피막 부위, 아래: 혈관). 진단으로 가장 알맞은 것은?',
  ['acc', 'aca', 'pheo', 'acnh', 'atro'],
  '부신피질 암종(adrenal cortical carcinoma)이다. 종양 가장자리에서 피막 침윤(capsular invasion)과 혈관 침윤(vascular invasion)을 보고, 혈관 침윤은 악성의 매우 믿을 만한 기준이다.\n'
  '📷 사진 소견: 위 – 종양세포(보라색)가 분홍색 섬유성 피막을 뚫고 들어감. 아래 – 혈관 안에 종양세포 덩이가 가득 차 있음(vascular invasion).\n'
  '강의록 원본 p.99–100: tumor invasion(capsular, lymphatic, vascular) is assessed at the tumor periphery · vascular invasion – highly reliable criterion of malignancy · Modified Weiss system(capsular invasion 1점 등, 3점 이상 악성).\n'
  '교수님(STT 약 01:18:26): carcinoma이기 때문에 캡슐이나 혈관 침윤이 많이 보일 수 있고, 한두 가지가 아니라 mitosis·clear cell 비율·atypical mitosis·necrosis·캡슐 침윤을 점수로 매겨 판단한다.',
  '사진 소견: 피막 침윤 + 혈관 안 종양(vascular invasion).',
  E('99–100', '01:18:26–01:19:09')),
C('tp-path-26', '📷 고혈압 환자의 부신 종괴 육안 사진이다(위: 단면, 아래: 같은 종양의 신선 조직(왼쪽)과 어떤 용액에 담근 뒤(오른쪽)). 진단으로 가장 알맞은 것은?',
  ['pheo', 'aca', 'acc', 'acnh', 'atro'],
  '크롬친화세포종(pheochromocytoma)이다. 경계가 좋은 종괴이고, 신선 조직을 중크롬산칼륨(potassium dichromate)에 담그면 저장된 카테콜아민이 산화되어 짙은 갈색이 된다.\n'
  '📷 사진 소견: 위 – 피막으로 경계가 좋은(well demarcated) 종괴, 단면은 출혈로 붉은 부분이 섞인 황갈색. 아래 – 왼쪽 신선 조직은 노란 황갈색(yellow-tan), 오른쪽 중크롬산칼륨 처리 뒤 짙은 갈색(dark brown).\n'
  '강의록 원본 p.103·105: 크롬친화세포 종양, 수술로 고칠 수 있는 고혈압(surgically correctable hypertension) · average 100 g · well demarcated · yellow-tan · potassium dichromate → dark brown(oxidation of stored catecholamines).\n'
  '교수님(STT 약 01:22:30–01:23:01): 악성으로 분류하지만 경계는 비교적 좋고 노란색·갈색 빛을 띠며, potassium dichromate로 처리하면 노란 갈색에서 짙은 갈색으로 바뀌는데 이유는 catecholamine 산화다.',
  '사진 소견: 경계 좋은 황갈색 종괴 + 중크롬산칼륨에 짙은 갈색.',
  E('103·105', '01:20:34–01:23:01')),
C('tp-path-27', '📷 부신 수질 종양의 현미경 사진이다(위: 저배율, 아래 왼쪽: 고배율, 아래 오른쪽: 전자현미경). 진단으로 가장 알맞은 것은?',
  ['pheo', 'aca', 'acc', 'mtc', 'pdtc'],
  '크롬친화세포종(pheochromocytoma)이다. 가장 흔한 현미경 모양은 Zellballen pattern이고, 카테콜아민을 내는 세포라 전자현미경에서 분비 과립이 보인다.\n'
  '📷 사진 소견: 위 – 가는 혈관·지지세포가 둘러싼 작은 둥근 종양세포 둥지(Zellballen pattern). 아래 왼쪽 – 정상 크롬친화세포를 닮은 세포(가운데 큰 핵 하나는 다형성). 아래 오른쪽 – 세포질에 막에 싸인 검은 전자밀도 분비 과립(membrane-bound, electron-dense secretory granules).\n'
  '강의록 원본 p.106: Zellballen – nests of tumor cells surrounded by supporting sustentacular cells, supplied by a rich vascular network · cells resembling normal chromaffin cells · EM secretory granules.\n'
  '교수님(STT 약 01:23:01–01:23:53): 젤발렌 패턴이 가장 흔하고, 혈관 지지 구조에 둘러싸인 동그란 종양 둥지다. 세포는 정상 크롬친화세포를 닮았고 카테콜아민을 분비하므로 전자현미경에서 과립이 보인다.',
  '사진 소견: Zellballen 둥지 + 크롬친화세포 닮은 세포 + EM 분비 과립.',
  E('106', '01:23:01–01:23:53')),
]
