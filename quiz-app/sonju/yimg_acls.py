# 야마 그림 문항(acls): 카드키 → 학습지 「BLS, ACLS」 151–212쪽에서 잘라낸 그림(img/acls-*.jpg). crop.py와 같은 방식(원본 화질).
_I = {
 'y-acls-polyvt-2025':'2025-29',       # p154
 'y-acls-polyvt-2022':'2022-6',        # p162 (2022 객6 – 나뉜 카드라 이 해 그림을 따로 연결)
 'y-acls-tachy45-2025':'2025-30',      # p154
 'y-acls-ppsvt-2025':'2025-74',        # p155
 'y-acls-pvfj-2023':'2023-6', 'y-acls-pasys-2023':'2023-6',   # p156–157 리듬 1·2·3
 'y-acls-pcomp8-2023':'2023-8',        # p157–158 선지 그림 ①–⑤
 'y-acls-brady-2023':'2023-11', 'y-acls-unstable-2023':'2023-12',  # p159
 'y-acls-tdpmg-2023':'2023-13',        # p160
 'y-acls-pvfrhythm-2021':'2021-7', 'y-acls-pvf60-2021':'2021-7',   # p164
 'y-acls-vfpl-2021':'2021-9',          # p165
 'y-acls-brady-2021':'2021-12',        # p166
 'y-acls-polyvt-2020':'2020-31',       # p169
 'y-acls-padeno-2019':'2019-6', 'y-acls-pvfrhythm-2019':'2019-8',  # p172
 'y-acls-pvfmx-2019':'2019-9',         # p173
 'y-acls-vfpl-2019':'2019-12',         # p174 (학생 스케치 + 참고 TdP 그림)
 'y-acls-vfcommon-2019':'2019-j2',     # p175
 'y-acls-bradyatro-2018':'2018-31', 'y-acls-polyvt-2018':'2018-32', 'y-acls-tachy45-2018':'2018-33',  # p179
 'y-acls-vf10a-2018':'2018-34', 'y-acls-vf10b-2018':'2018-34',     # p180
 'y-acls-psvt45-2017':'2017-7',        # p183
 'y-acls-vf2-2017':'2017-11',          # p185 (첫 심전도만)
 'y-acls-tachy45-2017':'2017-14', 'y-acls-vtunst-2017':'2017-15', 'y-acls-tdpdrug-2017':'2017-16',  # p186–187
 'y-acls-bradyatro-2016':'2016-8', 'y-acls-polyvt-2016':'2016-9',  # p190–191
 'y-acls-pvfrhythm-2016':'2016-13', 'y-acls-pvfmx-2016':'2016-14', # p192
 'y-acls-ppsvt-2016':'2016-16',
 'y-acls-vf10c-2016':'2018-34', 'y-acls-vf10d-2016':'2018-34',   # p193
 'y-acls-polyvt-2015':'2015-23',       # p195 (2013 객23 같은 카드)
 'y-acls-ppsvt-2014':'2014-18', 'y-acls-pvfmx-2014':'2014-19',     # p199–200
 'y-acls-pea-2014':'2014-29',          # p201
 'y-acls-pvfmx-2013':'2013-22',        # p203
 'y-acls-tdpcase-2013':'2013-24', 'y-acls-tdpcase-2013-객25':'2013-24',
 # 학습지에 그림이 없는 문항 → 같은 유형 다른 해 그림
 'y-acls-ppsvt-2021':'2019-6',
 'y-acls-lqt-2015':'2017-16',
}
IMG = {k: ['img/acls-' + v + '.jpg'] for k, v in _I.items()}
_R = '🖼 그림: '
NOTE = {
 'y-acls-ppsvt-2021': _R+'학습지에 이 해 심전도가 없어 같은 유형 2019 객6 그림(소아 narrow regular PSVT)을 넣음',
 'y-acls-lqt-2015': _R+'학습지에 이 해 심전도가 없어 2017 객16 그림(polymorphic VT/TdP)을 넣음',
 'y-acls-vfpl-2019': _R+'복원자가 손으로 그린 lead II 스케치 + 참고로 붙인 TdP 그림(시험지 원본 아님)',
 'y-acls-pasys-2023': _R+'객6과 같은 증례 – 리듬 1·2(VF), 3(무수축)',
 'y-acls-pvf60-2021': _R+'객7과 같은 증례 그림',
 'y-acls-vf10b-2018': _R+'객34와 같은 공통 증례 그림',
 'y-acls-vf10c-2016': _R+'2016 시험지 심전도가 너무 흐려서 같은 상황(초기 VF 10분 지속) 2018 객34 심전도로 바꿈',
 'y-acls-vf10d-2016': _R+'2016 시험지 심전도가 너무 흐려서 같은 상황 2018 객34 심전도로 바꿈',
 'y-acls-tdpcase-2013-객25': _R+'객24와 같은 증례 그림',
 'y-acls-vf2-2017': _R+'첫 심전도만 실려 있음(2분 CPR 후 심전도는 학습지에 없음)',
 'y-acls-polyvt-2015': _R+'2015 객23 그림(2013 객23은 학습지에 그림 없음)',
}
