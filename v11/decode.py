from mf import *
import sys
r=new(R.MFCreateSourceReaderFromURL,c.c_wchar_p(sys.argv[1]),None)
o=new(P.MFCreateMediaType)
call(o,24,g('48eba18e-f8c9-4687-bf11-0a74c9f96a8f'),g('73646976-0000-0010-8000-00aa00389b71'))
call(o,24,g('f7e34c9a-42e8-4714-b74b-cb29d72c35e5'),g('3231564e-0000-0010-8000-00aa00389b71'))
call(r,7,0xfffffffc,None,o)
n=0;audio=0
while True:
 idx=U();flags=U();ts=L();sam=V()
 call(r,9,0xfffffffe,0,B(idx),B(flags),B(ts),B(sam))
 if flags.value&2:break
 if not sam:continue
 if idx.value==1:
  if n in (0,315,696,1248,1824,2664,3359):
   buf=V();call(sam,41,B(buf));p=V();size=U();call(buf,3,B(p),None,B(size))
   print(size.value); Image.frombytes('L',(1088,1920),c.string_at(p,1088*1920)).crop((0,0,1080,1920)).resize((216,384)).save('qc%d.png'%n)
   call(buf,4);call(buf,2)
  n+=1
 else:audio+=1
 call(sam,2)
print('frames',n,'audio packets',audio,'last timestamp',ts.value)




