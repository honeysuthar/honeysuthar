"""Draws the public contribution calendar as a field of pink blooms."""
import re, urllib.request, datetime as dt
URL="https://github.com/users/honeysuthar/contributions"
s=urllib.request.urlopen(urllib.request.Request(URL,headers={"User-Agent":"profile"})).read().decode()
cells={i:(d,int(l)) for d,i,l in re.findall(r'data-date="([\d-]+)" id="([\w-]+)" data-level="(\d)"',s)}
tips=dict(re.findall(r'<tool-tip[^>]*for="([\w-]+)"[^>]*>\s*(No|[\d,]+) contribution',s))
days=sorted((d,l,0 if tips[i]=="No" else int(tips[i].replace(",",""))) for i,(d,l) in cells.items())
assert days, "GitHub markup changed: keeping the old image"
run=best=0
for *_,n in days:
    run=run+1 if n else 0; best=max(best,run)
total=sum(d[2] for d in days); active=sum(d[2]>0 for d in days)
first=dt.date.fromisoformat(days[0][0]); start=first-dt.timedelta((first.weekday()+1)%7)
o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 190" font-family="monospace"><rect x="1" y="1" width="878" height="188" rx="18" fill="#FFF9FC" stroke="#F0DCE7"/>']
def bloom(x,y,u,petal,core):
    for dx,dy,c in ((1,0,petal),(0,1,petal),(2,1,petal),(1,2,petal),(1,1,core)):
        o.append(f'<rect x="{x+dx*u:.1f}" y="{y+dy*u:.1f}" width="{u}" height="{u}" fill="{c}"/>')
C=[None,("#E8A1C2","#B85D8B"),("#D9789F","#8C3E66"),("#B85D8B","#E8A1C2"),("#8C3E66","#E8A1C2")]
for d,l,n in days:
    off=(dt.date.fromisoformat(d)-start).days; x=28+off//7*15.6; y=22+off%7*15.6
    if l: bloom(x,y,4,*C[l])
    else: o.append(f'<rect x="{x+4:.1f}" y="{y+4:.1f}" width="4" height="4" fill="#F0DCE7"/>')
o.append(f'<text x="28" y="164" font-size="15" fill="#30232C">{total} contributions on {active} days, last 12 months</text><text x="712" y="164" font-size="13" fill="#897782">quiet</text><rect x="760" y="156" width="4" height="4" fill="#E8A1C2"/>')
for i in (1,2,3,4): bloom(762+i*18,152,4,*C[i])
o.append('<text x="856" y="180" font-size="11" text-anchor="end" fill="#897782">more blooms, busier</text></svg>')
open("assets/activity.svg","w").write("".join(o))
