# 야마 선지별 해설 · 혈관 질환 및 인터벤션 치료(y_vasc). 태그 c=🎓올해 수업(한영민 12/2 5교시 강의록 「Trauma Intervention」·STT) / w=📚학습지에만 / k=🧠수업 외 지식
# 올해 수업은 외상 인터벤션뿐 – ABI·AAA(EVAR)·DVT·신동맥 협착·대동맥 박리 진단은 올해 강의록·STT에 없음(학습지 해설 근거 → w, 일반 지식 → k).
def _A(ans,xs): return [(('정답 – ' if ans==i else '')+t,g) for i,(t,g) in enumerate(xs,1)]
_NA=('학습지에 선지가 복원되지 않은 칸','w')
def _abi(vals,ans,r,l,bra,rv,lv):   # vals: [(R,L) or None]
  out=[]
  for v in vals:
    if v is None: out.append(_NA); continue
    a,b=v
    if (a,b)==(rv,lv): out.append(('Rt %d/%d = %s, Lt %d/%d = %s – 각 발목 수축기압 ÷ 높은 쪽 상완 수축기압(학습지 해설)'%(r,bra,rv,l,bra,lv),'w'))
    else: out.append(('%s/%s – 실제 Rt %s, Lt %s와 다름'%(a,b,rv,lv),'w'))
  return _A(ans,out)
