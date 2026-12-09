# WPW+AF 등 빈맥 심전도 모식도(교수님 슬라이드 아님 – 직접 그린 그림)
import math, random
W, H, PX = 900, 120, 150.0   # 6초, 150px/초
def g(u, mu, s): return math.exp(-((u-mu)/s)**2/2)
def beat(u, d, A, tneg, qw=10):
    y = 0
    if 0 <= u < d: y += A*0.35*(u/d)                     # 델타파(비스듬한 시작)
    v = u - d
    if 0 <= v < qw*0.4: y += A*0.35*(1-v/(qw*0.4)) * (d > 0) + A*(v/(qw*0.4))
    elif qw*0.4 <= v < qw: y += A*(1-(v-qw*0.4)/(qw*0.6))*1.2 - 0.2*A*((v-qw*0.4)/(qw*0.6))
    elif qw <= v < qw+5: y += -0.2*A*(1-(v-qw)/5)
    y += (-0.28 if tneg else 0.25)*A*g(u, d+qw+34, 11)    # T파
    return y
def strip(onsets, fib=False, pw=False, seed=1):
    r = random.Random(seed); ph = [r.uniform(0, 6) for _ in range(4)]
    pts = []
    for x in range(W):
        y = 0
        if fib: y += 2.2*sum(math.sin(x*f+p) for f, p in zip((0.31, 0.47, 0.73, 0.19), ph))/2
        for (t, d, A, tneg, qw) in onsets:
            u = x - t
            if -40 < u < 120: y += beat(u, d, A, tneg, qw)
            if pw: y += 6*g(u, -12, 4)                       # 짧은 PR의 P파
        pts.append((x, 70 - y))
    return 'M' + ' L'.join(f'{x},{y:.1f}' for x, y in pts)
def mk_wpw_af():
    r = random.Random(7); t = 20; out = []
    while t < W-60:
        d = r.choice([0, 12, 18, 24, 24, 20, 28])          # 부전도로 vs AV결절 경유 정도가 박자마다 다름
        out.append((t, d, 42 + r.uniform(-10, 10), d > 0, 16 if d else 9)); t += r.uniform(44, 78)  # RR 0.24–0.47초
    return strip(out, fib=True, seed=3)
def mk_af():
    r = random.Random(5); t = 20; out = []
    while t < W-60: out.append((t, 0, 40, False, 9)); t += r.uniform(55, 120)
    return strip(out, fib=True, seed=4)
def mk_svt():
    return strip([(t, 0, 40, False, 9) for t in range(20, W-60, 56)])
def mk_vt():
    return strip([(t, 0, 46, True, 26) for t in range(20, W-60, 64)])
def mk_vf():
    r = random.Random(9); ph = [r.uniform(0, 6) for _ in range(5)]
    pts = [(x, 70 - (14*math.sin(x*0.21+ph[0]) + 9*math.sin(x*0.13+ph[1]) + 6*math.sin(x*0.37+ph[2]))*(0.7+0.3*math.sin(x*0.011+ph[3]))) for x in range(W)]
    return 'M' + ' L'.join(f'{x},{y:.1f}' for x, y in pts)
def mk_sinus_wpw():
    return strip([(t, 24, 42, True, 12) for t in range(40, W-60, 150)], pw=True)
grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" class="g{1 if x%30==0 else 0}"/>' for x in range(0, W+1, 6)) + \
       ''.join(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" class="g{1 if y%30==0 else 0}"/>' for y in range(0, H+1, 6))
def svg(path, ann=''): return f'<svg viewBox="0 0 {W} {H}" preserveAspectRatio="none">{grid}<path d="{path}" class="ecg"/>{ann}</svg>'
# WPW+AF에 화살표 표시
ann = ('<text x="120" y="16" class="ann">← RR 간격 제각각</text>'
       '<text x="560" y="16" class="ann">QRS 폭·모양이 박자마다 다름</text>')
