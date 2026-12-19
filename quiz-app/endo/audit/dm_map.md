# 당뇨병 야마 배치표 – 12/18 3교시 박지현(총론, dmgen) · 4교시 진흥용(분류, dmcls)

학습지 「2026 내분비대사학 학습지_최종」. 목차 분류가 섞여 있어 목차에 한정하지 않고 「당뇨병」 40–91쪽(본문 전부 읽음)·「당뇨병의 관리」 140–165쪽(본문 전부 읽음)·「내분비학의 역사」 38–39쪽에서 찾았고, 「비만 및 대사증후군」 469–488쪽은 기존 y_mets/y_obes/y_obes_later 보관 문항으로 확인.
읽지 못한 범위(도구가 목차 확정 범위 밖은 거부): 166–179 저혈당, 395–437 합병증, 531–547 CAH, 548–578 신생아, 610–645 병리 – 이 쪽들의 당뇨병 문항은 확인 못 함.

## 1. 카드로 넣은 문항(파일 순서)

| 파일 | 구역 | 묶음(fam) | 연도 | 번호 | 학습지 쪽 | 학습지 장 | 비고 |
|---|---|---|---|---|---|---|---|
| y_dmgen.py | dmgen(YMODS) | dmgen-retest | 2015 | 객40 | 70–71 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-retest | 2014 | 객15 | 75–76 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-ins | 2015 | 객47 | 71 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-ins | 2014 | 객9 | 73–74 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-ins | 2013 | 객36 | 78 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-ins | 2012 | 객24 | 82 | 당뇨병(40–91) | 앞 해와 같은 문제(같은 카드에 묶임) |
| y_dmgen.py | dmgen(YMODS) | dmgen-liver | 2012 | 객17 | 80 | 당뇨병(40–91) | 정답 변경 → 채점 제외 |
| y_dmgen.py | dmgen(YMODS) | dmgen-screen | 2015 | 객48 | 72 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-pre | 2013 | 객33 | 76–77 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-pre | 2012 | 객40 | 84–85 | 당뇨병(40–91) | 정답 변경 → [2, 3] |
| y_dmgen.py | dmgen(YMODS) | dmgen-pre | 2025 | 객57(1차) | 41 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-screen | 2025 | 객58(1차) | 41–42 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2025 | 객6(2차) | 42–43 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-screen | 2023 | 객25 | 44 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-ins | 2023 | 객27 | 45 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2023 | 객28 | 45–46 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-retest | 2023 | 객31 | 46–47 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-pre | 2022 | 객1(2차) | 49–50 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2022 | 객2(2차) | 50 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-retest | 2021 | 객1(2차) | 54 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2021 | 객2(2차) | 54–55 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-ifgt | 2021 | 객3(2차) | 55 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-pre | 2020 | 객8(1차) | 56–57 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-screen | 2020 | 객10(1차) | 57 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-retest | 2020 | 객1(2차) | 57 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2020 | 객2(2차) | 57–58 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2019 | 객3 | 59–60 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2019 | 객4 | 59–60 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2017 | 객48 | 63–64 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-ifgt | 2019 | 객2 | 59 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-ifgt | 2018 | 객9 | 62–63 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-retest | 2019 | 객7 | 61 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-screen | 2017 | 객50 | 64 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-screen | 2017 | 객53 | 65–66 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-retest | 2017 | 객54 | 66 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2017 | 객55 | 66 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-dx | 2016 | 객9 | 66–67 | 당뇨병(40–91) |  |
| y_dmgen.py | dmgen(YMODS) | dmgen-screen | 2016 | 객43 | 68–69 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t1 | 2012 | 객37 | 82–83 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2012 | 객38 | 83 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2013 | 객38 | 79 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2012 | 객18 | 80–81 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2011 | 객51 | 88 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2017 | 객42 | 63·157–158 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-ir | 2014 | 객10 | 74 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-lada | 2025 | 객8(1차) | 141 | 당뇨병의 관리(140–165) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-lada | 2023 | 객14 | 143–144 | 당뇨병의 관리(140–165) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-lada | 2021 | 객9 | 148 | 당뇨병의 관리(140–165) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-lada | 2019 | 객13 | 154 | 당뇨병의 관리(140–165) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-lada | 2020 | 객10 | 152–153 | 당뇨병의 관리(140–165) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-lada | 2012 | 객39 | 83–84 | 당뇨병(40–91) | 정답 변경 → 채점 제외 |
| y_dmcls.py | dmcls(YMODS) | dmcls-lada | 2013 | 객44 | 159 | 당뇨병의 관리(140–165) | 정답 변경 → 채점 제외 |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2014 | 객16 | 76 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2018 | 객1 | 475–476 | 비만 및 대사증후군(469–488) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2012 | 주44 | 85 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2025 | 객5(2차) | 41–42 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2025 | 객7(2차) | 43 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-early | 2023 | 객32 | 47–48 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2023 | 객30 | 46 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2022 | 객12(1차) | 48 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t2 | 2021 | 객7(1차) | 51–52 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2022 | 객3(2차) | 50 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-early | 2021 | 객4(2차) | 55–56 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2020 | 객7(1차) | 56 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-early | 2019 | 객8 | 61 | 당뇨병(40–91) | 앞 해와 같은 문제(같은 카드에 묶임) |
| y_dmcls.py | dmcls(YMODS) | dmcls-early | 2020 | 객4(2차) | 58–59 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t1 | 2019 | 객1 | 59 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-t1 | 2018 | 객3 | 61–62 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2019 | 객6 | 60 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2017 | 객51 | 64–65 | 당뇨병(40–91) |  |
| y_dmcls.py | dmcls(YMODS) | dmcls-gdm | 2015 | 주50 | 70 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-t1imm | 2025 | 객31(2차) | 43–44 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-tepli | 2025 | 객32(2차) | 44 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-ctrl | 2023 | 객26 | 44–45 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-delay | 2023 | 객29 | 46 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-delay | 2022 | 객4(2차) | 51 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-ctrl | 2022 | 객11(1차) | 48 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-ctrl | 2021 | 객8(1차) | 51–52 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-delay | 2020 | 객3(2차) | 57–58 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-amylin | 2017 | 객49 | 63–64 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-amylin | 2016 | 객44 | 69 | 당뇨병(40–91) |  |
| y_dmgen_later.py | dmgen_later(보관) | dmgen-hypo | 2016 | 객45 | 69–70 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-glu | 2022 | 객13(1차) | 48 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-basis | 2022 | 객14(1차) | 48–49 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-a1c | 2021 | 객9(1차) | 53 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-ogtt | 2021 | 객10(1차) | 53–54 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-a1c | 2020 | 객9(1차) | 57 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-a1c | 2018 | 객6 | 62 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-tool | 2016 | 객41-1 | 67 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-tool | 2016 | 객41-2 | 67–68 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-tool | 2016 | 주42-1 | 68 | 당뇨병(40–91) |  |
| y_dmcls_later.py | dmcls_later(보관) | dmcls-tool | 2016 | 객42-2 | 68 | 당뇨병(40–91) |  |

