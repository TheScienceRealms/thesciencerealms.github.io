"""Add 3D lab picture cards to the Quiztoplasm topic cards and the home-page labs section (idempotent)."""
p='quiztoplasm/index.html';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
if 'LAB3D' not in s:
    R('function topicCard(t){','const LAB3D={m:[["food","Biochemical tests"]],c:[["micro","Microscopy and calibration"]],h:[["heart","Heart dissection"]]};\nfunction topicCard(t){')
    R('<small>Lab · hands-on</small></span><span class="sc">${b?starsOf(b/100):"Play"}</span></a>`}).join("")}',
      '<small>Lab · hands-on</small></span><span class="sc">${b?starsOf(b/100):"Play"}</span></a>`}).join("")}\n  ${(LAB3D[t.id]||[]).map(([k,n])=>`<a class="act lab3d-act" href="labs/${k}/"><img src="labs/img/${k}.jpg" alt="" width="104" height="65" loading="lazy"><span>${n}<small>3D lab · new</small></span><span class="sc">Play</span></a>`).join("")}')
    R('.act .sc{color:var(--gold);font:700 13px var(--mono);flex:none}','.act .sc{color:var(--gold);font:700 13px var(--mono);flex:none}.lab3d-act{padding:6px 12px 6px 6px;border-color:#60a5fa}.lab3d-act img{width:104px;height:65px;object-fit:cover;border-radius:7px;flex:none}.lab3d-act>span:nth-of-type(1){flex:1;display:flex;flex-direction:column;gap:2px}')
if 'lab3d-cards' not in s:
    a=s.index('<div class="tqhome-b"><a class="play" href="labs/food/">');b=s.index('</div>',a)+6
    s=s[:a]+'<div class="lab3d-cards">'+''.join('<a href="labs/%s/"><img src="labs/img/%s.jpg" alt="%s" width="240" height="150" loading="lazy"><b>%s</b></a>'%(k,k,alt,n) for k,n,alt in [('food','🧪 Biochemical tests','Gloved hand dripping iodine into a test tube'),('micro','🔬 Microscopy','Onion cells under the microscope with a graticule'),('heart','🫀 Heart dissection','Gloved hand holding a scalpel over a sheep heart')])+'</div>'+s[b:]
    R('.lab3d-home .tqhome-ic{background:#dbeafe}','.lab3d-home .tqhome-ic{background:#dbeafe}.lab3d-home{flex-wrap:wrap}.lab3d-cards{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;width:100%;flex-basis:100%;grid-column:1/-1}.lab3d-cards a{display:flex;flex-direction:column;gap:6px;text-decoration:none;color:var(--fg);border:1.5px solid var(--line);border-radius:12px;padding:6px;font-weight:800;font-size:14px}.lab3d-cards a:hover{border-color:#60a5fa}.lab3d-cards img{width:100%;height:auto;aspect-ratio:16/10;object-fit:cover;border-radius:8px}.lab3d-cards b{padding:0 4px 2px}@media(max-width:620px){.lab3d-cards{grid-template-columns:1fr}}')
open(p,'w').write(s);print('ok')