S = [
 ('①', '정상 리듬 + WPW (평소 심전도)', mk_sinus_wpw(), '',
  'P파 바로 뒤에 QRS가 붙어 있어 <b>PR이 짧고</b>, QRS 시작이 비스듬히 올라가는 <b>델타파</b> 때문에 QRS가 넓어 보여. 이게 「부전도로(Kent bundle)가 있다」는 표시야.'),
 ('②', '⭐ WPW + 심방세동 (pre-excited AF) – 80세 증례 모양', mk_wpw_af(), ann,
  '<b>넓고 · 불규칙하고 · 매우 빠름(200 넘는 곳도)</b>. 심방세동 신호가 부전도로로 그대로 내려와서 박자마다 델타파 정도가 달라 → <b>QRS 폭·모양이 박자마다 다름</b>(교수님 「여기하고 여기하고 여기하고 다르잖아」). 그래도 VF처럼 엉망은 아니고 QRS 하나하나가 구분돼.'),
 ('③', '그냥 심방세동 (narrow irregular)', mk_af(), '',
  '불규칙한 건 ②랑 같지만 <b>QRS가 좁고 모양이 다 같음</b>. 기저선이 지글지글(f파). → rate control(β차단제·CCB).'),
 ('④', 'SVT (narrow regular) – 55세 증례', mk_svt(), '', '좁고 · 규칙적 → 미주신경 자극 → adenosine 6 → 12 mg.'),
 ('⑤', 'VT (wide regular) – 72세 증례', mk_vt(), '', '넓고 · <b>규칙적</b> · 모양이 다 같음 → 안정: amiodarone 150 mg / 불안정(흉통 등): synchronized cardioversion 100 J.'),
 ('⑥', 'VF (wide irregular, 맥박 없음)', mk_vf(), '', 'QRS를 하나하나 구분할 수 없는 엉망 파형 → 제세동(unsynchronized).'),
]
rows = ''.join(f'<section class="{"star" if n=="②" else ""}"><h2>{n} {t}</h2>{svg(p,a)}<p>{d}</p></section>' for n, t, p, a, d in S)
html = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>WPW AF 심전도</title>
<style>
:root{{--bg:#fff;--fg:#1d1d1f;--muted:#6b6b70;--g0:#f6d4d4;--g1:#e9a3a3;--ecg:#111;--card:#fafafa;--star:#fff4d6;--acc:#c2410c}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#151517;--fg:#ececee;--muted:#a1a1a6;--g0:#3a2426;--g1:#5c3337;--ecg:#f2f2f2;--card:#1d1d20;--star:#3a3017;--acc:#fb923c}}}}
:root[data-theme="dark"]{{--bg:#151517;--fg:#ececee;--muted:#a1a1a6;--g0:#3a2426;--g1:#5c3337;--ecg:#f2f2f2;--card:#1d1d20;--star:#3a3017;--acc:#fb923c}}
body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.6 -apple-system,"Apple SD Gothic Neo","Noto Sans KR",sans-serif}}
main{{max-width:960px;margin:0 auto;padding:16px}}
h1{{font-size:20px;margin:4px 0}} .note{{color:var(--muted);font-size:13px}}
section{{background:var(--card);border-radius:10px;padding:10px 12px;margin:12px 0}} section.star{{background:var(--star)}}
h2{{font-size:16px;margin:0 0 6px}} svg{{width:100%;height:110px;display:block}}
.g0{{stroke:var(--g0);stroke-width:.5}} .g1{{stroke:var(--g1);stroke-width:1}}
.ecg{{fill:none;stroke:var(--ecg);stroke-width:1.6;stroke-linejoin:round}} .ann{{fill:var(--acc);font-size:13px;font-weight:700}}
p{{margin:6px 0 0}} .box{{border:2px solid var(--acc);border-radius:10px;padding:10px 12px;margin-top:14px}}
</style></head><body><main>
<h1>WPW + 심방세동 심전도 – 한눈에 비교</h1>
<div class="note">⚠️ 교수님 슬라이드 원본이 아니라 같은 특징으로 직접 그린 모식도(6초, 칸 = 0.2초 큰칸). 교수님 설명: STT 11/24 약 56:33·01:05:29.</div>
{rows}
<div class="box"><b>시험 뜨면 이렇게</b><br>
넓은데(QRS ≥ 3칸) + 불규칙 + QRS 모양이 박자마다 다름 + (델타파·짧은 PR 언급) → <b>WPW + AF</b><br>
→ 안정: <b>procainamide만</b> (amiodarone은 문제는 없지만 요즘 권장 안 함)<br>
→ 불안정: synchronized cardioversion<br>
→ <b>절대 금지: adenosine · CCB(diltiazem·verapamil) · β차단제 · digoxin</b> – AV 결절만 막으면 부전도로로 더 많이 내려가 <b>VF</b> (교수님 「기존에 썼던 약들을 쓰면 VF가 생깁니다. 절대 써서는 안 돼요」)</div>
</main></body></html>'''
open('WPW_AF_심전도.html', 'w').write(html)