## 2. 중복이라 넣지 않은 문항

| 연도·번호 | 학습지 쪽 | 이미 있는 곳 |
|---|---|---|
| 2013 객37 incretin | 483–484(비만) | y_mets mets-incretin |
| 2012 객23 incretin | 486(비만) | y_mets mets-incretin |
| 2013 객34 대사증후군 | 비만 장 | y_mets |
| 2011 객54 adiponectin | 89 | y_mets |
| 2022 객4 재조합 인슐린 | 당뇨병 장 | y_hist |
| p.90 고아 답칸 객4(인슐린 역사) | 90 | y_hist |
| 2018 객1 임신성 당뇨(475–476) | 475–476(비만) | y_obes_later obes-gdm → 이번에 y_dmcls에 옮김(obes 담당이 보관본 정리 가능) |
| 2013 객33 혈당 용어 | 76–77 | y_obes_later obes-glyc와 같은 문항 → y_dmgen dmgen-pre에 넣음 |

## 3. 올해 총론·분류 수업에 없어 보관만 한 문항(목록만 – 파일에 옮겨 적지 않음)

- 「당뇨병」 72–89쪽 2014–2011 병인·검사 성질 문항: 2014 객49②(β세포 여량)·객50①(HbA1c 성질)·객51③(glucagon 억제)·객11⑤(I/G ratio)·객12④(amylin/first phase, 다툼), 2013 객40③(HbA1c)·객41②(glucagon), 2012 객22①(adiponectin), 2011 객44①·45③·46②·47③(검사 성질)·객48③(OGTT 적응증)·객49③(HbA1c)·객50①(adiponectin)·객52(정답 미상)·객53⑤(1형 항체 역가)·객55④(OGTT 방법) → 병인·진단 검사 세부라 올해 3·4교시 범위 밖. 필요하면 y_dmgen_later/y_dmcls_later에 옮겨 적을 것.
- 「당뇨병의 관리」 141–162쪽 치료·CGM·약물 문항(2025 객35–38, 2023 객11·15·16, 2022 객9–13, 2021 객10–13, 2020 객9·11–13, 2019 객14–16, 2018 객21–24, 2017 객43, 2015 객34, 2013 객45·50·주60, 2012 객41·42·주43·56·57) → 관리 수업 몫(목차 그대로).

## 4. 쪽별 원 메모(읽으며 적은 것 그대로)

