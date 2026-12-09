# 학습지 p.1–330 기출 ↔ 야마 전수 대조 (miss_A)

대조 방법: 학습지 본문(Somed 텍스트, 목차 범위별 전체 읽기)에서 문항마다 쪽·연도·번호·발문 키워드·정답을 뽑아, y_*.py 원본 튜플(연도+번호+발문)과 맞춘 뒤 빌드된 sonju-app.html 카드(year·repyears·「같은 문제」 메모)에서 key를 찾음.

상태: **present** = 같은 연도·번호 카드 / **merged** = 다른 해 카드에 같은 문제로 합쳐짐(← 대표 카드 연도) / **(oos)** = 카드에 「🚫 범위 외」 표시(앱에는 있음) / ADDED = 이번에 추가 / excluded = 일부러 뺌.

결과: **774행(중복 수록 포함) 모두 앱에 있음 → 누락 0, 추가 없음(y_zz_missA.py·yexp_zz_missA.py·yx_zz_missA.py·L_zz_missA.py 만들지 않음)**. 의도적 제외 0.

참고:
- p.1–4: 목차 범위 밖이라 Somed 텍스트로 읽을 수 없음(표지·목차로 보임) → 대조 불가, 기출 없음으로 간주.
- p.309의 2021 객4는 p.308 같은 문항의 중복 수록 → 행 하나로 셈.
- 2011 객17(기도확보·환자감시 양쪽 수록), 2015 객35·객36(물리적 손상에 서로 다른 두 문항), 2011 객27(통증에 서로 다른 두 문항)은 각각 따로 확인함.
- p.327–330은 전신마취 단원 앞부분만(나머지 331–344는 miss_B).

## 단원별 합계

| 단원(쪽) | 학습지 문항 | present | merged | 그중 oos | ADDED | excluded |
|---|---|---|---|---|---|---|
| 5–14 (앞 3개 단원: 5–7·8–10·11–14) | 15 | 14 | 1 | 0 | 0 | 0 |
| 15–63 쇼크 | 125 | 96 | 29 | 4 | 0 | 0 |
| 64–73 질식 | 21 | 11 | 10 | 2 | 0 | 0 |
| 74–109 외상 | 87 | 82 | 5 | 4 | 0 | 0 |
| 110–150 중독 | 105 | 83 | 22 | 10 | 0 | 0 |
| 151–212 BLS·ACLS | 140 | 136 | 4 | 6 | 0 | 0 |
| 213–264 물리적 손상 | 128 | 91 | 37 | 5 | 0 | 0 |
| 265–276 기도확보 | 31 | 26 | 5 | 9 | 0 | 0 |
| 277–287 환자감시 | 24 | 20 | 4 | 0 | 0 | 0 |
| 288–304 통증 | 39 | 24 | 15 | 7 | 0 | 0 |
| 305–326 수혈 | 50 | 31 | 19 | 6 | 0 | 0 |
| 327–330 전신마취 및 부위마취(앞 4쪽) | 9 | 9 | 0 | 1 | 0 | 0 |
| **합계** | **774** | **623** | **151** | **54** | **0** | **0** |

## 5–14 (앞 3개 단원: 5–7·8–10·11–14)

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 6 | 2025 객88 | present | `sj-y-approach-ed-2025` |
| 6 | 2023 객1 | present | `sj-y-approach-ed-2023` |
| 6 | 2022 객1 | present | `sj-y-approach-ed-2022` |
| 6 | 2020 객53 | present | `sj-y-approach-ed-2020` |
| 7 | 2019 객25 | present | `sj-y-approach-ed-2019` |
| 9 | 2025 객89 | present | `sj-y-ems-plan-2025` |
| 9 | 2023 객2 | present | `sj-y-ems-ktas-2023` |
| 9 | 2023 주1 | present | `sj-y-ems-plan-2023` |
| 9 | 2022 주1 | present | `sj-y-ems-gov-2022` |
| 12 | 2025 객90 | present | `sj-y-dis-desig-2025` |
| 12 | 2025 객91 | present | `sj-y-dis-chief-2025` |
| 12 | 2025 객92 | present | `sj-y-dis-cscatt-2025` |
| 12 | 2023 객3 | merged | `sj-y-dis-chief-2025` ← 2025 객91 |
| 13 | 2023 객4 | present | `sj-y-dis-cscatt-2023` |
| 13 | 2022 객15 | present | `sj-y-dis-cscatt-2022` |