A1=dict(r=195,l=184,bra=172,rv='1.13',lv='1.07'); A2=dict(r=158,l=94,bra=186,rv='0.85',lv='0.51')
_IR='EVAR = 신동맥 아래 복부대동맥류에 대퇴동맥으로 스텐트그라프트(학습지 해설). 올해 강의록은 흉부대동맥 외상의 TEVAR(p.12–13)만'
X = {
('vasc-dcir',2025,'객3'):_A(1,[
  ('틀린 설명 – 강의록 p.33 「1. 넓은 범위의 색전술을 허용」; STT 약 43:05 「열등(넓은) 범위의 색전술을 하는 거예요. 일단 환자는 살리고 봐야 되니까」','c'),
  ('맞음 – p.33 「2. 일시적 풍선 폐색 또는 REBOA를 고려」, p.34 zone','c'),
  ('맞음 – p.33 「3. NBCA를 적극적으로 사용」','c'),
  ('맞음 – p.33 「4. … 단순하고 신속한 시술로 전환」','c'),
  ('맞음 – p.33 「5. … (hybrid emergency room)」, p.35','c')]),
('vasc-ti',2025,'객4'):_A(5,[
  ('맞음 – p.6 「within 60 minutes」 ideal time cutoff(ACS COT)','c'),
  ('맞음 – p.6 「improves survival, reduces morbidity and decreases operative blood loss」','c'),
  ('맞음 – p.6 「Effective in liver, spleen, kidneys and pelvis」(별표)','c'),
  ('맞음 – p.6 「Limited utility in bowel or pancreas」(별표)','c'),
  ('틀린 설명 – p.14 「Most bleeding … is venous or bony origin」, 동맥은 약 10%; STT 약 29:40','c')]),
('vasc-ti22',2022,'객33'):_A(4,[
  ('틀림 – 전통적 역할은 혈역학적으로 「안정적인」 환자의 NOM 일부(강의록 p.3)','c'),
  ('틀림 – 간·골반은 곁순환이 풍부해 색전 후 허혈 합병증이 적음(p.19), 색전술이 효과적(p.6)','c'),
  ('틀림 – 장·췌장은 limited utility(p.6)','c'),
  ('맞음 – 비장동맥 색전술은 혈역학적으로 안정되고 AAST IV/V·vascular injury가 있을 때(p.20)','c'),
  ('틀림 – DCIR은 넓은 범위 색전·REBOA 등 「보다 적극적이고 즉각적인」 대응으로 생명을 구하는 것이 목표(p.32–33)','c')]),
('vasc-abi1',2021,'객15'):_abi([('0.93','0.93'),('1.13','1.07'),('0.93','1.07'),('1.08','1.06'),('1.16','0.93')],2,**A1),
('vasc-abi1',2020,'객1'):_abi([('0.83','0.83'),('0.83','1.07'),('1.13','1.07'),('1.07','1.20'),('1.07','0.83')],3,**A1),
('vasc-abi1',2019,'객1'):_abi([('0.83','0.83'),('0.83','1.07'),('1.13','1.07'),('1.07','1.20'),('1.07','0.83')],3,**A1),
('vasc-abi1',2018,'객1'):_abi([('0.93','0.93'),('1.13','1.07'),('0.93','1.07'),None,None],2,**A1),
('vasc-abi2',2021,'객16'):_abi([('1.98','1.17'),('1.17','1.98'),('0.85','1.07'),('0.85','0.51'),('0.51','1.98')],4,**A2),
('vasc-abi2',2020,'객2'):_abi([('1.98','1.17'),('1.17','1.98'),('0.85','1.07'),('0.85','0.51'),('0.51','1.98')],4,**A2),
('vasc-abi2',2019,'객2'):_abi([('1.98','1.17'),('1.17','1.98'),('0.85','1.07'),('0.85','0.51'),('0.51','1.98')],4,**A2),
('vasc-abi2',2018,'객2'):_abi([('1.17','1.21'),('0.85','1.19'),('0.85','0.51'),('0.51','1.84'),('0.98','1.96')],3,**A2),
('vasc-abi2',2017,'객25'):_abi([None,None,('0.85','0.51'),None,None],3,**A2),
('vasc-abi3',2016,'객19'):_A(1,[
  ('오른쪽 발목 최고 128/144 = 0.89, 왼쪽 발목 최고 57/144 = 0.40(팔은 높은 쪽 144)','w'),
  ('1.00/0.59 – 계산값과 다름','w'),('0.44/1.00 – 계산값과 다름','w'),('1.11/0.90 – 계산값과 다름','w'),('0.48/1.00 – 계산값과 다름','w')]),
('vasc-aaa',2021,'객17'):_A(5,[
  ('suprarenal 아님 – 동맥류가 신동맥 아래(학습지 해설)','w'),('PTA·stent는 협착 치료, 동맥류는 stent graft','k'),
  ('thoracic 아님 – 복부(pulsatile abdominal mass). TEVAR는 올해 강의록 p.12–13(외상성 대동맥)','c'),('thoracic 아님, PTA 아님','k'),
  ('infrarenal aortic aneurysm – EVAR. '+_IR,'w')]),
('vasc-aaa',2020,'객3'):_A(4,[
  ('abdominal은 맞지만 「더 자세하게」 infrarenal로 물음(학습지 해설)','w'),('suprarenal 아님, PTA 아님','w'),('suprarenal 아님','w'),
  ('infrarenal aortic aneurysm – EVAR. '+_IR,'w'),('PTA·stent 아님 – 동맥류는 stent graft','k')]),
('vasc-aaa',2018,'객3'):_A(3,[
  ('suprarenal 아님, PTA 아님','w'),('PTA·stent 아님','k'),('infrarenal aortic aneurysm, EVAR. '+_IR,'w'),
  ('abdominal보다 infrarenal이 더 정확(2016 객20 해설)','w'),('suprarenal 아님','w')]),
('vasc-aaa',2017,'객22'):_A(3,[
  ('thoracic 아님 – 복부 종괴','w'),('suprarenal 아님','w'),('Infrarenal aortic aneurysm, EVAR. '+_IR,'w'),
  ('dissection 아님 – 동맥류','k'),('Takayasu 아님','k')]),
('vasc-aaa',2016,'객20'):_A(2,[
  ('thoracic 아님','w'),('Infrarenal aortic aneurysm, EVAR. '+_IR,'w'),('suprarenal 아님','w'),('dissection 아님','k'),('Takayasu 아님','k')]),
('vasc-dvt',2021,'객18'):_A(1,[
  ('DVT with stent – 왼쪽 사진 IVC filter·혈류 감소, 오른쪽 혈전용해 후 stent(학습지 해설; 올해 수업엔 DVT 없음)','w'),
  ('항응고만으로는 사진의 시술(stent)과 맞지 않음','w'),('Takayasu는 동맥 질환','k'),('FMD는 동맥(신동맥) 질환','k'),('ASO는 동맥경화성 폐색','k')]),
('vasc-dvt',2020,'객4'):_A(4,[
  ('ASO는 동맥 질환','k'),('FMD는 동맥 질환','k'),('Takayasu는 동맥 질환','k'),
  ('DVT with stent – 2021 객18과 같은 사진(학습지 해설)','w'),('항응고만으로는 사진의 시술과 맞지 않음','w')]),
('vasc-dvt',2017,'객23'):_A(5,[
  ('IVC filter만으로는 부족','w'),('IVC filter·heparin – 사진의 stent 없음','w'),('venography·heparin – stent 없음','w'),('venography만','w'),
  ('IVC filter + thrombolysis + stent – 학습지 해설 「강의록 DVT 치료편을 참조해 보면 보기 5번」','w')]),
('vasc-dvt',2016,'객21'):_A(5,[
  _NA,_NA,('venography·IVC filter는 맞지만 anticoagulation만으로는 사진의 stent와 맞지 않음','w'),_NA,
  ('IVC filter, thrombectomy, stent – 「PTA 후 stent를 꼭 삽입해야 한다」(학습지 해설)','w')]),
('vasc-dvt',2014,'객89'):_A(4,[
  ('맞음 – May-Thurner: 우총장골동맥이 좌총장골정맥을 눌러 좌하지 부종·DVT','w'),('맞음 – IVC filter로 폐색전 예방','w'),
  ('맞음 – 보존적 치료는 근본 치료 아님','w'),('틀린 설명 – balloon dilation 후 elastic recoil → stent 필요','w'),('맞음 – recoil 때문에 venous stent','w')]),
('vasc-ras',2015,'객7'):_A(4,[
  ('B·C가 바뀜','w'),('A·B·C 모두 다름','w'),('A·B 바뀜','w'),
  ('A 동맥경화(근위부 협착·협착후 확장), B FMD(염주알), C Takayasu(대동맥+신동맥 동시 협착) – 학습지 해설(올해 수업엔 없음)','w')]),
('vasc-ras',2013,'객30'):_A(4,[
  ('B·C가 바뀜','w'),('A·B·C 모두 다름','w'),('A·B 바뀜','w'),
  ('A 동맥경화, B FMD(염주알), C Takayasu – 학습지 해설','w')]),
('vasc-ras',2011,'객55'):_A(2,[
  ('동맥경화는 근위부 협착','w'),('FMD – 염주알 모양(학습지 해설)','w'),('Takayasu는 대동맥과 동시 협착','w'),('박리 아님','k'),('신경섬유종증 아님','k')]),
('vasc-ad',2015,'객8'):_A(1,[
  ('Stanford A – ascending aorta 침범(학습지 해설: 교수님이 「Ascending aorta를 침범했다」). 올해 강의록 대동맥 grade(p.12)는 외상성 분류로 다름','w'),
  ('Takayasu 아님','k'),('rupture 아님 – intimal flap','k'),('aneurysm 아님','k'),('ascending 침범이므로 B 아님','w')]),
('vasc-ad',2015,'객27'):_A(None,[
  ('학습지 정답 – 「coronary sinus 미침범 → type B」(복원자 해석)','w'),('aneurysm 아님','k'),('rupture 아님','k'),('thrombosis 아님','k'),
  ('2015 객8과 같은 사진 → ascending 침범이면 type A','w')]),
('vasc-ad',2013,'객31'):_A(3,[
  ('rupture 아님','k'),('thrombosis 아님','k'),('Intima tear / Aortic dissection(학습지 해설 PPT 42,45p)','w'),('clue는 intima tear','w')]),
('vasc-ad',2011,'객56'):_A(1,[
  ('Aortic dissection – ppt 45 사진과 유사(학습지 해설)','w'),('aneurysm 아님','k'),('Takayasu 아님','k'),('동맥경화 아님','k'),('FMD 아님','k')]),
('vasc-avm',2011,'객53'):_A(4,[
  ('Takayasu 아님','k'),('aneurysm 아님','k'),('injury 아님','k'),('AVM – ppt.14 Primary Vascular Abn. 중 vascular malformation(학습지 해설)','w'),('thrombus 아님','k')]),
('vasc-mod',2011,'객54'):_A(3,[
  ('Doppler는 초음파 영상','w'),('CT angio는 3D 재구성(학습지 그림)','w'),('MR angiography – 학습지 해설 ○','w'),
  ('DSA는 조영 전후 감산 영상','w'),('radionuclide는 동위원소 섭취 영상','w')]),
}
