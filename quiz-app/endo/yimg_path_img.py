# 📷 12/24 김경민 병리 사진 티야(tq_path_img.py) 그림: 강의록 원본(영문) PDF 쪽에서 사진만 자름(라벨·사용자 필기 지움, 폭 ≤1000px, JPEG 80).
# 자르기 스크립트·좌표는 scratchpad crop_path.py(150 dpi 쪽 좌표). 원본 쪽: 키 뒤 주석.
IMG = {
 'tp-path-01':['img/tp-path-01.jpg'],                         # p.11 H&E·reticulin(필기 「먼 fiber가 없어짐」 지움)
 'tp-path-02':['img/tp-path-02.jpg'],                         # p.12 H&E·SF1
 'tp-path-03':['img/tp-path-03.jpg'],                         # p.27 하시모토
 'tp-path-04':['img/tp-path-04.jpg'],                         # p.31 육아종 갑상선염
 'tp-path-05':['img/tp-path-05a.jpg','img/tp-path-05b.jpg'],  # p.37·38 소포결절병
 'tp-path-06':['img/tp-path-06.jpg'],                         # p.42 유두 구조(라벨 지움)
 'tp-path-07':['img/tp-path-07.jpg'],                         # p.43 간유리핵·핵 고랑·사종체(라벨 지움)
 'tp-path-08':['img/tp-path-08.jpg'],                         # p.44 왼쪽 아래 핵내 위봉입체(라벨 아래 잘라 냄)
 'tp-path-09':['img/tp-path-09a.jpg','img/tp-path-09b.jpg'],  # p.47·48 소포샘종 저·고배율
 'tp-path-10':['img/tp-path-10.jpg'],                         # p.51 왼쪽 소포샘종 육안·현미경(제목 빼고)
 'tp-path-11':['img/tp-path-11.jpg'],                         # p.51 오른쪽 소포암종 육안·현미경
 'tp-path-12':['img/tp-path-12.jpg'],                         # p.52 소포암종 육안 2장(분류 글 빼고)
 'tp-path-13':['img/tp-path-13.jpg'],                         # p.53 피막·혈관 침윤 사진(도식·라벨 지움)
 'tp-path-14':['img/tp-path-14.jpg'],                         # p.57 수질암종 H&E·calcitonin·Congo red·EM(라벨 지움)
 'tp-path-15':['img/tp-path-15.jpg'],                         # p.60 저분화암종
 'tp-path-16':['img/tp-path-16.jpg'],                         # p.63 역형성암종
 'tp-path-17':['img/tp-path-17.jpg'],                         # p.73 1형 당뇨 췌도(표 칸 사진만)
 'tp-path-18':['img/tp-path-18.jpg'],                         # p.73 2형 당뇨 췌도
 'tp-path-19':['img/tp-path-19.jpg'],                         # p.78 왼쪽 아래 두꺼운 GBM(EM)
 'tp-path-20':['img/tp-path-20.jpg'],                         # p.78 오른쪽 아래 결절성 사구체경화
 'tp-path-21':['img/tp-path-21.jpg'],                         # p.95 부신피질 샘종 육안
 'tp-path-22':['img/tp-path-22.jpg'],                         # p.96 부신피질 샘종 조직
 'tp-path-23':['img/tp-path-23.jpg'],                         # p.97 부신피질 암종 육안
 'tp-path-24':['img/tp-path-24.jpg'],                         # p.98 부신피질 암종 조직·reticulin
 'tp-path-25':['img/tp-path-25.jpg'],                         # p.99 부신피질 암종 침윤
 'tp-path-26':['img/tp-path-26.jpg'],                         # p.105 크롬친화세포종 육안·중크롬산칼륨
 'tp-path-27':['img/tp-path-27.jpg'],                         # p.106 크롬친화세포종 Zellballen·EM(라벨 지움)
}
NOTE = {}
