# 뇌하수체 전엽질환 야마: 묶음(ant-…)은 주제 단위(🔁 비슷한 문제 합쳐 보기) – 킹야(같은 문제 반복)는 아래 같은 문제끼리만 셈. RG에 없는 카드는 혼자 셈.
RG={
'y-ant-mass-2022':'chiasm','y-ant-mass-2016':'chiasm','y-ant-mass-2014':'chiasm',
'y-ant-mass-2018':'cavern','y-ant-mass-2015':'cavern','y-ant-mass-2013':'cavern','y-ant-mass-2012':'cavern',
'y-ant-mass-2025':'mass-prl','y-ant-mass-2021':'mass-cn-hemi','y-ant-mass-2017':'mass-v3','y-ant-mass-2011':'mass-cavern-all',
'y-ant-stalk-2016':'stalk-prl','y-ant-stalk-2011':'stalk-prl',
'y-ant-prlcause-2025':'prl-hyperthy','y-ant-prlcause-2016':'prl-hyperthy',
'y-ant-prlcause-2015':'prl-drug','y-ant-prlcause-2012':'prl-somato','y-ant-prlcause-2014':'prl-mri-no','y-ant-prlcause-2015-객15':'prl-mri',
'y-ant-prl-2021':'prl-cab','y-ant-prl-2016':'prl-cab',
'y-ant-prl-2023':'prl-hook','y-ant-prl-2022':'prl-pegvi','y-ant-prl-2013':'prl-2t','y-ant-prl-2012':'prl-bromo',
'y-ant-acro-2025':'acro-tss','y-ant-acro-2020':'acro-tss','y-ant-acro-2014':'acro-tss',
'y-ant-acro-2022':'acro-ogtt','y-ant-acro-2016':'acro-ogtt',
'y-ant-acro-2023':'acro-sx','y-ant-acro-2021':'acro-igf','y-ant-acro-2018':'acro-prl','y-ant-acro-2013':'acro-2t','y-ant-acro-2012':'acro-prl-gh','y-ant-acro-2011':'acro-all',
'y-ant-eval-2023':'eval-gh','y-ant-eval-2015':'eval-gh',
}
# 나머지 카드는 모두 서로 다른 문제(혼자 셈) – 묶음 전체가 한 문제로 세지지 않게 하나씩 적음
for _k in ['y-ant-panhypo-2021','y-ant-ai-2020','y-ant-ai-2019','y-ant-ai-2012','y-ant-hypoeval-2020',
           'y-ant-gen-2025','y-ant-gen-2017','y-ant-gen-2014','y-ant-gen-2013','y-ant-gen-2011',
           'y-ant-cush-2023','y-ant-cush-2022','y-ant-cush-2020','y-ant-cush-2019','y-ant-cush-2018','y-ant-cush-2013','y-ant-cush-2011',
           'y-ant-tsh-2021','y-ant-med-2023','y-ant-med-2015','y-ant-med-2011','y-ant-type-2020','y-ant-type-2017',
           'y-ant-men-2019','y-ant-men-2014','y-ant-men-2011']:
    RG[_k]=_k