```
# workbook 40-91 notes (page: year 객N 답 topic -> assign)
41 2025 객57 ④ prediabetes FPG/HbA1c (박지현 총론 p.8) -> dmgen
41 2025 객58 ④ 선별검사 위험인자 HDL55 (총론 p.12) -> dmgen
41-42 2025-2차 객5 ③ T2 병태생리 C-pep 정상 GAD- (분류 p.12) -> dmcls
42 2025-2차 객6 ④ 진단 가능 (진단및증상 p.14) -> dmgen (p.8) 
43 2025-2차 객7 ③ GDM 24주 75g 95/184/150 (진단및증상 p.40) -> dmcls p.9
43 2025-2차 객31 ① T1 CD4/CD8 HLA (병인및경과 p.4-5) -> later
44 2025-2차 객32 ④ teplizumab -> later
44 2023 객25 ① 무증상/5.7/IGT 회복/정의 -> dmgen (p.8-9,11)
44-45 2023 객26 ③ 조절률 30% -> later(역학 조절률 not in slides) 
45 2023 객27 ③ 인슐린 C-peptide first pass -> dmgen p.21 (50% first pass) 
45-46 2023 객28 ⑤ 증상+FPG?210 추가검사 필요없음 -> dmgen
46 2023 객29 ① 지연 약 orlistat -> later(관리)
46 2023 객30 ② T2 관상동맥등가 -> dmcls (p.7 이환율 관상동맥질환과 같은 위험인자)
46-47 2023 객31 ③ 분만후 FPG120 HbA1c6.7 -> 당화혈색소 재검 -> dmgen
47-48 2023 객32 ① 임신10주 100g -> 당뇨병 -> dmcls (first trimester)
48 2022-1 객11 ⑤ 한국역학 -> later? (조절률/인슐린사용/OECD)
48 2022-1 객12 ④ T2 설명 -> dmcls
48 2022-1 객13 ② 혈당 공복/식후 -> later (진단및증상/병인)
49 2022-1 객14 ② 망막병증 기준 -> later (진단)
49-50 2022-2 객1 ⑤ IGT 용어 -> dmgen
50 2022-2 객2 ⑤ 증상+FPG210 -> (옛답) 추가검사X -> dmgen ; compare 2021-2 객2 ④
50 2022-2 객3 ② GDM 25주 50g150 100g -> dmcls
51 2022-2 객4 ③ 지연약 아닌것 DPP4 -> later
51-52 2021-1 객7 ② T2 -> dmcls
52-53 2021-1 객8 ② 한국역학 -> later
53 2021-1 객9 ① HbA1c -> later
53-54 2021-1 객10 ⑤ OGTT 준수사항 -> later
54 2021-2 객1 ④ 분만후 HbA1c재검 -> dmgen
54-55 2021-2 객2 ④ FPG143 증상 -> FPG 재검 -> dmgen
55 2021-2 객3 ⑤ IFG+IGT -> dmgen
55-56 2021-2 객4 ① 임신10주 요당 -> 당뇨병 -> dmcls
56 2020-1 객7 ② 26주 50g145 -> 100g -> dmcls
56-57 2020-1 객8 ④ IGT 용어 -> dmgen
57 2020-1 객9 ① HbA1c 불편 (학습지 note 답지 2 오류) -> later
57 2020-1 객10 ③ 고위험군 아닌것 HbA1c6.5 -> dmgen
57 2020-2 객1 ① FPG127 HbA1c6.1 -> FPG 재검 -> dmgen
58 2020-2 객2 ⑤ 증상 random210 -> 경구혈당강하제 -> dmgen? 
58 2020-2 객3 ③ 지연 SGLT2 -> later
58 2020-2 객4 ② GDM? -> dmcls
58 2020-2 객2 ⑤ (p.57-58 random 210 증상 → 경구혈당강하제) -> dmgen
58-59 2020-2 객4 ② 임신10주 75g 95/170/155 → 내당능장애(workbook ans ②) -> dmcls
59 2019 객1 ② T1 GAD+ C-pep 낮음 -> dmcls
59 2019 객2 ⑤ IFG+IGT 106/141 -> dmgen
59-60 2019 객3 ④ random210 증상 추가검사 필요없음 -> dmgen
60 2019 객4 ② 18세 다뇨 FPG140 당뇨병 -> dmgen
60 2019 객6 ④ GDM 100g 105/170/155/130 -> dmcls
61 2019 객7 ① 분만후 FPG128 HbA1c6.3 → FPG 재검 -> dmgen
61 2019 객8 ① 임신10주 요당 당뇨병 -> dmcls
61-62 2018 객3 ② T1 GAD -> dmcls
62 2018 객6 ③ HbA1c 철분결핍 -> later
62-63 2018 객9 ⑤ IFG+IGT 106/190 -> dmgen
63 2017 객42 ③ T2 관련 소견 하시모토 -> dmcls
63-64 2017 객48 ①② HbA1c/IFG/IGT -> dmgen (복수)
64 2017 객49 ② amylin 비율 -> dmgen? (p.19 IAPP; p.20 first phase) partial
64 2017 객50 ④ ... (cont)
64-65 2017 객50 ④ T2 위험인자 아닌 것 C-peptide -> dmcls (p.10 위험인자 표)
64-65 2017 객51 ① GDM 26주 100g 90/170/150/141 경과관찰 -> dmcls (p.9 2단계 기준 95/180/155/140 → 3h 141≥140 하나만 → 정상 ①)
65 2017 객52 ③ 지연 DPP4 -> later
65-66 2017 객53 ②(②③) 위험인자 수 -> dmcls p.10  (answer [2,3])
66 2017 객54 ③ FPG124 HbA1c6.6 → HbA1c재검 -> dmgen
66 2017 객55 ② 확진 DKA (ans ②) -> dmgen? DKA not today; ①HbA1c6.5 one test... -> dmgen read
67 2016 객9 ② same as 2017객55 -> group
67 2016 객41-1 ② OGTT 가장 조기 -> later(진단 tool)
68 2016 객41-2 ④ casual+symptoms 가장 심한 -> later
68 2016 주42-1 ③ HbA1c interpersonal variation -> later
68 2016 객42-2 ④ -> later
68-69 2016 객43 ①③ 선별 위험인자 BMI25 -> dmcls p.10/dmgen p.12
69 2016 객44 ② amylin 1:10 -> dmgen (p.19 IAPP / p.20 first phase) read? group with 2017객49
69-70 2016 객45 ③ T1 저혈당 방어 epinephrine -> later(저혈당)
70 2015 주50 제2형 당뇨병 25주 75g 98/190/220 -> dmcls (subjective)
71 2015 객40 ② 48M FPG130 random180 → 공복혈당재검 -> dmgen  (박태선 출제)
71 2015 객47 ② 인슐린/C-pep first pass 옳지않은 → dmgen p.21 (partial; C-pep not in deck)
72 2015 객48 ④ 2형 가장많은 증상 무증상 -> dmgen p.11
72 2014 객49 ② 인슐린사용 β여량 -> later(관리)
72 2014 객50 ① HbA1c 성질 -> later(진단)
72-73 2014 객51 ③ glucagon suppression -> later(병인/저혈당)
73 2014 객9 ⑤ 인슐린 first pass/portal -> dmgen p.21
74 2014 객10 ② 인슐린저항성 임상양상 아닌것 alopecia -> dmcls p.10 위험인자(PCOS/흑색극세포증) / p.14 4-2
74 2014 객11 ⑤ I/G ratio -> later
75 2014 객12 ④ amylin1:1/first phase -> later(병인 및 경과) disputed (amylin 1:100; p.20 first phase earliest)
75 2014 객15 ② FPG130 A1c5.6 → FPG재검 -> dmgen
76 2014 객16 ② GDM 26주 50g 175 → 100g -> dmcls
76 2014 객33 ⑤ [33-34] 46M FPG118 A1c5.9 ... (continue)
76-77 2013 객33 ⑤ IGT 용어(=obes-glyc y_obes_later) -> dmgen
77-78 2013 객34 (정답미상) 대사증후군 진단명 -> oos/obes (skip, read)
78 2013 객36 ④ 인슐린 구성 (proinsulin) -> dmgen p.20-21
78-79 2013 객37 ⑤ incretin glucose independent -> dmgen p.18 ✓
79 2013 객38 ⑤ T2 상대적고인슐린혈증 틀림 -> dmcls p.18-19
79 2013 객40 ③ HbA1c -> later
79-80 2013 객41 ② glucagon -> later
80 2012 객17 ③ 간 인슐린 허용인자 -> dmgen p.21 (근거약함)
80-81 2012 객18 ④ proinsulin 상승 (T2/인슐린저항성) -> dmcls p.18
81 2012 객22 ① adiponectin -> later(병인)
82 2012 객24 ④ 인슐린구성 (=2013객36) -> dmgen
82-83 2012 객37 ① T1 해당 (6지) -> dmcls
83 2012 객38 ①②④ T2 해당 3개 -> dmcls (⑤ 해설 이상)
83-84 2012 객39 ③⑤ 바르게 연결 2개 (LADA/ketosis-prone) -> dmcls p.14 (⑤ 불확실, ⑥ 미복원)
84-85 2012 객40 ③④ 진단명 2개 (FPG108 A1c6.4 2h138) -> dmgen
85 2012 주44 임신성당뇨 (24주 75g 105/230/223) -> dmcls 주관식
85-86 2011 객44 ① 객45 ③ 객46 ② 객47 ③ 검사 성질 -> later(진단)
86-87 2011 객48 ③ FPG130→120 → OGTT -> later(진단 OGTT 적응증)
87 2011 객49 ③ HbA1c -> later
87-88 2011 객50 ① adiponectin -> later
88 2011 객51 ⑤ T2 부적합 (관상동맥등가/무증상/유전/HDL/진행원인) -> dmcls ✓
88-89 2011 객52 정답없음 진단기준 근거 -> read(정답미상, later 진단)
89 2011 객53 ⑤ T1 항체 역가 -> later(병인)
89 2011 객54 ② adiponectin 체중감량 -> later/obes
89 2011 객55 ④ OGTT 방법 -> later
90 객4 ③ (연도·문항 없음, 박태선 인슐린 역사 해설만) -> skip (문제 본문 없음)
91 = '박지현 교수님' 구분 페이지 -> 92~ 확인 필요
== 38-39 역사: y_hist에 2022 객4 Insulin 포함 (90쪽 상자도) -> 중복이라 제외
== 7-37 총론: y_gen(73문항)이 담당, 7-13쪽 직접 읽음(당뇨 문항 없음), 14-37 미독
== 469-488 비만: y_mets 2013객37 incretin(483-484), 2012객23 incretin(486), 2013객34 metsyn, 2011객54 adiponectin 이미 있음 -> 중복 제외
   y_obes_later: obes-gdm 2018객1(475-476), obes-glyc 2013객33(482) -> 내 모듈로 (YMODS 아님이라 중복 아님)
== 140-165 관리
141 2025-1 객8 ③ LADA (49F C-pep0.1 GAD+) -> dmcls ✓
141 2025-2 객35 ② CGM 목표 -> later
141-142 2025-2 객36 ① monitoring -> later
142 2025-2 객37 ① TZD HF -> later ; 객38 ③ voglibose -> later
143 2023 객11 ④ GLP-1RA -> later
143-144 2023 객14 ④ DM 분류 (LADA 10년이상 X) -> dmcls ✓
144 2023 객15 ③ CGM -> later ; 객16 ③ TZD -> later
145 2022 객9 ④ BP 130/80 -> later ; 객10 ⑤ CGM lag -> later ; 146 2022 객11 ① degludec -> later
146-147 2022 객12 ④ 관리권고 -> later ; 147-148 2022 객13 ① insulin CHF -> later
148 2021 객9 ⑤ LADA (49F Hashimoto GAD+ C-pep1.9) -> dmcls ✓
148-149 2021 객10 ② CGM 모세혈관 -> later ; 149-150 2021 객11 ③ degludec -> later ; 150 2021 객12 ② -> later ; 151 2021 객13 ① -> later
151-152 2020 객9 ② -> later
152-153 2020 객10 ⑤ islet Ab (T1/T2 감별) ③선지 미복원 -> dmcls ✓
153 2020 객11 ② ; 153-154 객12 ① ; 154 객13 ④ SGLT2 DKA -> later
154 2019 객13 ④ LADA 50세이상 X -> dmcls ✓
154-155 2019 객14 ③ ; 155 객15 ⑤ ; 155-156 객16 ⑤ -> later
156 2018 객21 ② ; 객22 ① ; 157 객23 ② ; 객24 ⑤ -> later
157 객42 ③ (박태선) 분류 -> 계속
157-158 2017 객42 ③ (=63쪽 동일문항, 사본) -> dmcls 한 장
158 2017 객43 ③ ; 객34(2015) ④ -> later
159 2013 객44 ?,⑥ 연결 2개 (C-pep/PCOS/ketosis-prone/LADA/GI) ⑤선지 일부 미복원 -> dmcls, 정답 [] 논란
159 2013 객45 ②⑤ ; 160 2013 객50 ③ ; 주60 detemir ; 160-161 2012 객41 ②④⑥ ; 161 2012 객42 ③⑤ ; 162 주43 metformin, 객56 ⑤, 객57 ④ -> later
```