## 15–63 쇼크

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 16 | 2025 객77 | present | `sj-y-shk-fluidcl-2025` |
| 16 | 2025 객78 | present | `sj-y-shk-plr10-2025` |
| 16 | 2025 객79 | present | `sj-y-shk-type-2025` |
| 17 | 2025 객80 | present | `sj-y-shk-anaph-2025` |
| 17 | 2025 객81 | present | `sj-y-shk-h1-2025` |
| 17 | 2023 객15 | present | `sj-y-shk-fluidcl-2023` |
| 18 | 2023 객16 | present | `sj-y-shk-plr10-2023` |
| 18 | 2023 객22 | present | `sj-y-shk-type-2023` |
| 19 | 2023 객23 | present | `sj-y-shk-anaph-2023` |
| 19 | 2023 객24 | present | `sj-y-shk-h1-2023` |
| 19 | 2022 객10 | present | `sj-y-shk-plr-2022` |
| 20 | 2022 객11 | present | `sj-y-shk-type-2022` |
| 20 | 2022 객12 | present | `sj-y-shk-ptx-2022` |
| 20 | 2021 객13 | present | `sj-y-shk-hypo-2021` |
| 21 | 2021 객14 | present | `sj-y-shk-cvp-2021` |
| 21 | 2021 객15 | present(oos) | `sj-y-shk-drunk-2021` |
| 21 | 2021 객16 | present | `sj-y-shk-ag-2021` |
| 21 | 2021 객17 | present | `sj-y-shk-fluidcl-2021` |
| 21 | 2021 객18 | present | `sj-y-shk-auto-2021` |
| 22 | 2021 객19 | present | `sj-y-shk-plr-2021` |
| 22 | 2021 객20 | present | `sj-y-shk-type-2021` |
| 23 | 2021 객21 | present | `sj-y-shk-anaph-2021` |
| 23 | 2021 객22 | merged | `sj-y-shk-ptx-2019` ← 2019 객24 |
| 23 | 2021 객23 | present | `sj-y-shk-ne-2021` |
| 24 | 2021 객24 | present | `sj-y-shk-h1-2021` |
| 24 | 2020 객41 | present | `sj-y-shk-first-2020` |
| 25 | 2020 객42 | present | `sj-y-shk-ag-2020` |
| 25 | 2020 객43 | present | `sj-y-shk-auto-2020` |
| 25 | 2020 객44 | present | `sj-y-shk-fluidcl-2020` |
| 26 | 2020 객45 | present | `sj-y-shk-ne-2020` |
| 26 | 2020 객46 | present | `sj-y-shk-plr-2020` |
| 27 | 2020 객47 | present | `sj-y-shk-anaph-2020` |
| 27 | 2020 객48 | present | `sj-y-shk-rvmi-2020` |
| 28 | 2020 객48 | present | `sj-y-shk-plr-2020-객48` |
| 28 | 2020 객49 | merged | `sj-y-shk-h1-2025` ← 2025 객81 |
| 28 | 2019 객13 | present | `sj-y-shk-cvp-2019` |
| 29 | 2019 객14 | present | `sj-y-shk-allen-2019` |
| 29 | 2019 객15 | present | `sj-y-shk-comp-2019` |
| 30 | 2019 객16 | present | `sj-y-shk-redis-2019` |
| 30 | 2019 객17 | present | `sj-y-shk-hypo-2019` |
| 30 | 2019 객18 | merged | `sj-y-shk-fluidhv-2016-객24` ← 2016 객24 |
| 30 | 2019 객19 | present | `sj-y-shk-fluidcl-2019` |
| 31 | 2019 객20 | present | `sj-y-shk-auto-2019` |
| 31 | 2019 객21 | present | `sj-y-shk-plr-2019` |
| 31 | 2019 객22 | present | `sj-y-shk-type-2019` |
| 32 | 2019 객23 | present | `sj-y-shk-anaph-2019` |
| 32 | 2019 객24 | merged | `sj-y-shk-ptx-2018` ← 2018 객15 |
| 32 | 2019 객25 | merged | `sj-y-shk-ne-2018` ← 2018 객9 |
| 33 | 2019 객26 | merged | `sj-y-shk-h1-2025` ← 2025 객81 |
| 33 | 2018 객1 | present | `sj-y-shk-hypo-2018` |
| 34 | 2018 객2 | present | `sj-y-shk-pcwp-2018` |
| 34 | 2018 객3 | present | `sj-y-shk-comp-2018` |
| 35 | 2018 객4 | present(oos) | `sj-y-shk-gut-2018` |
| 35 | 2018 객5 | merged | `sj-y-shk-fluidhv-2010` ← 2010 주4 |
| 35 | 2018 객6 | present | `sj-y-shk-ag-2018` |
| 36 | 2018 객7 | present | `sj-y-shk-auto-2018` |
| 36 | 2018 객8 | merged | `sj-y-shk-fluidcl-2017` ← 2017 객24 |
| 36 | 2018 객9 | merged | `sj-y-shk-ne-2017` ← 2017 추가객1 |
| 37 | 2018 객10 | present | `sj-y-shk-rvmi-2018` |
| 37 | 2018 객11 | merged | `sj-y-shk-plr-2017` ← 2017 객26 |
| 38 | 2018 객12 | present | `sj-y-shk-qsofa-2018` |
| 38 | 2018 객13 | present | `sj-y-shk-ssc17-2018` |
| 38 | 2018 객14 | present | `sj-y-shk-anaph-2018` |
| 39 | 2018 객15 | merged | `sj-y-shk-ptx-2017` ← 2017 객31 |
| 39 | 2017 객17 | present | `sj-y-shk-comp-2017` |
| 39 | 2017 객18 | present | `sj-y-shk-redis-2017` |
| 40 | 2017 객19 | merged | `sj-y-shk-fluidhv-2019` ← 2019 객18 |
| 40 | 2017 객20 | present | `sj-y-shk-uo-2017` |
| 40 | 2017 객21 | present | `sj-y-shk-ag-2017` |
| 41 | 2017 객22 | present | `sj-y-shk-cvp12-2017` |
| 41 | 2017 객23 | present | `sj-y-shk-auto-2017` |
| 42 | 2017 객24 | merged | `sj-y-shk-fluidcl-2025` ← 2025 객77 |
| 42 | 2017 객26 | merged | `sj-y-shk-plr-2022` ← 2022 객10 |
| 42 | 2017 객27 | present | `sj-y-shk-type-2017` |
| 43 | 2017 객28 | present | `sj-y-shk-qsofa-2017` |
| 43 | 2017 객29 | present | `sj-y-shk-ssc17-2017` |
| 43 | 2017 객30 | merged | `sj-y-shk-anaph-2016` ← 2016 객30 |
| 44 | 2017 객31 | merged | `sj-y-shk-ptx-2016` ← 2016 객31 |
| 44 | 2017 추가객1 | merged | `sj-y-shk-ne-2021` ← 2021 객23 |
| 45 | 2016 객17 | present | `sj-y-shk-first-2016` |
| 45 | 2016 객18 | present | `sj-y-shk-cvp-2016` |
| 45 | 2016 객19 | merged | `sj-y-shk-fluidhv-2018` ← 2018 객5 |
| 46 | 2016 객20 | present | `sj-y-shk-uo-2016` |
| 46 | 2016 객21 | present | `sj-y-shk-art-2016` |
| 46 | 2016 객22 | present | `sj-y-shk-brady-2016` |
| 47 | 2016 객24 | merged | `sj-y-shk-fluidhv-2017` ← 2017 객19 |
| 47 | 2016 객25 | present | `sj-y-shk-rvmi-2016` |
| 47 | 2016 객26 | present | `sj-y-shk-tx16-2016` |
| 47 | 2016 객27 | merged | `sj-y-shk-type-2025` ← 2025 객79 |
| 48 | 2016 객28 | present | `sj-y-shk-sirs-2016` |
| 48 | 2016 객29 | present | `sj-y-shk-egdt-2016` |
| 49 | 2016 객30 | merged | `sj-y-shk-anaph-2025` ← 2025 객80 |
| 49 | 2016 객31 | merged | `sj-y-shk-ptx-2022` ← 2022 객12 |
| 49 | 2015 객45 | present | `sj-y-shk-first-2015` |
| 50 | 2015 객46 | present | `sj-y-shk-uo-2015` |
| 50 | 2015 객47 | present | `sj-y-shk-cvp-2015` |
| 51 | 2015 객48 | present | `sj-y-shk-brady-2015` |
| 51 | 2015 객49 | present | `sj-y-shk-septic-2015` |
| 51 | 2015 객50 | present | `sj-y-shk-neuro-2015` |
| 52 | 2014 객40 | present(oos) | `sj-y-shk-gut-2014` |
| 52 | 2014 객41 | present | `sj-y-shk-neuro-2014` |
| 53 | 2014 객42 | present | `sj-y-shk-septic-2014` |
| 53 | 2013 객52 | present | `sj-y-shk-first-2013` |
| 54 | 2013 객53 | present | `sj-y-shk-uo-2013` |
| 54 | 2013 객56 | present | `sj-y-shk-septic-2013` |
| 55 | 2013 객57 | merged | `sj-y-shk-neuro-2012` ← 2012 객67 |
| 55 | 2012 객27 | present | `sj-y-shk-ssc12-2012` |
| 56 | 2012 객62 | present | `sj-y-shk-def-2012` |
| 56 | 2012 객63 | present | `sj-y-shk-brady-2012` |
| 57 | 2012 객64 | present | `sj-y-shk-biochem-2012` |
| 57 | 2012 객65 | merged | `sj-y-shk-uo-2011` ← 2011 객27 |
| 58 | 2012 객66 | merged | `sj-y-shk-septic-2011` ← 2011 객28 |
| 59 | 2012 객67 | merged | `sj-y-shk-neuro-2015` ← 2015 객50 |
| 59 | 2011 객24 | present | `sj-y-shk-surg-2011` |
| 59 | 2011 객25 | present | `sj-y-shk-dopa-2011` |
| 60 | 2011 객26 | present | `sj-y-shk-biochem-2011` |
| 60 | 2011 객27 | merged | `sj-y-shk-uo-2017` ← 2017 객20 |
| 60 | 2011 객28 | merged | `sj-y-shk-septic-2015` ← 2015 객49 |
| 61 | 2011 객29 | present | `sj-y-shk-neurotx-2011` |
| 61 | 2010 객65 | present | `sj-y-shk-svo2-2010` |
| 61 | 2010 주3 | present(oos) | `sj-y-shk-headinj-2010` |
| 62 | 2010 주4 | merged | `sj-y-shk-fluidhv-2016` ← 2016 객19 |
| 62 | 2010 주5 | present | `sj-y-shk-sirs-2010` |
| 62 | 2010 주6 | present | `sj-y-shk-sepsisdef-2010` |
| 62 | 2010 주7 | present | `sj-y-shk-cardio-2010` |

## 64–73 질식

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 65 | 2025 객86 | present | `sj-y-asph-pulm-2025` |
| 65 | 2025 객87 | present | `sj-y-asph-hang-2025` |
| 65 | 2023 객61 | present | `sj-y-asph-pulm-2023` |
| 65 | 2023 객62 | merged | `sj-y-asph-hang-2025` ← 2025 객87 |
| 66 | 2022 객29 | present | `sj-y-asph-hs-2022` |
| 66 | 2021 객23 | merged | `sj-y-asph-hs-2019` ← 2019 객5 |
| 66 | 2021 객24 | merged | `sj-y-asph-hang-2025` ← 2025 객87 |
| 66 | 2021 객25 | present | `sj-y-asph-dry-2021` |
| 67 | 2021 객26 | present(oos) | `sj-y-asph-pulm-2021` |
| 67 | 2020 객22 | merged | `sj-y-asph-hang-2025` ← 2025 객87 |
| 67 | 2020 객23 | present | `sj-y-asph-dry-2020` |
| 68 | 2019 객5 | merged | `sj-y-asph-hs-2017` ← 2017 객13 |
| 68 | 2019 객6 | present(oos) | `sj-y-asph-pulm-2019` |
| 68 | 2018 객16 | merged | `sj-y-asph-hang-2025` ← 2025 객87 |
| 69 | 2018 객17 | merged | `sj-y-asph-dry-2021` ← 2021 객25 |
| 69 | 2017 객13 | merged | `sj-y-asph-hs-2022` ← 2022 객29 |
| 70 | 2017 객14 | merged | `sj-y-asph-dry-2021` ← 2021 객25 |
| 70 | 2016 객21 | present | `sj-y-asph-patho-2016` |
| 71 | 2016 객22 | present | `sj-y-asph-patho-2016-객22` |
| 72 | 2015 객32 | present | `sj-y-asph-judicial-2015` |
| 72 | 2015 객33 | merged | `sj-y-asph-patho-2016` ← 2016 객21 |

