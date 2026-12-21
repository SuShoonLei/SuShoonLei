"""Regenerates the animated 3D SVGs: python make_art.py"""
from math import sin, cos, pi, sqrt
N = 48  # animation frames
COL = ["#f9a8d4", "#c084fc", "#818cf8", "#67e8f9", "#86efac", "#fde68a"]

def anim(attr, vals, dur):
    return f'<animate attributeName="{attr}" values="{";".join(vals)}" dur="{dur}s" repeatCount="indefinite"/>'

def cube(cx, cy, s, dur, color):
    V = [(x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
    E = [(a, b) for a in range(8) for b in range(a+1, 8) if sum(i != j for i, j in zip(V[a], V[b])) == 1]
    frames = []
    for f in range(N+1):
        t = 2*pi*f/N
        P = []
        for x, y, z in V:
            x, z = x*cos(t)+z*sin(t), -x*sin(t)+z*cos(t)
            y, z = y*cos(.5)-z*sin(.5), y*sin(.5)+z*cos(.5)
            k = s*4/(4+z)  # perspective
            P.append((cx+x*k, cy+y*k))
        frames.append("".join(f"M{P[a][0]:.1f},{P[a][1]:.1f}L{P[b][0]:.1f},{P[b][1]:.1f}" for a, b in E))
    return f'<path d="{frames[0]}" fill="none" stroke="{color}" stroke-width="2.5" stroke-linecap="round">{anim("d", frames, dur)}</path>'

def svg(h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {h}" width="800"><rect width="800" height="{h}" rx="20" fill="#1a1035"/>{body}</svg>'

# Header: a 3D floor rushing toward you, two spinning cubes
b = "".join(f'<line x1="{400+i*24}" y1="180" x2="{400+i*130}" y2="300" stroke="#c084fc" opacity=".45"/>' for i in range(-9, 10))
for n in range(8):
    ys = [f"{180+120*(((n+f/12)/8)**2):.1f}" for f in range(13)]
    b += f'<line x1="0" x2="800" y1="{ys[0]}" y2="{ys[0]}" stroke="#f9a8d4" opacity=".55">{anim("y1", ys, 1.5)}{anim("y2", ys, 1.5)}</line>'
for d in range(6, 0, -1):  # stacked copies give the name depth
    b += f'<text x="{400+d}" y="{98+d}" class="n" fill="#6d28d9">Hi, I’m Su!</text>'
b += '<text x="400" y="98" class="n" fill="#fff0f8">Hi, I’m Su!</text>'
b += '<text x="400" y="140" class="t" fill="#67e8f9">Computer science, games and things made by hand</text>'
b += '<text x="400" y="164" class="t" fill="#f9a8d4">SUNY Oswego, class of December 2026 🎓</text>'
b += cube(100, 92, 36, 8, "#67e8f9") + cube(700, 92, 36, 11, "#f9a8d4")
css = '<style>.n{font:bold 54px Georgia,serif;text-anchor:middle}.t{font:16px Arial,sans-serif;text-anchor:middle}</style>'
open("assets/header.svg", "w").write(svg(300, css+b))

# Skill planet: names orbiting on a sphere
S = "Python Java C JavaScript React HTML CSS Node.js Clojure MySQL Unity libGDX Git Linux GitHub_Actions AI/ML Cybersecurity Resin Candles Cooking".split()
b = ""
for i, name in enumerate(S):
    y = 1 - 2*(i+.5)/len(S)
    r, a = sqrt(1-y*y), i*pi*(3-sqrt(5))
    xs, sizes, ops = [], [], []
    for f in range(N+1):
        t = a + 2*pi*f/N
        x, z = r*cos(t), r*sin(t)
        xs.append(f"{400+x*270:.1f}"); sizes.append(f"{18+8*z:.1f}"); ops.append(f"{.65+.35*z:.2f}")
    b += (f'<text x="{xs[0]}" y="{210+y*170:.0f}" font-size="{sizes[0]}" opacity="{ops[0]}" fill="{COL[i%6]}" font-family="Arial" font-weight="bold" text-anchor="middle">'
          f'{name.replace("_", " ")}{anim("x", xs, 18)}{anim("font-size", sizes, 18)}{anim("opacity", ops, 18)}</text>')
open("assets/skills.svg", "w").write(svg(420, b))
