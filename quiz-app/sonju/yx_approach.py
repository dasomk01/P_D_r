# 야마 선지별 해설 · 응급환자의 진료접근(y_approach)
_FD=('틀림 – 응급실은 확진 전에 진단과 치료를 동시에(강의록 p.23·31)','c')
_FO=('틀림 – 확진·최종진단 없이 퇴원할 수 있다(원인 미상 복통 등, p.56–57)','c')
_IM=('틀림 – 영상이 아니라 주증상(c/c)과 활력징후로 먼저 분류(p.35·39)','c')
_AR=('틀림 – 도착 순서가 아닌 의학적 우선순위(Not first come, first serve, p.10)','c')
_ABC=('정답 – 응급처치 원칙은 ABC(DE) 순(p.25–26)','c')
_CAB=('틀림 – 응급실 1차 평가는 A-B-C(DE) 순(p.25–26)','c')
X = {
('approach-ed',2025,'객88'):[_FD,_FO,_IM,('틀림 – 중증도는 자원·상황에 따라 가변(교수님: 「항상 가변적」), 재평가 필요','c'),_ABC],
('approach-ed',2023,'객1'):[_AR,_FD,_FO,_IM,_ABC],
('approach-ed',2022,'객1'):[('틀림 – 확진이 아니라 치명적 질환 배제가 우선(p.35, 57)','c'),_FD,('틀림 – 가장 흔한 것이 아니라 가장 치명적인 것부터(p.45)','c'),('정답 – Symptom oriented management(p.23)','c'),_CAB],
('approach-ed',2020,'객53'):[_AR,_FD,('틀림 – 정보가 부족한 상태에서 신속 결정(Information << Decision, p.31)','c'),('정답 – 「What will kill this patient the fastest?」 worst-case 먼저(p.45)','c'),_CAB],
('approach-ed',2019,'객25'):[_FD,_AR,('정답 – Simultaneous diagnosis and treatment, 안정화 >>>> 진단(p.23·25)','c'),('틀림 – 가장 치명적인 질환부터(p.45)','c'),_CAB],
}