## 74–109 외상

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 75 | 2025 객69 | present | `sj-y-trauma-cric-2025` |
| 75 | 2025 객70 | present | `sj-y-trauma-fastop-2025` |
| 75 | 2025 객72 | present | `sj-y-trauma-iv-2025` |
| 76 | 2023 객27 | present | `sj-y-trauma-gcs8-2023` |
| 76 | 2023 객46 | present | `sj-y-trauma-fastop-2023` |
| 77 | 2022 객16 | present | `sj-y-trauma-psintub-2022` |
| 77 | 2022 객18 | present | `sj-y-trauma-class3-2022` |
| 77 | 2022 객19 | present | `sj-y-trauma-ctamp-2022` |
| 78 | 2021 객7 | present | `sj-y-trauma-ps21-2021` |
| 78 | 2021 객9 | present | `sj-y-trauma-tpxdesc-2021` |
| 78 | 2021 객11 | present | `sj-y-trauma-neurosx-2021` |
| 79 | 2021 객12 | present | `sj-y-trauma-esoph-2021` |
| 79 | 2021 객13 | present | `sj-y-trauma-class-2021` |
| 79 | 2021 객14 | present | `sj-y-trauma-dcr-2021` |
| 80 | 2021 주1 | present | `sj-y-trauma-triad-2021` |
| 80 | 2020 객7 | present | `sj-y-trauma-triad-2020` |
| 81 | 2020 객8 | present | `sj-y-trauma-psct-2020` |
| 81 | 2019 객7 | present | `sj-y-trauma-prehosp-2019` |
| 81 | 2019 객8 | present | `sj-y-trauma-psen-2019` |
| 81 | 2019 객9 | present | `sj-y-trauma-class-2019` |
| 82 | 2019 객10 | present | `sj-y-trauma-tpxfirst-2019` |
| 82 | 2019 객11 | present | `sj-y-trauma-abc-2019` |
| 82 | 2019 객12 | present | `sj-y-trauma-defair-2019` |
| 82 | 2019 객13 | present | `sj-y-trauma-diaph-2019` |
| 83 | 2019 객14 | present | `sj-y-trauma-tampo-2019` |
| 84 | 2019 주6 | present | `sj-y-trauma-jvd-2019` |
| 84 | 2018 객8 | merged | `sj-y-trauma-prehosp-2019` ← 2019 객7 |
| 84 | 2018 객9 | merged | `sj-y-trauma-psen-2019` ← 2019 객8 |
| 85 | 2018 객10 | present | `sj-y-trauma-class-2018` |
| 85 | 2018 객11 | present | `sj-y-trauma-tpxfirst-2018` |
| 85 | 2018 객12 | merged | `sj-y-trauma-abc-2019` ← 2019 객11 |
| 85 | 2018 객13 | merged | `sj-y-trauma-defair-2019` ← 2019 객12 |
| 86 | 2018 객14 | present | `sj-y-trauma-diaph-2018` |
| 86 | 2018 객15 | present | `sj-y-trauma-tampo-2018` |
| 87 | 2017 객27 | present | `sj-y-trauma-head17-2017` |
| 88 | 2017 객28 | present(oos) | `sj-y-trauma-neck-2017` |
| 88 | 2017 객29 | present | `sj-y-trauma-neurocase-2017` |
| 88 | 2017 객30 | present | `sj-y-trauma-tbi-2017` |
| 89 | 2016 객1 | present | `sj-y-trauma-pelvis-2016` |
| 89 | 2016 객2 | present | `sj-y-trauma-fastlap-2016` |
| 89 | 2016 객4 | present | `sj-y-trauma-monitor-2016` |
| 90 | 2016 객6 | present | `sj-y-trauma-tpxdesc-2016` |
| 90 | 2016 객8 | present | `sj-y-trauma-neurosx-2016` |
| 90 | 2015 객1 | present | `sj-y-trauma-psct-2015` |
| 91 | 2015 객2 | present | `sj-y-trauma-airway15-2015` |
| 91 | 2015 객3 | present | `sj-y-trauma-tpxdesc-2015` |
| 92 | 2015 객4 | present | `sj-y-trauma-ps15-2015` |
| 92 | 2015 객59 | present | `sj-y-trauma-dcr-2015` |
| 92 | 2015 객60 | present | `sj-y-trauma-spine15-2015` |
| 93 | 2015 객61 | present | `sj-y-trauma-neurocase-2015` |
| 94 | 2015 객62 | present | `sj-y-trauma-misc15-2015` |
| 94 | 2015 객63 | present | `sj-y-trauma-occult-2015` |
| 94 | 2015 객64 | present(oos) | `sj-y-trauma-abruption-2015` |
| 94 | 2014 객1 | present | `sj-y-trauma-psintub-2014` |
| 95 | 2014 객2 | present | `sj-y-trauma-endpt-2014` |
| 95 | 2014 객3 | present | `sj-y-trauma-headsign-2014` |
| 95 | 2014 객4 | present | `sj-y-trauma-teamact-2014` |
| 96 | 2014 객5 | present | `sj-y-trauma-transfer-2014` |
| 96 | 2014 객39 | present | `sj-y-trauma-subclav-2014` |
| 97 | 2014 객117 | present | `sj-y-trauma-resp14-2014` |
| 97 | 2014 객118 | present | `sj-y-trauma-circ14-2014` |
| 98 | 2014 객119 | present | `sj-y-trauma-tbi14-2014` |
| 99 | 2014 객120 | present | `sj-y-trauma-tpxdesc-2014` |
| 99 | 2014 객122 | present | `sj-y-trauma-tampodesc-2014` |
| 100 | 2013 객4 | present | `sj-y-trauma-ett-2013` |
| 100 | 2013 객20 | merged | `sj-y-trauma-psct-2020` ← 2020 객8 |
| 101 | 2013 객21 | present | `sj-y-trauma-circ13-2013` |
| 101 | 2013 객46 | present | `sj-y-trauma-ps13-2013` |
| 102 | 2013 객47 | present | `sj-y-trauma-occult-2013` |
| 102 | 2013 객48 | present | `sj-y-trauma-mortality-2013` |
| 103 | 2013 객49 | present | `sj-y-trauma-head13-2013` |
| 103 | 2013 객50 | present | `sj-y-trauma-neurocase-2013` |
| 103 | 2013 객51 | present(oos) | `sj-y-trauma-spineop-2013` |
| 104 | 2012 객35 | present | `sj-y-trauma-pericent-2012` |
| 104 | 2012 객25 | present | `sj-y-trauma-ps12-2012` |
| 104 | 2011 객18 | present | `sj-y-trauma-principle-2011` |
| 105 | 2011 객19 | present | `sj-y-trauma-headabd-2011` |
| 105 | 2011 객20 | present | `sj-y-trauma-mildtbi-2011` |
| 106 | 2011 객21 | present | `sj-y-trauma-cord-2011` |
| 106 | 2011 객22 | present | `sj-y-trauma-flail-2011` |
| 106 | 2011 객23 | present | `sj-y-trauma-triage-2011` |
| 107 | 2010 객38 | present | `sj-y-trauma-headabd-2010` |
| 107 | 2010 객39 | present | `sj-y-trauma-esoph-2010` |
| 108 | 2010 객40 | present | `sj-y-trauma-csx-2010` |
| 108 | 2010 객41 | present | `sj-y-trauma-cord-2010` |
| 109 | 2010 객42 | present(oos) | `sj-y-trauma-limb-2010` |
| 109 | 2010 객43 | present | `sj-y-trauma-triage-2010` |

