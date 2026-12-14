from mf import *
def verify(path,expected):
    r=new(R.MFCreateSourceReaderFromURL,c.c_wchar_p(str(path)),None)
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
      n+=1
     else:audio+=1
     call(sam,2)
    print('frames',n,'audio packets',audio,'last timestamp',ts.value)
    
    
    
    
    if n!=expected or audio<1: raise ValueError("invalid frame count or missing audio")
    call(r,2);call(o,2)
