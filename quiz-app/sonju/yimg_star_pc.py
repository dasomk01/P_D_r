# 사진 문제 그림(tq_star_pc.py st-pc-01–12) – 강의록 「마취 후 합병증」 페이지 이미지에서 자름(scratchpad pc/mk_img_pc.py). 정답이 적힌 글씨·손글씨는 흰 상자로 가림(Read 로 확인).
# 01·02 p.16(P6 손목·귀 뒤 패치) · 03 p.20(↓Preload 가림) · 04 p.21(분포성 칸 가림) · 05 p.25 TEE(제목 잘라냄) · 06 p.28 AF 띠(「m/c」 가림) · 07 p.28 VT·VF(손글씨 가림)
# 08 p.31 Case 2(「PVC」 가림) · 09 p.33 Case 3(「AFib」 메모는 잘라냄) · 10 p.34 Case 4(메모·환자 이름 가림) · 11 p.40 가온 장치 · 12 p.43 퇴실 화면(「퇴실지시 의사」 가림)
IMG = {k: ['img/' + k + '.jpg'] for k in ['st-pc-%02d' % i for i in range(1, 13)]}
NOTE = {}
