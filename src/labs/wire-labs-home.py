"""Add the 3D Practical Labs section to the Quiztoplasm home page, after the Essay Hall (idempotent)."""
p='quiztoplasm/index.html';s=open(p).read()
if 'id="lab3d-h"' in s: print('already there');raise SystemExit
anchor='<div class="tqhome-b"><a class="play" href="#essays">Open the Essay Hall →</a></div>\n      </section>\n'
assert s.count(anchor)==1
sec='''
      <section class="tqhome lab3d-home" aria-labelledby="lab3d-h">
        <div class="tqhome-ic" aria-hidden="true">🔬</div>
        <div><div class="kicker">AS practicals in 3D</div><h2 id="lab3d-h">3D Practical Labs</h2>
          <p>Put on your lab coat, gloves and goggles, then do the practicals at a real lab bench: drip the reagents into test tubes, focus a microscope and calibrate the graticule, and dissect a heart with a scalpel. Each lab ends with exam questions.</p></div>
        <div class="tqhome-b"><a class="play" href="labs/food/">🧪 Biochemical tests →</a><a class="tq-btn g sm" href="labs/micro/" style="justify-content:center">🔬 Microscopy</a><a class="tq-btn g sm" href="labs/heart/" style="justify-content:center">🫀 Heart dissection</a></div>
      </section>
'''
s=s.replace(anchor,anchor+sec)
s=s.replace('.eh-home .tqhome-ic{background:var(--goodbg)}','.eh-home .tqhome-ic{background:var(--goodbg)}.lab3d-home .tqhome-ic{background:#dbeafe}',1)
open(p,'w').write(s);print('added')
