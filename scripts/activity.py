"""Draws the real public contribution calendar as a disco floor. Standard library only."""
import re, random, urllib.request, datetime as dt
URL="https://github.com/users/honeysuthar/contributions"
s=urllib.request.urlopen(urllib.request.Request(URL,headers={"User-Agent":"profile"})).read().decode()
cells={i:(d,int(l)) for d,i,l in re.findall(r'data-date="([\d-]+)" id="([\w-]+)" data-level="(\d)"',s)}
tips=dict(re.findall(r'<tool-tip[^>]*for="([\w-]+)"[^>]*>\s*(No|[\d,]+) contribution',s))
days=sorted((d,l,0 if tips[i]=="No" else int(tips[i].replace(",",""))) for i,(d,l) in cells.items())
assert days, "GitHub markup changed: keeping the old image"
total=sum(d[2] for d in days); active=sum(d[2]>0 for d in days)
first=dt.date.fromisoformat(days[0][0]); start=first-dt.timedelta((first.weekday()+1)%7)
weeks=(dt.date.fromisoformat(days[-1][0])-start).days//7+1
rnd=random.Random(7)
C="#e87cae"; SERIF="Georgia,'Times New Roman',serif"; MONO="ui-monospace,Menlo,Consolas,monospace"
def pt(c,r):   # flat calendar position -> tilted floor
    y=112+r*18+r*r*1.0; w=1040+r*9
    return 600+(c/weeks-.5)*w, y
def tile(c,r,attrs):
    q=[pt(c+.1,r+.1),pt(c+.9,r+.1),pt(c+.9,r+.86),pt(c+.1,r+.86)]
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in q)}" {attrs}/>'
def star(x,y,a,delay):
    k=a*.16
    return (f'<path class="s" style="animation-delay:{delay}s" fill="#ff9ad2" d="M{x} {y-a}L{x+k} {y-k}L{x+a*.7} {y}L{x+k} {y+k}'
            f'L{x} {y+a}L{x-k} {y+k}L{x-a*.7} {y}L{x-k} {y-k}Z"/>')
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 430">',
'''<style>
.s{transform-box:fill-box;transform-origin:center;animation:s 3.2s ease-in-out infinite}
@keyframes s{50%{transform:scale(.6);opacity:.55}}
.d{animation:d 1.6s steps(1,end) infinite}
@keyframes d{0%{fill:#ff3fa4}20%{fill:#ffd9ee}40%{fill:#b51d78}60%{fill:#ff7cc4}80%{fill:#c65cff}}
.h{animation:h 1.6s ease-in-out infinite}
@keyframes h{0%,100%{opacity:1}40%{opacity:.25}60%{opacity:.9}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
</style>''',
'<defs><radialGradient id="g"><stop offset="0" stop-color="#ff4fae" stop-opacity=".85"/><stop offset="1" stop-color="#ff4fae" stop-opacity="0"/></radialGradient>'
'<linearGradient id="m" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff4fae" stop-opacity=".45"/><stop offset="1" stop-color="#ff4fae" stop-opacity="0"/></linearGradient></defs>',
'<rect width="1200" height="430" fill="#030102"/>']
# frame: continues the side lines from the toolkit and closes the page
o.append(f'<path d="M7 0V396Q7 423 34 423H1166Q1193 423 1193 396V0" fill="none" stroke="{C}" stroke-width="3"/>')
for a in range(5):   # flower mark
    o.append(f'<circle cx="54" cy="31" r="8.5" fill="#f57ab5" transform="rotate({a*72} 54 42)"/>')
o.append('<circle cx="54" cy="42" r="5" fill="#030102"/>')
o.append(f'<text x="82" y="54" font-family="{SERIF}" font-size="38" fill="#f6e7ee">A year in <tspan fill="#f766b0">bloom</tspan></text>')
o.append(f'<rect x="34" y="80" width="1132" height="300" rx="28" fill="#0c0309" stroke="#e0468f" stroke-width="2"/>')
lit=[]
for d,l,n in days:
    off=(dt.date.fromisoformat(d)-start).days; c,r=off//7,off%7
    if n: lit.append((c,r,d,n))
    else: o.append(tile(c,r,f'fill="#2a0e1f" opacity="{rnd.uniform(.6,1):.2f}"'))
for c,r,d,n in lit:
    x,y=pt(c+.5,r+.5); dur=rnd.uniform(1.2,2.4); wait=-rnd.uniform(0,2.4)
    t=f'style="animation-duration:{dur:.2f}s;animation-delay:{wait:.2f}s"'
    o.append(f'<circle class="h" {t} cx="{x:.1f}" cy="{y:.1f}" r="34" fill="url(#g)"/>')
    o.append(tile(c,r,f'class="d" {t} fill="#ff3fa4"'))
    o.append(f'<rect class="h" {t} x="{x-8:.1f}" y="297" width="16" height="{12+r*4}" fill="url(#m)"/>')
o.append(f'<text x="62" y="354" font-family="{MONO}" font-size="18" fill="#f6e7ee">{total} contributions on {active} days, last 12 months</text>')
o.append(f'<text x="926" y="350" font-family="{MONO}" font-size="16" fill="#f6e7ee">quiet</text>')
for i,col in enumerate(("#2a0e1f","#8c1f5c","#d42d84","#ff4fae","#ffb6de")):
    o.append(f'<rect x="{1006+i*28}" y="338" width="13" height="13" rx="2" fill="{col}"/>')
o.append(f'<text x="1138" y="370" text-anchor="end" font-family="{MONO}" font-size="12" fill="#c9a9b9">each lit tile is a real day</text>')
o+= [star(1163,80,30,0),star(36,380,26,-1.2),star(1130,30,9,-.6),star(760,26,5,-2),star(520,46,4,-1.5)]
open("assets/activity.svg","w").write("".join(o)+"</svg>")
print(total,active)
