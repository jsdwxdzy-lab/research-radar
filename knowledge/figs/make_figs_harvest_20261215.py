"""Emit schematic SVGs for theory-harvest 2026-12-15 (stdlib only).

Writes:
  ising-lattice.svg
  ligand-field-octahedral.svg
  occupancy-vs-cell-pxrd.svg

Run: python3 knowledge/figs/make_figs_harvest_20261215.py
"""
from __future__ import annotations

import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent


def write(name: str, body: str) -> None:
    (OUT / f"{name}.svg").write_text(body, encoding="utf-8")


def fig_ising() -> None:
    rng = random.Random(0)
    spins = [[rng.choice([-1, 1]) for _ in range(6)] for _ in range(6)]
    for i in range(1, 4):
        for j in range(1, 4):
            spins[i][j] = 1
    for i in range(3, 5):
        for j in range(3, 5):
            spins[i][j] = -1
    ox, oy, s = 40, 40, 42
    parts = []
    for i in range(6):
        for j in range(6):
            if j + 1 < 6:
                parts.append(
                    f'<line x1="{ox+j*s}" y1="{oy+i*s}" x2="{ox+(j+1)*s}" y2="{oy+i*s}" stroke="#868e96" stroke-width="1"/>'
                )
            if i + 1 < 6:
                parts.append(
                    f'<line x1="{ox+j*s}" y1="{oy+i*s}" x2="{ox+j*s}" y2="{oy+(i+1)*s}" stroke="#868e96" stroke-width="1"/>'
                )
    for i in range(6):
        for j in range(6):
            c = "#e03131" if spins[i][j] > 0 else "#3b5bdb"
            lab = "+" if spins[i][j] > 0 else "−"
            x, y = ox + j * s, oy + i * s
            parts.append(f'<circle cx="{x}" cy="{y}" r="12" fill="{c}" stroke="#111" stroke-width="0.8"/>')
            parts.append(
                f'<text x="{x}" y="{y+4}" text-anchor="middle" font-size="12" font-family="Arial Unicode MS, sans-serif" fill="#fff" font-weight="700">{lab}</text>'
            )
    right = []
    pairs = [(1, 1, "平行", "−J"), (1, -1, "反平行", "+J"), (-1, -1, "平行", "−J"), (-1, 1, "反平行", "+J")]
    rx0 = 340
    for k, (a, b, lab, e) in enumerate(pairs):
        y = 50 + k * 48
        ca = "#e03131" if a > 0 else "#3b5bdb"
        cb = "#e03131" if b > 0 else "#3b5bdb"
        la = "+" if a > 0 else "−"
        lb = "+" if b > 0 else "−"
        right += [
            f'<circle cx="{rx0}" cy="{y}" r="11" fill="{ca}" stroke="#111" stroke-width="0.8"/>',
            f'<text x="{rx0}" y="{y+4}" text-anchor="middle" font-size="11" font-family="Arial Unicode MS, sans-serif" fill="#fff" font-weight="700">{la}</text>',
            f'<line x1="{rx0+14}" y1="{y}" x2="{rx0+46}" y2="{y}" stroke="#868e96" stroke-width="1.5"/>',
            f'<circle cx="{rx0+60}" cy="{y}" r="11" fill="{cb}" stroke="#111" stroke-width="0.8"/>',
            f'<text x="{rx0+60}" y="{y+4}" text-anchor="middle" font-size="11" font-family="Arial Unicode MS, sans-serif" fill="#fff" font-weight="700">{lb}</text>',
            f'<text x="{rx0+85}" y="{y+4}" font-size="13" font-family="Arial Unicode MS, sans-serif" fill="#111">{lab}: E = {e}</text>',
        ]
    write(
        "ising-lattice",
        f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="620" height="320" viewBox="0 0 620 320">
  <rect width="620" height="320" fill="#fff"/>
  <text x="145" y="22" text-anchor="middle" font-size="14" font-family="Arial Unicode MS, sans-serif" fill="#111">二维伊辛格点（示意）</text>
  <text x="460" y="22" text-anchor="middle" font-size="14" font-family="Arial Unicode MS, sans-serif" fill="#111">一条键的能量（示意）</text>
  {''.join(parts)}
  <text x="145" y="300" text-anchor="middle" font-size="12" font-family="Arial Unicode MS, sans-serif" fill="#868e96">J：近邻耦合</text>
  {''.join(right)}
  <text x="460" y="300" text-anchor="middle" font-size="12" font-family="Arial Unicode MS, sans-serif" fill="#111">E = −J s_i s_j（无外场）</text>
</svg>
''',
    )


def _orb_panel(x0, title, eg_occ, t2_occ, delta_txt, note):
    parts = [f'<text x="{x0+110}" y="24" text-anchor="middle" font-size="13" font-family="Arial Unicode MS, sans-serif">{title}</text>']
    parts += [
        f'<line x1="{x0+10}" y1="120" x2="{x0+70}" y2="120" stroke="#868e96" stroke-width="3"/>',
        f'<text x="{x0+40}" y="108" text-anchor="middle" font-size="11" font-family="Arial Unicode MS, sans-serif" fill="#868e96">自由离子 d</text>',
        f'<line x1="{x0+70}" y1="120" x2="{x0+100}" y2="70" stroke="#868e96" stroke-width="1.2"/>',
        f'<line x1="{x0+70}" y1="120" x2="{x0+100}" y2="180" stroke="#868e96" stroke-width="1.2"/>',
        f'<line x1="{x0+105}" y1="70" x2="{x0+185}" y2="70" stroke="#e8590c" stroke-width="3"/>',
        f'<text x="{x0+195}" y="74" font-size="13" font-family="Arial Unicode MS, sans-serif">e_g</text>',
        f'<line x1="{x0+105}" y1="180" x2="{x0+185}" y2="180" stroke="#3b5bdb" stroke-width="3"/>',
        f'<text x="{x0+195}" y="184" font-size="13" font-family="Arial Unicode MS, sans-serif">t_2g</text>',
        f'<line x1="{x0+130}" y1="70" x2="{x0+130}" y2="180" stroke="#2b8a3e" stroke-width="1.5"/>',
        f'<polygon points="{x0+130},70 {x0+126},78 {x0+134},78" fill="#2b8a3e"/>',
        f'<polygon points="{x0+130},180 {x0+126},172 {x0+134},172" fill="#2b8a3e"/>',
        f'<text x="{x0+138}" y="130" font-size="13" font-family="Arial Unicode MS, sans-serif" fill="#2b8a3e">{delta_txt}</text>',
    ]
    for x, y, up in eg_occ + t2_occ:
        if up:
            parts.append(f'<line x1="{x}" y1="{y+10}" x2="{x}" y2="{y-10}" stroke="#111" stroke-width="1.6" marker-end="url(#arr)"/>')
        else:
            parts.append(f'<line x1="{x}" y1="{y-10}" x2="{x}" y2="{y+10}" stroke="#111" stroke-width="1.6" marker-end="url(#arr)"/>')
    parts.append(f'<text x="{x0+110}" y="230" text-anchor="middle" font-size="11" font-family="Arial Unicode MS, sans-serif" fill="#868e96">{note}</text>')
    return "\n".join(parts)


def fig_ligand() -> None:
    write(
        "ligand-field-octahedral",
        f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="640" height="260" viewBox="0 0 640 260">
  <defs>
    <marker id="arr" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#111"/>
    </marker>
  </defs>
  <rect width="640" height="260" fill="#fff"/>
  {_orb_panel(20, "八面体 · 高自旋 d⁶（示意）", [(140,70,True),(165,70,True)], [(135,180,True),(160,180,True),(185,180,True),(150,180,False)], "Δ_o &lt; P", "优先分占，不先成对")}
  {_orb_panel(340, "八面体 · 低自旋 d⁶（示意）", [], [(455,180,True),(470,180,False),(490,180,True),(505,180,False),(525,180,True),(540,180,False)], "Δ_o &gt; P", "先填满 t_2g")}
</svg>
''',
    )