## 110–150 중독

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 111 | 2025 객61 | present | `sj-y-tox-op61-2025` |
| 111 | 2025 객62 | present | `sj-y-tox-cooxi-2025` |
| 111 | 2025 객63 | present | `sj-y-tox-sali-2025` |
| 112 | 2025 객64 | present | `sj-y-tox-meoh-2025` |
| 112 | 2025 객65 | present | `sj-y-tox-hf-2025` |
| 112 | 2025 객82 | present | `sj-y-tox-dose-2025` |
| 112 | 2025 객83 | present(oos) | `sj-y-tox-abuse-2025` |
| 113 | 2025 객84 | present | `sj-y-tox-gap-2025` |
| 113 | 2025 객85 | present | `sj-y-tox-lavage-2025` |
| 113 | 2023 객63 | merged | `sj-y-tox-dose-2022` ← 2022 객37 |
| 114 | 2023 객64 | merged(oos) | `sj-y-tox-abuse-2025` ← 2025 객83 |
| 114 | 2023 객65 | present | `sj-y-tox-gap2-2023` |
| 114 | 2023 객66 | merged | `sj-y-tox-lavage-2025` ← 2025 객85 |
| 115 | 2023 객67 | present | `sj-y-tox-cooxi2-2023` |
| 115 | 2023 객68 | present | `sj-y-tox-meoh-2023` |
| 115 | 2023 객69 | present | `sj-y-tox-opanti-2023` |
| 116 | 2023 객70 | present | `sj-y-tox-apapetoh-2023` |
| 117 | 2022 객37 | merged | `sj-y-tox-dose-2021` ← 2021 객25 |
| 117 | 2022 객38 | present | `sj-y-tox-opanti2-2022` |
| 117 | 2022 객39 | present | `sj-y-tox-hf-2022` |
| 118 | 2021 객25 | merged | `sj-y-tox-dose-2020` ← 2020 객34 |
| 118 | 2021 객26 | present | `sj-y-tox-gap3-2021` |
| 119 | 2021 객27 | present | `sj-y-tox-atropend-2021` |
| 119 | 2021 객28 | present | `sj-y-tox-pam-2021` |
| 119 | 2021 객29 | present | `sj-y-tox-paraurine-2021` |
| 120 | 2021 객30 | present | `sj-y-tox-apap5g-2021` |
| 120 | 2020 객34 | merged | `sj-y-tox-dose-2018` ← 2018 객16 |
| 120 | 2020 객35 | present | `sj-y-tox-gap4-2020` |
| 120 | 2020 객36 | present | `sj-y-tox-atropend2-2020` |
| 121 | 2020 객37 | present | `sj-y-tox-antidote-2020` |
| 121 | 2020 객38 | present | `sj-y-tox-latent-2020` |
| 121 | 2020 객39 | present | `sj-y-tox-pam2-2020` |
| 122 | 2020 객40 | present | `sj-y-tox-apap5g2-2020` |
| 122 | 2019 객27 | merged | `sj-y-tox-dose-2017` ← 2017 객32 |
| 122 | 2019 객28 | present | `sj-y-tox-gap5-2019` |
| 123 | 2019 객29 | present | `sj-y-tox-antidote2-2019` |
| 123 | 2019 객30 | present | `sj-y-tox-atropend3-2019` |
| 123 | 2019 객31 | present | `sj-y-tox-pam2-2019` |
| 124 | 2019 객32 | present(oos) | `sj-y-tox-paraurine2-2019` |
| 124 | 2019 객33 | present | `sj-y-tox-apap5g2-2019` |
| 124 | 2018 객16 | merged | `sj-y-tox-dose-2016` ← 2016 객32 |
| 125 | 2018 객17 | present | `sj-y-tox-gap4-2018` |
| 125 | 2018 객18 | present | `sj-y-tox-antidote3-2018` |
| 125 | 2018 객19 | merged | `sj-y-tox-latent-2020` ← 2020 객38 |
| 126 | 2018 객20 | present | `sj-y-tox-atropno-2018` |
| 126 | 2018 객21 | present | `sj-y-tox-atropend2-2018` |
| 126 | 2018 객22 | present | `sj-y-tox-paraurine-2018` |
| 127 | 2018 객23 | present | `sj-y-tox-apaptox-2018` |
| 127 | 2017 객32 | merged | `sj-y-tox-dose-2025` ← 2025 객82 |
| 127 | 2017 객33 | present | `sj-y-tox-gap4-2017` |
| 127 | 2017 객35 | merged | `sj-y-tox-latent-2020` ← 2020 객38 |
| 128 | 2017 객36 | merged | `sj-y-tox-atropno-2018` ← 2018 객20 |
| 128 | 2017 객37 | present | `sj-y-tox-paraurine-2017` |
| 129 | 2017 객38 | present | `sj-y-tox-apaptox2-2017` |
| 129 | 2017 추가객2 | present | `sj-y-tox-antidote3-2017` |
| 129 | 2016 객32 | merged | `sj-y-tox-dose-2025` ← 2025 객82 |
| 130 | 2016 객33 | present | `sj-y-tox-gap5-2016` |
| 130 | 2016 객34 | present | `sj-y-tox-charcoal-2016` |
| 130 | 2016 객35 | present | `sj-y-tox-atropend-2016` |
| 130 | 2016 객36 | present | `sj-y-tox-paraurine-2016` |
| 131 | 2016 객37 | present | `sj-y-tox-apaptox2-2016` |
| 131 | 2015 객27 | present | `sj-y-tox-suspect-2015` |
| 132 | 2015 객28 | present | `sj-y-tox-hx-2015` |
| 132 | 2015 객29 | present | `sj-y-tox-opdecon-2015` |
| 133 | 2015 객30 | present | `sj-y-tox-antidote4-2015` |
| 134 | 2015 객31 | present | `sj-y-tox-alkal-2015` |
| 134 | 2015 객39 | present | `sj-y-tox-parasym-2015` |
| 135 | 2015 객40 | present | `sj-y-tox-atropend4-2015` |
| 135 | 2015 객41 | present | `sj-y-tox-ims-2015` |
| 135 | 2015 객42 | present(oos) | `sj-y-tox-pqlung-2015` |
| 136 | 2015 객43 | present | `sj-y-tox-caustic-2015` |
| 136 | 2015 객44 | present | `sj-y-tox-apap10g2-2015` |
| 137 | 2014 객20 | present | `sj-y-tox-charcoal2-2014` |
| 137 | 2014 객21 | merged | `sj-y-tox-alkal-2015` ← 2015 객31 |
| 137 | 2014 객22 | present | `sj-y-tox-antiwrong-2014` |
| 137 | 2014 객30 | present(oos) | `sj-y-tox-suspect3-2014` |
| 138 | 2014 객31 | present | `sj-y-tox-ag4-2014` |
| 138 | 2014 객112 | merged | `sj-y-tox-ims-2015` ← 2015 객41 |
| 139 | 2014 객113 | present(oos) | `sj-y-tox-pqlung3-2014` |
| 139 | 2014 객114 | present(oos) | `sj-y-tox-pqprog-2014` |
| 139 | 2014 객115 | present | `sj-y-tox-apap10g-2014` |
| 140 | 2014 객116 | present | `sj-y-tox-causticacid-2014` |
| 140 | 2013 객16 | merged | `sj-y-tox-suspect-2015` ← 2015 객27 |
| 140 | 2013 객17 | merged | `sj-y-tox-hx-2015` ← 2015 객28 |
| 141 | 2013 객18 | present | `sj-y-tox-opdecon-2013` |
| 141 | 2013 객19 | merged | `sj-y-tox-alkal-2015` ← 2015 객31 |
| 142 | 2013 객22 | present | `sj-y-tox-musc13-2013` |
| 143 | 2013 객23 | present | `sj-y-tox-atchal-2013` |
| 143 | 2013 객24 | present(oos) | `sj-y-tox-pqlung2-2013` |
| 143 | 2013 객25 | present(oos) | `sj-y-tox-pqprog-2013` |
| 144 | 2013 객26 | present | `sj-y-tox-apap5g3-2013` |
| 144 | 2013 객27 | present | `sj-y-tox-caustic2-2013` |
| 144 | 2012 객17 | present | `sj-y-tox-suspect2-2012` |
| 145 | 2012 객20 | merged | `sj-y-tox-alkal-2015` ← 2015 객31 |
| 145 | 2012 객83 | present | `sj-y-tox-muscagent-2012` |
| 145 | 2012 객84 | present | `sj-y-tox-atropend5-2012` |
| 146 | 2012 객85 | merged | `sj-y-tox-ims-2015` ← 2015 객41 |
| 146 | 2012 객87 | merged | `sj-y-tox-apap10g-2014` ← 2014 객115 |
| 146 | 2012 객88 | present | `sj-y-tox-caustic3-2012` |
| 147 | 2011 객30 | present | `sj-y-tox-muscagent2-2011` |
| 147 | 2011 객31 | present | `sj-y-tox-atropend3-2011` |
| 147 | 2011 객32 | present | `sj-y-tox-ims2-2011` |
| 148 | 2011 객33 | present(oos) | `sj-y-tox-pqlung2-2011` |
| 148 | 2011 객34 | merged | `sj-y-tox-apap10g-2014` ← 2014 객115 |
| 148 | 2011 객35 | present | `sj-y-tox-caustic4-2011` |

