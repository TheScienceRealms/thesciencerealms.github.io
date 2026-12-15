import json,struct,base64,sys,os
src,dst=sys.argv[1],sys.argv[2]
for f in os.listdir(src):
  if not f.endswith('.glb'):continue
  b=open(os.path.join(src,f),'rb').read();n=struct.unpack('<I',b[12:16])[0];j=json.loads(b[20:20+n])
  off=20+n;bl=struct.unpack('<I',b[off:off+4])[0];bin_=b[off+8:off+8+bl]
  j['buffers'][0]['uri']='data:application/octet-stream;base64,'+base64.b64encode(bin_).decode()
  out=os.path.join(dst,f[:-4]+'.json');open(out,'w').write(json.dumps(j,separators=(',',':')))
  print(f,os.path.getsize(out))
