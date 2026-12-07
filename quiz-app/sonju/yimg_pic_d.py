# 그룹 d 티야 사진 문제(tq_pic_d.py) – 강의록 쪽 이미지에서 잘라 정답 이름표는 흰 상자로 가림.
I = lambda n: ['img/pic-d-' + n + '.jpg']
IMG = {'pic-d-%02d' % i: I('%02d' % i) for i in range(1, 9)}
NOTE = {}
