p='lab-chrom/index.html';s=open(p).read()
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
R("const VIEWS={","let BASE=new THREE.Vector3(),BYAW=0,WALKP=null,OZ=.5;\nconst VIEWS={")
R("P0.set(0,TOP+(port?V[0]+.1:V[0]),port?V[1]+.05:V[1]);","const oy=TOP+(port?V[0]+.1:V[0]),oz=port?V[1]+.05:V[1];OZ=oz;if(WALKP)P0.copy(WALKP);else P0.set(BASE.x+Math.sin(BYAW)*oz,oy,BASE.z+Math.cos(BYAW)*oz);")
R("if(LEANK>0)P0.lerp(LEANT,LEANK);C.position.copy(P0);","if(LEANK>0&&!WALKP)P0.lerp(LEANT,LEANK);C.position.copy(P0);")
R("C.rotation.y=yaw;","C.rotation.y=BYAW+yaw;")
open(p,'w').write(s);print('patched')