## 추가 스캔 (목차 밖)
학습지 쪽 범위를 처음부터 끝까지 읽음: 7–37(소개·총론), 166–179(저혈당), 395–415(급성 합병증), 416–437(만성 합병증), 531–547(CAH), 548–578(신생아 유전대사), 610–645(병리).
- 추가 1문항: 2025 객24(병리, 김경민, 612쪽) → y_dmcls `dmcls-t1`, 답 ②(자가면역 β-cell 파괴).
- 넣지 않음: 병리 단원의 DM 합병증 문항(혈관·미세혈관병증 등 → 합병증 수업), 총론의 인슐린 autocrine/somatostatin paracrine(호르몬 총론), 548–578 당원병·신생아 선별(IEM), CAH.

## 12/19 재점검 (1차 시험 12/21 범위 – 12/11–12/18 강의록·STT 전체 대조)

기준: 정답 근거가 이미 한 수업(12/11–12/18 강의록·STT 어디든)에 있으면 1차. 교수님이 2차로 미룬 내용은 1차에 넣지 않음 – 진흥용 STT 12/18 4교시 약 04:08 「진단은 이번 1차 시험 끝나고 2차 시험 때」, 약 12:47 임신당뇨 수치 「1차 시험 몰라도 되고 2차」, 약 14:45–15:41 「앞에 진단 잊어버리세요, 다음 주에 다시」, 약 03:14 「역학은 알 필요 없고 참고로」, 약 22:23 「Stage 1, 2, 3는 몰라도 좋은데」. 검색: corpus/lec 57개 파일 grep(영어·한글 음차) + 쪽 이미지(박지현 28번 p.8·19–21, 진흥용 29번 p.6–11·17–18).

