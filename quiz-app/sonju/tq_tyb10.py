# 📌 티야방 「응급의학 & 외상학 중요 문제 10선」(출처 미상 정리본, 사용자 사진) → 티야 문제(사용자 12/5 「티야방에 나온 건 다 티야」).
# 같은 10문항이 윤재철 외상총론 강의록 p.70–79 예시 문제라, 문제·선지·정답·해설은 fq_yoon.py(fh-yj-01~10, 강의록 원문·STT 교수 답)에서 그대로 가져온다. 🤍 형성평가 원문 카드와 별개로 티야(선지 섞임)로 한 번 더 둔다.
import fq_yoon
TQ={'q09_trauma':[]}
for n,t in enumerate(fq_yoon.FQ['q09_trauma'][:10],1):
  area,k,stem,ch,ans,why,ex,src=t[:8]; notes=list(t[8]) if len(t)>8 else []
  TQ['q09_trauma'].append(('티야','tb10-%02d'%n,stem.replace('🤍형성평가 ',''),list(ch),ans,why,list(ex),
    '티야방 정리본(출처 미상) 「중요 문제 10선」 %02d · 윤재철 강의록 p.%d · '%(n,69+n)+src.split('·',1)[-1].strip(),notes))
