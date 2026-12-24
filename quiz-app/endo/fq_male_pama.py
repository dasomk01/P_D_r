# PAMA 칼만증후군(pama_male.py): 02(pm-male-1, 저테스토스테론 → LH·FSH 확인 = 신유섭 강의록 p.17·STT 20:19)만 넣음.
# 03(pm-male-2, 생식샘자극호르몬으로 가임)은 신유섭 수업에 직접 없어 뺌(12/24 사용자 「일단 넣어 봐」 → 겹치는 것만).
from pama_male import FQ as _F
FQ = {k: [t for t in v if t[1] == 'pm-male-1'] for k, v in _F.items()}