### 1) 앱에 없던 17문항(학습지 원문 72–89·64–65쪽 다시 읽음)

| 연도·번호 | 학습지 쪽 | 내용 | 판정 | 근거(찾은 것/못 찾은 것) |
|---|---|---|---|---|
| 2017 객52 | 65 | 2형 지연 약 아닌 것(DPP-IV) | 2차(관리) | 이경애 비만 강의록 p.36 「Metformin for selected individuals at high risk」만, orlistat·TZD·α-GI·DPP-4의 예방 효과는 어느 수업에도 없음 |
| 2014 객49 | 72 | β세포 여량에 나쁜 것(인슐린 사용) | 2차(관리) | 「여량」·β-cell rest 관련 내용 0건. (학습지 헤더 정답 ③ vs 해설은 ② 인슐린 – 옮길 때 확인 필요) |
| 2014 객50 | 72 | HbA1c 성질(생화학적 안정성) | 2차(진단) | HbA1c는 「평균 2–3개월 혈당」(진흥용 STT 약 13:46 – 진단 부분, 「잊어버리세요」)·「6.5% 이상 진단」(박지현 STT 약 34:08)뿐, 안정성·편리성·개체간 차이 0건 |
| 2014 객51 | 72–73 | 당뇨병 글루카곤·인슐린(외부 인슐린으로 글루카곤 억제 X) | 2차(저혈당·병인) – 부분 근거 | 진흥용 12/11 강의록 「02」 p.11 「인슐린은 측분비로 α세포 글루카곤 억제」(전제)만, 정답 문장(외부 인슐린은 글루카곤을 못 누름)은 없음 |
| 2014 객11 | 74–75 | 글루카곤 I/G ratio(항상성 vs 조절) | 2차(저혈당) | I/G ratio 0건, 복원자도 정답 근거 모름 |
| **2014 객12** | **75** | **인슐린·amylin 1:1 / 2형 first phase** | **1차 → y_dmgen dmgen-amylin 추가, 채점 제외** | 박지현 28번 p.19 그림(Insulin·C peptide·IAPP 같은 과립에서 분비)·p.20(1차 반응 손상이 가장 초기 이상)·p.21(50% first pass), 진흥용 STT 4교시 약 16:41·24:16(저항성 → β세포 고갈). 학습지 정답 ④ vs ②(같은 계열 100:1) → ansfix [] |
| 2013 객40 | 79 | HbA1c(검사가 불편) | 2차(진단) | 2014 객50과 같음 |
| 2013 객41 | 79–80 | 외부 인슐린으로 글루카곤 억제(틀림) | 2차(저혈당) – 부분 근거 | 2014 객51과 같음 |
| 2011 객44 | 85 | 당뇨 정도와 관련 큰 검사(FPG) | 2차(진단) | 검사 성질 0건 |
| 2011 객45 | 85–86 | 경증 진단에 유용(OGTT) | 2차(진단) | 박지현 p.9는 OGTT가 「임신·낭성섬유증 외 일상적 권고 아님」뿐 |
| 2011 객46 | 86 | 생화학적 안정성(HbA1c) | 2차(진단) | 0건 |
| 2011 객47 | 86 | 특이도 가장 낮음(OGTT) | 2차(진단) | 0건 |
| 2011 객48 | 86–87 | FPG 130→120 다음(OGTT) | 2차(진단) | OGTT 적응증 0건(학습목표 8번 제목만) |
| 2011 객49 | 87 | HbA1c(검사 불편) | 2차(진단) | 2014 객50과 같음 |
| 2011 객52 | 88–89 | 진단 기준 근거(망막병증, 정답 미상) | 2차(진단) | 망막병증·retinopathy 당뇨 맥락 0건 |
| 2011 객53 | 89 | 1형 ICA 역가 | 2차(병인 12/22) | 진흥용 STT 약 22:23–23:23 「GAD·인슐린 항체 양성」, p.17 그림(면역 이상이 당뇨 전 시작)뿐, 역가 감소는 없음 |
| 2011 객55 | 89 | OGTT 방법(3일 150 g) | 2차(진단) | 박지현 p.9 「75 g anhydrous glucose」·p.8 「8시간 금식」뿐, 탄수화물 섭취 조건 0건 |