## 151–212 BLS·ACLS

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 153 | 2025 객27 | present | `sj-y-acls-airway-2025` |
| 153 | 2025 객28 | present | `sj-y-acls-defib-2025` |
| 154 | 2025 객29 | present | `sj-y-acls-polyvt-2025` |
| 154 | 2025 객30 | present | `sj-y-acls-tachy45-2025` |
| 154 | 2025 객73 | present | `sj-y-acls-pbrady-2025` |
| 155 | 2025 객74 | present | `sj-y-acls-ppsvt-2025` |
| 155 | 2025 객75 | present | `sj-y-acls-pvf30-2025` |
| 156 | 2025 객76 | present | `sj-y-acls-pepi-2025` |
| 156 | 2023 객5 | present | `sj-y-acls-pcall-2023` |
| 156 | 2023 객6 | present | `sj-y-acls-pvfj-2023` |
| 157 | 2023 객7 | present | `sj-y-acls-pasys-2023` |
| 157 | 2023 객8 | present | `sj-y-acls-pcomp8-2023` |
| 158 | 2023 객9 | present | `sj-y-acls-blsrole-2023` |
| 158 | 2023 객10 | present | `sj-y-acls-care-2023` |
| 159 | 2023 객11 | present | `sj-y-acls-brady-2023` |
| 159 | 2023 객12 | present | `sj-y-acls-unstable-2023` |
| 160 | 2023 객13 | present | `sj-y-acls-tdpmg-2023` |
| 160 | 2022 객2 | present | `sj-y-acls-fbao-2022` |
| 161 | 2022 객3 | present | `sj-y-acls-aednoshock-2022` |
| 161 | 2022 객4 | present | `sj-y-acls-witness-2022` |
| 162 | 2022 객5 | present | `sj-y-acls-care-2022` |
| 162 | 2022 객6 | present | `sj-y-acls-polyvt-2022` |
| 162 | 2022 객7 | present | `sj-y-acls-p2resc-2022` |
| 162 | 2021 객1 | present | `sj-y-acls-ihca-2021` |
| 163 | 2021 객2 | present | `sj-y-acls-advvent-2021` |
| 163 | 2021 객3 | present | `sj-y-acls-hq3-2021` |
| 163 | 2021 객4 | present | `sj-y-acls-pepi-2021` |
| 164 | 2021 객5 | present | `sj-y-acls-pratio-2021` |
| 164 | 2021 객6 | present | `sj-y-acls-ppsvt-2021` |
| 164 | 2021 객7 | present | `sj-y-acls-pvfrhythm-2021` |
| 165 | 2021 객8 | present | `sj-y-acls-pvf60-2021` |
| 165 | 2021 객9 | present | `sj-y-acls-vfpl-2021` |
| 165 | 2021 객10 | present | `sj-y-acls-pio-2021` |
| 166 | 2021 객11 | present | `sj-y-acls-care-2021` |
| 166 | 2021 객12 | present | `sj-y-acls-brady-2021` |
| 167 | 2021 주1 | present | `sj-y-acls-hqcpr-2021` |
| 167 | 2020 객27 | present | `sj-y-acls-ihca-2020` |
| 168 | 2020 객28 | present | `sj-y-acls-postshock-2020` |
| 168 | 2020 객29 | present | `sj-y-acls-advvent-2020` |
| 169 | 2020 객30 | present | `sj-y-acls-care-2020` |
| 169 | 2020 객31 | present | `sj-y-acls-polyvt-2020` |
| 169 | 2020 객33 | present | `sj-y-acls-pepi-2020` |
| 170 | 2020 주2 | present | `sj-y-acls-hqcpr-2020` |
| 170 | 2019 객1 | present | `sj-y-acls-cprfalse-2019` |
| 170 | 2019 객2 | present | `sj-y-acls-blsok-2019` |
| 171 | 2019 객3 | present | `sj-y-acls-aed-2019` |
| 171 | 2019 객4 | present | `sj-y-acls-pepi-2019` |
| 171 | 2019 객5 | present | `sj-y-acls-pcomp-2019` |
| 172 | 2019 객6 | present | `sj-y-acls-padeno-2019` |
| 172 | 2019 객7 | merged | `sj-y-acls-fbao-2016` ← 2016 객12 |
| 172 | 2019 객8 | present | `sj-y-acls-pvfrhythm-2019` |
| 173 | 2019 객9 | present | `sj-y-acls-pvfmx-2019` |
| 173 | 2019 객10 | present | `sj-y-acls-defib-2019` |
| 174 | 2019 객11 | present | `sj-y-acls-airway-2019` |
| 174 | 2019 객12 | present | `sj-y-acls-vfpl-2019` |
| 175 | 2019 주1 | present | `sj-y-acls-asys-2019` |
| 175 | 2019 주2 | present | `sj-y-acls-vfcommon-2019` |
| 176 | 2019 주36 | present | `sj-y-acls-hqcpr-2019` |
| 176 | 2018 객24 | present | `sj-y-acls-pvf2nd-2018` |
| 176 | 2018 객25 | present | `sj-y-acls-pepi-2018` |
| 176 | 2018 객26 | present | `sj-y-acls-pratio-2018` |
| 177 | 2018 객27 | present | `sj-y-acls-ppulse-2018` |
| 177 | 2018 객28 | present | `sj-y-acls-pbrady-2018` |
| 178 | 2018 객29 | merged | `sj-y-acls-padeno-2019` ← 2019 객6 |
| 178 | 2018 객30 | present | `sj-y-acls-care-2018` |
| 178 | 2018 객31 | present | `sj-y-acls-bradyatro-2018` |
| 179 | 2018 객32 | present | `sj-y-acls-polyvt-2018` |
| 179 | 2018 객33 | present | `sj-y-acls-tachy45-2018` |
| 180 | 2018 객34 | present | `sj-y-acls-vf10a-2018` |
| 181 | 2018 객35 | present | `sj-y-acls-vf10b-2018` |
| 181 | 2018 주36 | present | `sj-y-acls-hqcpr-2018` |
| 182 | 2017 객1 | present | `sj-y-acls-cprfalse-2017` |
| 182 | 2017 객2 | present | `sj-y-acls-blsok-2017` |
| 182 | 2017 객3 | present | `sj-y-acls-aed-2017` |
| 183 | 2017 주4 | present | `sj-y-acls-hqcpr-2017` |
| 183 | 2017 객5 | present | `sj-y-acls-pepi-2017` |
| 183 | 2017 객6 | present | `sj-y-acls-infbls-2017` |
| 183 | 2017 객7 | present | `sj-y-acls-psvt45-2017` |
| 184 | 2017 객8 | present | `sj-y-acls-hypervent-2017` |
| 184 | 2017 객9 | present | `sj-y-acls-ihgasp-2017` |
| 185 | 2017 객10 | present | `sj-y-acls-etco2-2017` |
| 185 | 2017 객11 | present | `sj-y-acls-vf2-2017` |
| 186 | 2017 객12 | present | `sj-y-acls-care-2017` |
| 186 | 2017 객13 | present | `sj-y-acls-drown-2017` |
| 186 | 2017 객14 | present | `sj-y-acls-tachy45-2017` |
| 187 | 2017 객15 | present | `sj-y-acls-vtunst-2017` |
| 187 | 2017 객16 | present | `sj-y-acls-tdpdrug-2017` |
| 188 | 2016 객1 | present | `sj-y-acls-cprfalse-2016` |
| 188 | 2016 객3 | present | `sj-y-acls-flow-2016` |
| 189 | 2016 객4 | present | `sj-y-acls-hcp-2016` |
| 189 | 2016 객5 | present | `sj-y-acls-hq5-2016` |
| 189 | 2016 객6 | present | `sj-y-acls-defib16-2016` |
| 190 | 2016 객7 | present | `sj-y-acls-care-2016` |
| 190 | 2016 객8 | present | `sj-y-acls-bradyatro-2016` |
| 191 | 2016 객9 | present | `sj-y-acls-polyvt-2016` |
| 191 | 2016 객11 | present | `sj-y-acls-infbls-2016` |
| 191 | 2016 객12 | merged | `sj-y-acls-fbao-2019` ← 2019 객7 |
| 192 | 2016 객13 | present | `sj-y-acls-pvfrhythm-2016` |
| 192 | 2016 객14 | present | `sj-y-acls-pvfmx-2016` |
| 192 | 2016 객15 | present | `sj-y-acls-pepi-2016` |
| 193 | 2016 객16 | present | `sj-y-acls-ppsvt-2016` |
| 194 | 2016 R38 | present | `sj-y-acls-vf10c-2016` |
| 194 | 2016 R39 | present | `sj-y-acls-vf10d-2016` |
| 194 | 2015 객19 | present | `sj-y-acls-lqt-2015` |
| 195 | 2015 객20 | present | `sj-y-acls-tdpmgfail-2015` |
| 195 | 2015 객22 | present | `sj-y-acls-vfanti-2015` |
| 195 | 2015 객23 | present | `sj-y-acls-polyvt-2015` |
| 196 | 2015 객24 | present | `sj-y-acls-care-2015` |
| 196 | 2015 객26 | present | `sj-y-acls-pepi-2015` |
| 196 | 2014 객10 | present(oos) | `sj-y-acls-cannon-2014` |
| 197 | 2014 객11 | present | `sj-y-acls-cavb-2014` |
| 197 | 2014 객16 | present | `sj-y-acls-care-2014` |
| 198 | 2014 객17 | present | `sj-y-acls-ttm-2014` |
| 199 | 2014 객18 | present | `sj-y-acls-ppsvt-2014` |
| 200 | 2014 객19 | present | `sj-y-acls-pvfmx-2014` |
| 200 | 2014 객28 | present | `sj-y-acls-vf45-2014` |
| 201 | 2014 객29 | present | `sj-y-acls-pea-2014` |
| 202 | 2013 객5 | present | `sj-y-acls-vfnext-2013` |
| 202 | 2013 객15 | present(oos) | `sj-y-acls-pems-2013` |
| 203 | 2013 객22 | present | `sj-y-acls-pvfmx-2013` |
| 203 | 2013 객23 | present | `sj-y-acls-polyvt-2013` |
| 203 | 2013 객24 | present | `sj-y-acls-tdpcase-2013` |
| 204 | 2013 객25 | present | `sj-y-acls-tdpcase-2013-객25` |
| 204 | 2013 객55 | present | `sj-y-acls-brady40-2013` |
| 205 | 2012 객6 | present(oos) | `sj-y-acls-cannon-2012` |
| 205 | 2012 객7 | present | `sj-y-acls-tdpcause-2012` |
| 205 | 2012 객8 | present(oos) | `sj-y-acls-vtecg-2012` |
| 206 | 2012 객15 | present | `sj-y-acls-pcpr-2012` |
| 206 | 2012 객16 | present | `sj-y-acls-pcomp-2012` |
| 207 | 2012 객21 | present(oos) | `sj-y-acls-vt21-2012` |
| 208 | 2012 객22 | present | `sj-y-acls-hypervent-2012` |
| 208 | 2012 객23 | merged | `sj-y-acls-vfanti-2015` ← 2015 객22 |
| 209 | 2012 객24 | present | `sj-y-acls-vfnext-2012` |
| 209 | 2012 주29 | present(oos) | `sj-y-acls-brugada-2012` |
| 210 | 2012 주30 | present | `sj-y-acls-penergy-2012` |
| 210 | 2012 객29 | present | `sj-y-acls-atls-2012` |
| 210 | 2012 객30 | present | `sj-y-acls-tbi-2012` |
| 211 | 2012 객31 | present | `sj-y-acls-gcs-2012` |
| 211 | 2012 객32 | present | `sj-y-acls-fast-2012` |
| 212 | 2012 객33 | present | `sj-y-acls-crush-2012` |

