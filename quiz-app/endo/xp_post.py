# 12/19 요붕증 카드 해설 다시 쓰기(사용자 「좀 더 신경써서 해설 수정」) – 12/14 5교시 진흥용 강의록 쪽 이미지(필기)·STT 전문 대조.
# audit/xp/outA.json(s08-01~23) · outB.json(s08-24~47 + 형성평가 fh-post-1·q1·q3·q4·q5) · outY.json(요붕증 야마 13장 – exps는 [해설, 태그]).
# 선지 순서 = 원본(q08_post·fq_post·y_post) 순서. 문제·선지·정답은 안 바꿈.
import json, os
_D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'audit', 'xp')
XP = {}
for _f in ('outA.json', 'outB.json', 'outY.json'):
    for _k, _v in json.load(open(os.path.join(_D, _f), encoding='utf-8'))['cards'].items():
        XP[_k] = {k: v for k, v in _v.items() if k in ('basis', 'exps')}