### 2) 보관(_later) 21 + 비만 3 + 선천대사 1

| 문항 | 보관 파일 | 판정 | 근거 |
|---|---|---|---|
| 2025 객31(2차) 1형 CD4/CD8·HLA | y_dmgen_later | 2차(병인) | 박지현 p.15 HLA 위험만, CD8 주역 0건 |
| 2025 객32(2차) teplizumab | y_dmgen_later | 2차 | 0건 + 진흥용 STT 약 22:23 Stage 1–3 「몰라도 좋은데」 |
| 2023 객26 조절률 30% | y_dmgen_later | 범위 외(수업에 없음) | 진흥용 p.6 Fact Sheet는 유병률 추이만, STT 약 03:14 역학 「참고로」 |
| 2023 객29 지연 약(orlistat) | y_dmgen_later | 2차(관리) | orlistat는 비만 약(12/17 2교시 STT 약 02:52)으로만 |
| 2022 객11(1차) 국내 역학 | y_dmgen_later | 범위 외 | 정답(조절률 40% 이상 X) 근거 0건 |
| 2022 객4(2차) 지연 약 아님(DPP-4) | y_dmgen_later | 2차(관리) | 2017 객52와 같음 |
| 2021 객8(1차) 국내 역학(인슐린 사용자 감소) | y_dmgen_later | 범위 외 | 0건 |
| 2020 객3(2차) 지연 약 아님(SGLT2) | y_dmgen_later | 2차(관리) | 0건 |
| **2017 객49 amylin 10:1** | y_dmgen_later → **y_dmgen** | **1차(옮김)** | 선지 ①③⑤ = 박지현 p.19–21, 정답 ② 비율(100:1)만 학습지 |
| **2016 객44 amylin 1:10** | y_dmgen_later → **y_dmgen** | **1차(옮김)** | 2017 객49와 같은 문제 |
| 2016 객45 1형 저혈당 방어 epinephrine | y_dmgen_later | 2차(저혈당 12/23) | 박지현 12/11 p.18·진흥용 p.8 「glucagon·epinephrine 빠른 방어」뿐, 1형에서 글루카곤 반응 소실은 없음 |
| 2022 객13(1차) 혈당 설명(식후 2시간 기준) | y_dmcls_later | 2차(진단) | 진흥용 STT 약 25:55 「식후가 먼저 오름」(③)만, 정답 ②(식사 시작부터) 0건 |
| 2022 객14(1차) 진단 근거 망막병증 | y_dmcls_later | 2차(진단) | 0건 |
| 2021 객9(1차) HbA1c 편리 | y_dmcls_later | 2차(진단) | 0건 |
| 2021 객10(1차) OGTT 준수사항 | y_dmcls_later | 2차(진단) | 2011 객55와 같음 |
| 2020 객9(1차) HbA1c(답지 다툼) | y_dmcls_later | 2차(진단) | 0건 |
| 2018 객6 HbA1c 철결핍 | y_dmcls_later | 2차(진단) | 0건 |
| 2016 객41-1·41-2·주42-1·42-2 진단 tool | y_dmcls_later | 2차(진단) | 검사 성질 0건, 진흥용 「진단은 2차」 |
| 2022 객7 기초대사량 | y_obes_later | 범위 외 | 12/17 2교시 STT 약 24:18 「체중이 빠지면 기초대사량 떨어짐」·12/11 진흥용 p.8 「갑상선 호르몬 기초대사량 25%」뿐, 정답 근거 0건 |
| 2018 객1 임신성 당뇨 | y_obes_later | 1차 – 이미 y_dmcls(dmcls-gdm 2018) | 중복이라 옮기지 않음 |
| 2013 객33 IFG·IGT 용어 | y_obes_later | 1차 – 이미 y_dmgen(dmgen-pre 2013) | 중복이라 옮기지 않음 |
| 2023 객21 요소회로 치료 | y_iem_later | 범위 외 | phenylbutyrate·benzoate 0건(김진규 강의록 25·STT는 암모니아·저단백·투석) |