## 213–264 물리적 손상

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 214 | 2025 객23 | present | `sj-y-phys-frost-2025` |
| 214 | 2025 객24 | present | `sj-y-phys-elec-2025` |
| 214 | 2025 객25 | present | `sj-y-phys-hypovf-2025` |
| 215 | 2025 객26 | present | `sj-y-phys-snakefa-2025` |
| 215 | 2025 객66 | present | `sj-y-phys-dcs-2025` |
| 215 | 2025 객67 | present | `sj-y-phys-amsprev-2025` |
| 215 | 2025 객68 | present | `sj-y-phys-nuke-2025` |
| 216 | 2025 객71 | present | `sj-y-phys-cspine-2025` |
| 216 | 2023 객55 | present | `sj-y-phys-age-2023` |
| 216 | 2023 객56 | present | `sj-y-phys-amsprev-2023` |
| 216 | 2023 객57 | present | `sj-y-phys-jelly-2023` |
| 217 | 2023 객58 | present | `sj-y-phys-heatexh-2023` |
| 217 | 2023 객59 | present | `sj-y-phys-snakeg1-2023` |
| 217 | 2023 객60 | present | `sj-y-phys-snakeband-2023` |
| 218 | 2022 객34 | present | `sj-y-phys-frost-2022` |
| 218 | 2022 객35 | present | `sj-y-phys-heatcramp-2022` |
| 218 | 2022 객36 | present | `sj-y-phys-dcslaw-2022` |
| 219 | 2021 객19 | present | `sj-y-phys-frost-2021` |
| 219 | 2021 객20 | present | `sj-y-phys-heatexh-2021` |
| 220 | 2021 객21 | present | `sj-y-phys-snakeg1-2021` |
| 220 | 2021 객22 | present | `sj-y-phys-snakeband-2021` |
| 220 | 2021 객27 | present | `sj-y-phys-boyle-2021` |
| 221 | 2021 객28 | present | `sj-y-phys-accl-2021` |
| 221 | 2021 객29 | present | `sj-y-phys-drown-2021` |
| 222 | 2021 객30 | present | `sj-y-phys-nuke-2021` |
| 222 | 2020 객17 | present(oos) | `sj-y-phys-dcslaw-2020` |
| 222 | 2020 객18 | present | `sj-y-phys-amsprev-2020` |
| 223 | 2020 객19 | present | `sj-y-phys-heatexh-2020` |
| 224 | 2020 객21 | present | `sj-y-phys-snakeband-2020` |
| 224 | 2019 객1 | merged | `sj-y-phys-snakefa-2025` ← 2025 객26 |
| 225 | 2019 객2 | merged | `sj-y-phys-heatexh-2016` ← 2016 객18 |
| 225 | 2019 객3 | present | `sj-y-phys-elec-2019` |
| 226 | 2019 객4 | present | `sj-y-phys-hypovf-2019` |
| 226 | 2019 객17 | present | `sj-y-phys-dcs-2019` |
| 226 | 2019 객18 | present | `sj-y-phys-drown1st-2019` |
| 226 | 2019 객19 | present | `sj-y-phys-nuke-2019` |
| 227 | 2019 객20 | present | `sj-y-phys-accl-2019` |
| 227 | 2018 객4 | present | `sj-y-phys-snakemisc-2018` |
| 228 | 2018 객5 | present | `sj-y-phys-frostwrong-2018` |
| 228 | 2018 객6 | present | `sj-y-phys-heatstrokex-2018` |
| 228 | 2018 객7 | present | `sj-y-phys-hypovf29-2018` |
| 229 | 2018 객28 | present | `sj-y-phys-gaslaw-2018` |
| 229 | 2018 객29 | present | `sj-y-phys-ams2800-2018` |
| 230 | 2018 객30 | present | `sj-y-phys-drown1st-2018` |
| 230 | 2018 객31 | present | `sj-y-phys-nuke-2018` |
| 230 | 2017 객31 | present | `sj-y-phys-ear-2017` |
| 231 | 2017 객32 | present | `sj-y-phys-drown-2017` |
| 232 | 2017 객33 | present | `sj-y-phys-nuke-2017` |
| 232 | 2017 객34 | present | `sj-y-phys-lympho-2017` |
| 232 | 2017 객35 | present | `sj-y-phys-frost-2017` |
| 233 | 2017 객36 | merged | `sj-y-phys-heatexh-2012` ← 2012 객77 |
| 233 | 2017 객37 | present | `sj-y-phys-snakeg1-2017` |
| 234 | 2017 객38 | present | `sj-y-phys-snakecoag-2017` |
| 234 | 2016 객12 | merged | `sj-y-phys-ams2800-2016` ← 2016 객16 |
| 235 | 2016 객13 | present | `sj-y-phys-nuke-2016` |
| 235 | 2016 객14 | present | `sj-y-phys-dcs-2016` |
| 235 | 2016 객15 | merged | `sj-y-phys-lympho-2013` ← 2013 객40 |
| 236 | 2016 객16 | merged | `sj-y-phys-ams2800-2014` ← 2014 객106 |
| 236 | 2016 객17 | present | `sj-y-phys-frost-2016` |
| 236 | 2016 객18 | merged | `sj-y-phys-heatexh-2023` ← 2023 객58 |
| 237 | 2016 객19 | present | `sj-y-phys-snakeg1-2016` |
| 237 | 2016 객20 | present | `sj-y-phys-snakeg1-2016-객20` |
| 237 | 2015 객35 | present | `sj-y-phys-frostgr-2015` |
| 238 | 2015 객36 | present | `sj-y-phys-frost15-2015` |
| 238 | 2015 객26 | present | `sj-y-phys-frostworst-2015` |
| 238 | 2015 객27 | present | `sj-y-phys-snakeband-2015` |
| 239 | 2015 객28 | present | `sj-y-phys-heatcramp-2015` |
| 239 | 2015 객29 | merged | `sj-y-phys-snakecoag-2017` ← 2017 객38 |
| 240 | 2015 객34 | merged | `sj-y-phys-dcs-2014` ← 2014 객105 |
| 240 | 2015 객35 | merged | `sj-y-phys-drown-2013` ← 2013 객37 |
| 241 | 2015 객36 | present | `sj-y-phys-nuke-2015` |
| 242 | 2015 객37 | merged | `sj-y-phys-ams2800-2013` ← 2013 객39 |
| 242 | 2015 객43 | present | `sj-y-phys-snakeshock-2015` |
| 242 | 2015 객44 | present | `sj-y-phys-snakepep-2015` |
| 242 | 2014 객35 | merged | `sj-y-phys-snakeshock-2013` ← 2013 객50 |
| 243 | 2014 객36 | present | `sj-y-phys-snakehyal-2014` |
| 243 | 2014 객37 | present | `sj-y-phys-snakeuo-2014` |
| 244 | 2014 객38 | present(oos) | `sj-y-phys-rabies-2014` |
| 244 | 2014 객53 | present | `sj-y-phys-frostmass-2014` |
| 245 | 2014 객103 | merged | `sj-y-phys-lympho-2017` ← 2017 객34 |
| 245 | 2014 객105 | merged | `sj-y-phys-dcs-2025` ← 2025 객66 |
| 245 | 2014 객106 | merged | `sj-y-phys-ams2800-2018` ← 2018 객29 |
| 246 | 2014 객107 | present | `sj-y-phys-frost-2014` |
| 246 | 2014 객108 | merged | `sj-y-phys-heatexh-2023` ← 2023 객58 |
| 247 | 2014 객109 | present | `sj-y-phys-snakeg1-2014` |
| 247 | 2014 객110 | present | `sj-y-phys-heatloss-2014` |
| 247 | 2013 객11 | present | `sj-y-phys-frostgr-2013` |
| 247 | 2013 객12 | present | `sj-y-phys-frostfield-2013` |
| 248 | 2013 객37 | merged | `sj-y-phys-drown-2021` ← 2021 객29 |
| 248 | 2013 객38 | merged | `sj-y-phys-dcs-2025` ← 2025 객66 |
| 249 | 2013 객39 | merged | `sj-y-phys-ams2800-2018` ← 2018 객29 |
| 249 | 2013 객40 | merged | `sj-y-phys-lympho-2017` ← 2017 객34 |
| 249 | 2013 객50 | merged | `sj-y-phys-snakeshock-2015` ← 2015 객43 |
| 249 | 2013 객51 | present | `sj-y-phys-snakepep-2013` |
| 249 | 2013 객54 | present(oos) | `sj-y-phys-rabies-2013` |
| 250 | 2012 객34 | merged | `sj-y-phys-frostgr-2011` ← 2011 객6 |
| 250 | 2012 객35 | merged | `sj-y-phys-frostfield-2011` ← 2011 객7 |
| 251 | 2012 객60 | present | `sj-y-phys-snakepep-2012` |
| 251 | 2012 객61 | present | `sj-y-phys-rabies-2012` |
| 252 | 2012 객76 | present | `sj-y-phys-frost-2012` |
| 252 | 2012 객77 | merged | `sj-y-phys-heatexh-2023` ← 2023 객58 |
| 253 | 2012 객78 | merged | `sj-y-phys-snakeg1-2011` ← 2011 객30 |
| 254 | 2012 객79 | present | `sj-y-phys-amssx-2012` |
| 254 | 2012 객80 | present | `sj-y-phys-accl-2012` |
| 255 | 2012 객81 | merged | `sj-y-phys-heatloss-2014` ← 2014 객110 |
| 255 | 2012 객82 | present(oos) | `sj-y-phys-dcsrisk-2012` |
| 255 | 2011 객6 | merged | `sj-y-phys-frostgr-2010` ← 2010 객34 |
| 256 | 2011 객7 | merged | `sj-y-phys-frostfield-2010` ← 2010 객35 |
| 256 | 2011 객28 | present | `sj-y-phys-frost-2011` |
| 256 | 2011 객29 | merged | `sj-y-phys-heatexh-2023` ← 2023 객58 |
| 256 | 2011 객30 | merged | `sj-y-phys-snakeg1-2010` ← 2010 객55 |
| 257 | 2011 객31 | merged | `sj-y-phys-amssx-2010` ← 2010 객56 |
| 257 | 2011 객32 | present | `sj-y-phys-accl-2011` |
| 258 | 2011 객33 | present | `sj-y-phys-hunter-2011` |
| 258 | 2011 객22 | present | `sj-y-phys-snakefield-2011` |
| 258 | 2011 객23 | present | `sj-y-phys-rabies-2011` |
| 259 | 2010 객34 | merged | `sj-y-phys-frostgr-2015` ← 2015 객35 |
| 259 | 2010 객35 | merged | `sj-y-phys-frostfield-2013` ← 2013 객12 |
| 259 | 2010 객53 | present | `sj-y-phys-frost-2010` |
| 260 | 2010 객54 | present | `sj-y-phys-heatstroke-2010` |
| 260 | 2010 객55 | merged | `sj-y-phys-snakeg1-2023` ← 2023 객59 |
| 260 | 2010 객56 | merged | `sj-y-phys-amssx-2012` ← 2012 객79 |
| 261 | 2010 객57 | present | `sj-y-phys-accl-2010` |
| 261 | 2010 객58 | merged | `sj-y-phys-snakefa-2025` ← 2025 객26 |
| 262 | 2010 객59 | merged | `sj-y-phys-heatloss-2014` ← 2014 객110 |
| 262 | 2010 객60 | present(oos) | `sj-y-phys-dcsrisk-2010` |
| 262 | 2010 객72 | present | `sj-y-phys-snakefield-2010` |
| 263 | 2010 객73 | present | `sj-y-phys-rabies-2010` |