def fig_occupancy() -> None:
    def gauss(x, mu, h, w=0.45):
        return h * math.exp(-0.5 * ((x - mu) / w) ** 2)

    def panel(x0, title, series):
        left, top, bottom = x0 + 35, 45, 210
        width, height = 230, 150
        parts = [f'<text x="{x0+150}" y="28" text-anchor="middle" font-size="13" font-family="Arial Unicode MS, sans-serif">{title}</text>']
        parts += [
            f'<line x1="{left}" y1="{bottom}" x2="{left+width}" y2="{bottom}" stroke="#333" stroke-width="1"/>',
            f'<line x1="{left}" y1="{bottom}" x2="{left}" y2="{top}" stroke="#333" stroke-width="1"/>',
            f'<text x="{left+width/2}" y="235" text-anchor="middle" font-size="12" font-family="Arial Unicode MS, sans-serif">2θ（示意）</text>',
            f'<text x="{x0+12}" y="130" text-anchor="middle" font-size="11" font-family="Arial Unicode MS, sans-serif" transform="rotate(-90 {x0+12} 130)">强度</text>',
        ]
        xs_plot = [i / 50 for i in range(501)]
        for idx, (pos, heights, color, label) in enumerate(series):
            ys = [sum(gauss(t, p, h) for p, h in zip(pos, heights)) for t in xs_plot]
            mx = max(ys) or 1
            X = [left + (t / 10) * width for t in xs_plot]
            Y = [bottom - (v / mx) * height * 0.9 for v in ys]
            pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in zip(X, Y))
            parts.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="1.7"/>')
            parts.append(f'<text x="{left+8}" y="{top+14+idx*16}" font-size="11" font-family="Arial Unicode MS, sans-serif" fill="{color}">{label}</text>')
        return "\n".join(parts)

    pos = [2.0, 4.0, 6.2, 8.0]
    write(
        "occupancy-vs-cell-pxrd",
        f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="640" height="260" viewBox="0 0 640 260">
  <rect width="640" height="260" fill="#fff"/>
  {panel(0, "峰位相同，相对强度变（示意）", [(pos, [1.0,0.55,0.8,0.35], "#3b5bdb", "占位 n=1"), (pos, [1.0,0.25,0.8,0.55], "#e8590c", "部分占位 n&lt;1")])}
  {panel(320, "晶胞变了：峰位移（示意）", [(pos, [1.0,0.55,0.8,0.35], "#3b5bdb", "参考晶胞"), ([p-0.35 for p in pos], [1.0,0.55,0.8,0.35], "#e03131", "晶胞变大")])}
</svg>
''',
    )


if __name__ == "__main__":
    fig_ising()
    fig_ligand()
    fig_occupancy()
    print("wrote three SVGs")