※ 이미 앱 1차 구역에 있는 임신당뇨병 24–28주 수치 카드(dmcls-gdm 2025 객7·2022 객3·2020 객7·2019 객6·2018 객1·2017 객51·2015 주50·2014 객16·2012 주44)는 진흥용 STT 약 12:47 「이 수치는 1차 시험 몰라도 되고 2차」에 걸림 – ex2_dmcls.py(내 담당 아님)로 2차 표시할지 메인 판단 필요. 임신 첫 방문(10주) 당뇨병 = 기존 당뇨병(dmcls-early)은 박지현 p.10·진흥용 STT 약 19:31 분류 내용이라 1차.

### 3) 선지 태그 재검(yx_dmgen·yx_dmcls 의 w·k → c)

| 카드·선지 | 이전 | 새 | 근거 |
|---|---|---|---|
| 공용 _ADHx(dmgen-dx 2023 객28·2022 객2·2021 객2·2019 객3) 항이뇨호르몬 검사 | k | c | 진흥용 「09. 뇌하수체 후엽」 p.9(당뇨병 없을 때 DI 검사·소변 삼투압 >300 solute diuresis), STT 12/14 5교시 약 11:46 |
| dmgen-dx 2019 객4 ① 야뇨증 ③ 원발성 다음증 ④ 중추 ⑤ 콩팥 요붕증 | k | c | 같은 강의록 p.7·p.9 |
| _CPx 내인성·외인성 감별 C-peptide | w | c | 박지현 28번 p.19 그림(Insulin·C peptide·IAPP 함께 분비) |
| _ABx C-peptide는 인슐린 구성 아님 | w | c | p.19 그림, STT 3교시 약 47:58(pro형 번역·가공) |
| _INSB C-peptide 여량 | w | w(유지, p.19 덧붙임) | 간 제거 차이는 수업에 없음 |
| _IRD Increased risk of diabetes | c | **w** | p.8 쪽 이미지에 「increased risk」 없음(이전 근거 오기) |
| dmgen-dx 2017 객48 ② | c | c(근거 고침) | p.8 「increased risk」 → p.8 Prediabetes·p.9★ spectrum·진흥용 STT 약 14:45 |
| dmgen-screen 2015 객48 ⑤ 저혈당 | k | c | 박지현 STT 약 49:51, 이경애 12/17 2교시 STT 약 02:01–02:52 |
| dmgen-screen 2017 객50 ④ C-펩티드 | w | c | 위험인자 목록 p.12(총론)·p.10(분류)에 없음 |
| _DKA ⑤ 식후 2시간 220 | w | c | 박지현 p.8 2-h PG·p.9★ 75 g |
| dmgen-amylin 3장(새) | – | ①③⑤ c / ②④ w | p.19–21 |
| _K ⑤ 인슐린 조기 치료로 β세포 파괴 막음(dmcls-t1·t2 2012) | w | c | 진흥용 STT 약 22:23·27:45, 29번 p.17·p.20 |
| dmcls-t2 2013 객38 ① 비정상 지방 대사 | w | c | 이상지질혈증 강의록 p.22 「Obesity and type 2 DM ↑TG ↓HDL」, 12/18 1교시 STT 약 39:42–40:40 |
| dmcls-t2 2011 객51 ④ 낮은 HDL | w | c | 같음 |
| dmcls-t2 2021 객7 ④ 높은 LDL | w | c | 같음(p.22는 TG↑·HDL↓만) |
| dmcls-t2 2022 객12 ⑤ 초기 저항성 증가가 원인 | w | c | 진흥용 STT 약 16:41·24:16, 29번 p.18★ |
| dmcls-t2 2017 객42 ③ 하시모토 가족력(정답) | w | c | 김민선 12/15 2교시 강의록 p.27(p.11) 하시모토 고위험군 「1형 당뇨병」, STT 약 29:46 |
| dmcls-lada 2023 객14 ① 1형–자가면역 갑상선 | w | c | 같음 |
| dmcls-ir 2014 객10 ④ 흑색극세포증 | k | c | 29번 p.10 표 1-2.1·28번 p.13 |
| dmcls-t1 2025 객24 ③ 글루카곤 과다 | w | c | 진흥용 12/11 「02」 p.11(측분비) |
| dmcls-t1 2025 객24 ④ α-cell | k | c | 진흥용 STT 4교시 약 15:41, 「02」 p.11 |
| dmcls-t1 2025 객24 ⑤ GLUT-4 | w | c | 박지현 p.21 |

다시 찾아도 근거 없음(w·k 유지): amylin 침착·proinsulin 상승, A·B 사슬, 간 인슐린 허용/결정인자, increased glycated hemoglobin·nondiabetic hyperglycemia 용어, 진단 기준 근거(망막병증), LADA 세부(나이·비만·5년), ketosis-prone 2형, 신성 당뇨, 인슐린자가면역증후군, 여드름·다모증·탈모, 허약감, 스트레스성 고혈당, 2형 진단 연령 하강, 학습지 이의제기 처리 선지. 수업이 학습지 판단과 반대인 것: 2014 객12만(위 ansfix). 2019 객13 LADA 「50세 이상 X」는 29번 p.17 메모 「40대 50대 오기도 해」(1형 늦은 발병)와 결이 다르나 LADA 자체 언급은 아니라 정답 유지.