## 265–276 기도확보

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 266 | 2025 객39 | present | `sj-y-airway-unc-2025` |
| 266 | 2025 객40 | present | `sj-y-airway-triple-2025` |
| 266 | 2025 객41 | present | `sj-y-airway-etproc-2025` |
| 267 | 2025 객42 | present | `sj-y-airway-etadv-2025` |
| 267 | 2023 객14 | present | `sj-y-airway-etadv-2023` |
| 267 | 2023 객25 | present | `sj-y-airway-unc-2023` |
| 268 | 2023 객26 | present | `sj-y-airway-cspine-2023` |
| 268 | 2022 객8 | present | `sj-y-airway-triple-2022` |
| 269 | 2022 객9 | present | `sj-y-airway-etproc-2022` |
| 269 | 2021 객5 | present | `sj-y-airway-htcl-2021` |
| 269 | 2021 객6 | present | `sj-y-airway-infant-2021` |
| 269 | 2020 객2 | present(oos) | `sj-y-airway-narrow-2020` |
| 270 | 2020 객26 | present | `sj-y-airway-htcl-2020` |
| 270 | 2019 객3 | present | `sj-y-airway-infant-2019` |
| 270 | 2019 객4 | merged | `sj-y-airway-htcl-2018` ← 2018 객6 |
| 271 | 2018 객5 | present | `sj-y-airway-infant-2018` |
| 271 | 2018 객6 | merged | `sj-y-airway-htcl-2021` ← 2021 객5 |
| 271 | 2017 객5 | present(oos) | `sj-y-airway-narrow-2017` |
| 272 | 2017 객6 | present | `sj-y-airway-infant-2017` |
| 272 | 2016 객5 | present(oos) | `sj-y-airway-narrow-2016` |
| 272 | 2016 객6 | present | `sj-y-airway-confirm-2016` |
| 273 | 2015 객13 | present | `sj-y-airway-o2dev-2015` |
| 273 | 2015 객14 | present(oos) | `sj-y-airway-aado2-2015` |
| 273 | 2014 객12 | merged(oos) | `sj-y-airway-narrow-2013` ← 2013 객13 |
| 273 | 2014 객13 | present | `sj-y-airway-vq-2014` |
| 274 | 2013 객13 | merged(oos) | `sj-y-airway-narrow-2014` ← 2014 객12 |
| 274 | 2013 객14 | present(oos) | `sj-y-airway-ards-2013` |
| 274 | 2012 객9 | present(oos) | `sj-y-airway-infant-2012` |
| 275 | 2012 객10 | merged | `sj-y-airway-o2dev-2015` ← 2015 객13 |
| 275 | 2012 객28 | present(oos) | `sj-y-airway-asthma-2012` |
| 276 | 2011 객17 | present | `sj-y-airway-confirm-2011` |

## 277–287 환자감시

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 278 | 2025 객45 | present | `sj-y-mon-asa-2025` |
| 278 | 2025 객46 | present | `sj-y-mon-cap-2025` |
| 278 | 2025 객47 | present | `sj-y-mon-bp-2025` |
| 279 | 2025 객48 | present | `sj-y-mon-hypo-2025` |
| 279 | 2023 객83 | merged | `sj-y-mon-cap-2015` ← 2015 객18 |
| 279 | 2023 객84 | present | `sj-y-mon-bp-2023` |
| 280 | 2021 객13 | present | `sj-y-mon-cuff-2021` |
| 280 | 2020 객34 | present | `sj-y-mon-cuff-2020` |
| 280 | 2018 객24 | present | `sj-y-mon-vent-2018` |
| 281 | 2017 객21 | present | `sj-y-mon-vent-2017` |
| 281 | 2016 객21 | present | `sj-y-mon-bpind-2016` |
| 282 | 2016 객22 | merged | `sj-y-mon-vent-2018` ← 2018 객24 |
| 283 | 2015 객15 | present | `sj-y-mon-basic-2015` |
| 283 | 2015 객16 | present | `sj-y-mon-inv-2015` |
| 283 | 2015 객17 | present | `sj-y-mon-art-2015` |
| 284 | 2015 객18 | merged | `sj-y-mon-cap-2025` ← 2025 객46 |
| 284 | 2014 객99 | present | `sj-y-mon-thy-2014` |
| 284 | 2014 객100 | present | `sj-y-mon-intub-2014` |
| 285 | 2014 객102 | present | `sj-y-mon-spo2scr-2014` |
| 286 | 2012 객2 | present | `sj-y-mon-intub-2012` |
| 286 | 2012 객4 | merged | `sj-y-mon-spo2scr-2014` ← 2014 객102 |
| 287 | 2011 객17 | present | `sj-y-mon-intub-2011` |
| 287 | 2011 주4 | present | `sj-y-mon-pox-2011` |
| 287 | 2011 주5 | present | `sj-y-mon-allen-2011` |

