# 12/9: VF R38·R39 ⑫ vasopressin 오답으로(올해 기준)
def O(t, g='c'): return ('정답 – ' + t, g)
def X_(t, g='c'): return ('틀림 – ' + t, g)
_V = X_('vasopressin은 AHA 2015부터 심정지 알고리즘에서 빠짐(epinephrine보다 이득 없음). 정태오 STT 약 40:39 「지금은 거의 안 씁니다」. 강의록 p.86–87 슬라이드엔 옛 2010 알고리즘이라 남아 있고, 2016 학습지 정답엔 들어 있었음')
X = {
 ('acls-vf10c',2016,'R38'):[O('CPR'),O('모니터'),O('산소'),X_('100 J는 약함'),O('epinephrine'),X_('arrest에서 빠짐'),X_('TdP용'),O('amiodarone(용량은 300 mg이 맞음)'),X_('SVT용'),X_('SVT용'),X_('VF 동기화 불가'),_V,O('비동기 200 J')],
 ('acls-vf10d',2016,'R39'):[X_('약물 아님'),X_('약물 아님'),X_('약물 아님'),X_('약물 아님'),O('epinephrine'),X_('arrest에서 빠짐'),X_('TdP용'),O('amiodarone'),X_('SVT용'),X_('SVT용'),X_('약물 아님'),_V,X_('약물 아님')],
}
