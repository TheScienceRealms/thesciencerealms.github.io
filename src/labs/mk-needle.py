import json,struct,numpy as np,io,base64,random
from PIL import Image,ImageDraw
b=open('dropdl/8f3213a022a54a1aaeae3b8a25e59713.glb','rb').read();jl=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+jl]);bin_=b[20+jl+8:]
def acc(i):
  a=j['accessors'][i];bv=j['bufferViews'][a['bufferView']];off=bv.get('byteOffset',0)+a.get('byteOffset',0)
  n={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];dt=np.float32 if a['componentType']==5126 else np.uint32
  return np.frombuffer(bin_,dtype=dt,count=a['count']*n,offset=off).reshape(a['count'],n) if n>1 else np.frombuffer(bin_,dtype=dt,count=a['count'],offset=off)
P=acc(0).astype(np.float64);N=acc(1).astype(np.float64);I=acc(4).reshape(-1,3)
r=np.hypot(P[:,0],P[:,1]);z=P[:,2]
print('radius near min z',r[z<z.min()+.01].max(),'near max z',r[z>z.max()-.01].max())
tipAtMin=r[z<z.min()+.01].max()<r[z>z.max()-.01].max()
# map: x = distance from tip along axis, y,z = cross section; metres scale later in lab
x=(z-z.min()) if tipAtMin else (z.max()-z)
Q=np.stack([x,P[:,1],P[:,0]],1);NN=np.stack([N[:,2]*(1 if tipAtMin else -1),N[:,1],N[:,0]],1)
# fix winding if mirror (swapping axes flips handedness)
maxR=r.max();thin=r[I].max(1)<maxR*.5
L=x.max();ang=np.arctan2(Q[:,1],Q[:,2]);UV=np.stack([x/L*3,ang/(2*np.pi)+.5],1)
# wood texture
random.seed(3);im=Image.new('RGB',(512,512),'#b9824a');d=ImageDraw.Draw(im,'RGBA')
for i in range(160):
  y=random.random()*512;c=(90+int(random.random()*40),55+int(random.random()*25),25+int(random.random()*15),int(255*(.15+random.random()*.3)));w=max(1,int(.6+random.random()*2.5))
  pts=[(xx,y+5*np.sin(xx*.015+i)) for xx in range(0,513,16)];d.line(pts,fill=c,width=w)
buf=io.BytesIO();im.save(buf,'JPEG',quality=85);png=buf.getvalue()
# geometry: two primitives sharing vertex arrays, different index sets; flip winding (axis swap mirrors)
Iw=I[~thin][:,[0,2,1]].astype(np.uint32).ravel();Im=I[thin][:,[0,2,1]].astype(np.uint32).ravel()
parts=[Q.astype(np.float32).tobytes(),NN.astype(np.float32).tobytes(),UV.astype(np.float32).tobytes(),Iw.tobytes(),Im.tobytes(),png]
bvs=[];blob=b''
for p in parts:
  while len(blob)%4:blob+=b'\0'
  bvs.append({'buffer':0,'byteOffset':len(blob),'byteLength':len(p)});blob+=p
n=len(Q)
g={'asset':{'version':'2.0','extras':{'author':'mnardia1996mor (Sketchfab), recoloured as a mounted needle','license':'CC-BY-4.0'}},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'name':'mounted-needle','mesh':0}],
 'meshes':[{'primitives':[{'attributes':{'POSITION':0,'NORMAL':1,'TEXCOORD_0':2},'indices':3,'material':0},{'attributes':{'POSITION':0,'NORMAL':1,'TEXCOORD_0':2},'indices':4,'material':1}]}],
 'materials':[{'name':'wood','pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicFactor':0,'roughnessFactor':.55}},{'name':'steel','pbrMetallicRoughness':{'baseColorFactor':[.67,.69,.72,1],'metallicFactor':1,'roughnessFactor':.22}}],
 'textures':[{'source':0,'sampler':0}],'samplers':[{'wrapS':10497,'wrapT':10497}],'images':[{'bufferView':5,'mimeType':'image/jpeg'}],
 'bufferViews':bvs,'buffers':[{'byteLength':len(blob),'uri':'data:application/octet-stream;base64,'+base64.b64encode(blob).decode()}],
 'accessors':[{'bufferView':0,'componentType':5126,'count':n,'type':'VEC3','min':Q.min(0).tolist(),'max':Q.max(0).tolist()},{'bufferView':1,'componentType':5126,'count':n,'type':'VEC3'},{'bufferView':2,'componentType':5126,'count':n,'type':'VEC2'},
  {'bufferView':3,'componentType':5125,'count':len(Iw),'type':'SCALAR'},{'bufferView':4,'componentType':5125,'count':len(Im),'type':'SCALAR'}]}
s=json.dumps(g,separators=(',',':'))
for d in ['lab-micro/mj','studio/mjx']: open(d+'/s-mounted-needle.json','w').write(s)
print('tipAtMin',tipAtMin,len(s)/1e6,'MB', 'wood tris',len(Iw)//3,'steel tris',len(Im)//3)