## 288–304 통증

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 289 | 2025 객43 | present | `sj-y-pain-type-2025` |
| 289 | 2025 객44 | present | `sj-y-pain-ctrl-2025` |
| 289 | 2023 객85 | merged | `sj-y-pain-ctrl-2025` ← 2025 객44 |
| 290 | 2022 객50 | present | `sj-y-pain-gen-2022` |
| 290 | 2021 객2 | present | `sj-y-pain-path-2021` |
| 291 | 2021 객3 | present | `sj-y-pain-pca-2021` |
| 291 | 2021 객4 | present(oos) | `sj-y-pain-tpi-2021` |
| 291 | 2020 객26 | present | `sj-y-pain-path-2020` |
| 292 | 2020 객27 | present | `sj-y-pain-pca-2020` |
| 292 | 2020 객28 | merged(oos) | `sj-y-pain-tpi-2016` ← 2016 객2 |
| 292 | 2019 객5 | present | `sj-y-pain-path-2019` |
| 293 | 2019 객6 | present | `sj-y-pain-pca-2019` |
| 293 | 2019 객7 | merged(oos) | `sj-y-pain-tpi-2021` ← 2021 객4 |
| 293 | 2018 객18 | present | `sj-y-pain-path-2018` |
| 294 | 2018 객19 | present | `sj-y-pain-pca-2018` |
| 294 | 2018 객20 | merged(oos) | `sj-y-pain-tpi-2021` ← 2021 객4 |
| 294 | 2017 객16 | merged | `sj-y-pain-path-2013` ← 2013 객22 |
| 295 | 2017 객17 | present | `sj-y-pain-pca-2017` |
| 295 | 2017 객18 | merged(oos) | `sj-y-pain-tpi-2021` ← 2021 객4 |
| 296 | 2016 객1 | merged | `sj-y-pain-pca-2011` ← 2011 객27 |
| 296 | 2016 객2 | merged(oos) | `sj-y-pain-tpi-2021` ← 2021 객4 |
| 297 | 2016 객3 | present | `sj-y-pain-disc-2016` |
| 298 | 2015 객22 | present | `sj-y-pain-opside-2015` |
| 298 | 2013 객4 | present | `sj-y-pain-opside-2013` |
| 298 | 2013 객22 | merged | `sj-y-pain-path-2021` ← 2021 객2 |
| 299 | 2013 객25 | present | `sj-y-pain-who-2013` |
| 299 | 2013 객26 | present | `sj-y-pain-who-2013-객26` |
| 299 | 2013 객27 | present | `sj-y-pain-scale-2013` |
| 300 | 2012 객8 | present | `sj-y-pain-opside-2012` |
| 300 | 2012 객15 | merged | `sj-y-pain-pca-2021` ← 2021 객3 |
| 300 | 2012 객16 | merged | `sj-y-pain-who-2011` ← 2011 객28 |
| 300 | 2012 객17 | present | `sj-y-pain-opside2-2012` |
| 301 | 2012 객18 | merged | `sj-y-pain-scale-2013` ← 2013 객27 |
| 301 | 2011 객27 | merged | `sj-y-pain-opside-2015` ← 2015 객22 |
| 302 | 2011 주4 | present | `sj-y-pain-kind-2011` |
| 302 | 2011 객27 | merged | `sj-y-pain-pca-2021` ← 2021 객3 |
| 302 | 2011 객28 | merged | `sj-y-pain-who-2013` ← 2013 객25 |
| 303 | 2011 객29 | present(oos) | `sj-y-pain-mps-2011` |
| 303 | 2011 객30 | present | `sj-y-pain-vas-2011` |

## 305–326 수혈

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 306 | 2023 객20 | present | `sj-y-transf-trali-2023` |
| 306 | 2023 객21 | present | `sj-y-transf-ahtr-2023` |
| 306 | 2022 객14 | present | `sj-y-transf-rbcx-2022` |
| 307 | 2021 객1 | present | `sj-y-transf-gen-2021` |
| 307 | 2021 객2 | present | `sj-y-transf-cons-2021` |
| 308 | 2021 객3 | present | `sj-y-transf-comp-2021` |
| 308 | 2021 객4 | merged | `sj-y-transf-rbcx-2022` ← 2022 객14 |
| 310 | 2020 객71 | present | `sj-y-transf-comp-2020` |
| 310 | 2019 객23 | present | `sj-y-transf-gen-2019` |
| 311 | 2019 객24 | merged | `sj-y-transf-cons-2021` ← 2021 객2 |
| 311 | 2018 객1 | merged | `sj-y-transf-gen-2017` ← 2017 객1 |
| 312 | 2018 객2 | merged | `sj-y-transf-cons-2021` ← 2021 객2 |
| 312 | 2018 객17 | present | `sj-y-transf-mt-2018` |
| 313 | 2018 객18 | present | `sj-y-transf-iv-2018` |
| 313 | 2018 객19 | present | `sj-y-transf-bmt-2018` |
| 313 | 2018 객20 | present | `sj-y-transf-sob-2018` |
| 314 | 2017 객26 | present | `sj-y-transf-mt-2017` |
| 314 | 2017 객1 | merged | `sj-y-transf-gen-2012` ← 2012 객4 |
| 315 | 2017 객2 | merged | `sj-y-transf-cons-2021` ← 2021 객2 |
| 315 | 2017 객19 | present(oos) | `sj-y-transf-ugib-2017` |
| 316 | 2017 객20 | present | `sj-y-transf-iv-2017` |
| 316 | 2017 객21 | merged | `sj-y-transf-bmt-2018` ← 2018 객19 |
| 316 | 2017 객22 | present(oos) | `sj-y-transf-irr-2017` |
| 317 | 2016 객9 | merged | `sj-y-transf-gen-2011` ← 2011 객5 |
| 317 | 2016 객10 | merged | `sj-y-transf-cons-2021` ← 2021 객2 |
| 318 | 2016 객19 | present | `sj-y-transf-abo-2016` |
| 318 | 2016 객20 | present | `sj-y-transf-iv-2016` |
| 319 | 2016 객21 | present | `sj-y-transf-cmv-2016` |
| 319 | 2015 객17 | present | `sj-y-transf-time-2015` |
| 319 | 2015 객18 | merged | `sj-y-transf-iv-2011` ← 2011 객1 |
| 319 | 2015 객19 | present | `sj-y-transf-cmv-2015` |
| 320 | 2015 객20 | present(oos) | `sj-y-transf-irr-2015` |
| 320 | 2015 객24 | merged | `sj-y-transf-gen-2021` ← 2021 객1 |
| 321 | 2014 객16 | present | `sj-y-transf-abscr-2014` |
| 321 | 2014 객17 | present | `sj-y-transf-ret-2014` |
| 321 | 2014 객18 | present | `sj-y-transf-sob-2014` |
| 322 | 2013 객1 | merged | `sj-y-transf-ret-2012` ← 2012 주39 |
| 322 | 2013 객2 | present | `sj-y-transf-pretest-2013` |
| 323 | 2013 객3 | present(oos) | `sj-y-transf-immu-2013` |
| 323 | 2013 객4 | merged | `sj-y-transf-iv-2018` ← 2018 객18 |
| 323 | 2013 객5 | present(oos) | `sj-y-transf-gvhd-2013` |
| 324 | 2013 주25 | present | `sj-y-transf-mtdef-2013` |
| 324 | 2012 객1 | merged | `sj-y-transf-iv-2018` ← 2018 객18 |
| 324 | 2012 객2 | present | `sj-y-transf-pretest-2012` |
| 324 | 2012 객4 | merged | `sj-y-transf-gen-2021` ← 2021 객1 |
| 325 | 2012 주39 | merged | `sj-y-transf-ret-2011` ← 2011 객2 |
| 325 | 2011 객1 | merged | `sj-y-transf-iv-2018` ← 2018 객18 |
| 325 | 2011 객2 | merged | `sj-y-transf-ret-2014` ← 2014 객17 |
| 325 | 2011 객3 | present(oos) | `sj-y-transf-gvhd-2011` |
| 325 | 2011 객5 | merged | `sj-y-transf-gen-2021` ← 2021 객1 |

## 327–330 전신마취 및 부위마취(앞 4쪽)

| 쪽 | 연도 번호 | 상태 | 야마 key |
|---|---|---|---|
| 328 | 2025 객1 | present | `sj-y-anes-inh-2025` |
| 328 | 2025 객2 | present | `sj-y-anes-lamech-2025` |
| 328 | 2023 객76 | present | `sj-y-anes-total-2023` |
| 329 | 2023 객77 | present | `sj-y-anes-mh-2023` |
| 329 | 2021 객10 | present | `sj-y-anes-mac-2021` |
| 329 | 2021 객11 | present | `sj-y-anes-cuff-2021` |
| 330 | 2021 객12 | present | `sj-y-anes-spci-2021` |
| 330 | 2021 객21 | present | `sj-y-anes-pdph-2021` |
| 330 | 2020 객32 | present(oos) | `sj-y-anes-sevo-2020` |
