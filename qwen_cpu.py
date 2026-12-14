"""Small English-only CPU runner for local Qwen3-TTS 0.6B CustomVoice weights."""
import os
os.environ['OPENBLAS_NUM_THREADS']='4'
import json, re, wave, time,sys
from pathlib import Path
import numpy as np
from functools import lru_cache

class Weights:
 def __init__(self,path,prefix):
  f=path/'model.safetensors'
  with f.open('rb') as fp:
   length=int.from_bytes(fp.read(8),'little')
   self.info=json.loads(fp.read(length))
  self.raw=np.memmap(f,dtype='u1',mode='r',offset=8+length)
  self.prefix=prefix
 @lru_cache(None)
 def __call__(self,key):
  a=self.info[self.prefix+key]
  i,j=a['data_offsets']
  buf=self.raw[i:j]
  if a['dtype']=='F32':return buf.view('<f4').reshape(a['shape'])
  assert a['dtype']=='BF16'
  v=buf.view('<u2').reshape(a['shape'])
  return v if key=='model.text_embedding.weight' else bf(v)
def bf(v):return (np.asarray(v,dtype=np.uint32)<<16).view('f')
def norm(x,e=1e-6):return x/np.sqrt((x*x).mean(axis=-1,keepdims=True)+e)
def silu(x):return x/(1+np.exp(-np.clip(x,-70,70)))
def linear(w,k,x):return x@w(k+'.weight').T+w(k+'.bias')
def transformer(w,p,x,layers,cache,offset,decode=False):
 h=64 if decode else 128
 n=len(x);eps=1e-5 if decode else 1e-6
 angle=np.outer(np.arange(offset,offset+n),(10000. if decode else 1e6)**(-np.arange(0,h,2)/h))
 co=np.cos(angle).astype('f')[:,None,:];si=np.sin(angle).astype('f')[:,None,:]
 def rotate(a):
  u,v=np.split(a,2,-1)
  return np.concatenate([u*co-v*si,v*co+u*si],-1)
 for i in range(layers):
  key=p+'layers.'+str(i)+'.'
  def wt(k):return w(key+k+'.weight')
  a=norm(x,eps)*wt('input_layernorm')
  def proj(k):
   r=(a@wt('self_attn.'+k+'_proj').T).reshape(n,-1,h)
   if k=='v':return r
   return rotate(r if decode else norm(r)*wt('self_attn.'+k+'_norm'))
  q,k,v=map(proj,'qkv')
  if i in cache:
   prev=cache[i];k=np.concatenate([prev[0],k]);v=np.concatenate([prev[1],v])
  cache[i]=(k,v)
  if not decode:k=k.repeat(2,1);v=v.repeat(2,1)
  scores=q.transpose(1,0,2)@k.transpose(1,2,0)/np.float32(h**.5)
  if n>1:
   gap=np.arange(n)[:,None]+offset-np.arange(len(k))
   scores[:,(gap<0)|(gap>=(72 if decode else 8192))]=-1e9
  b=np.exp(scores-scores.max(-1,keepdims=True))
  b/=b.sum(-1,keepdims=True)
  z=(b@v.transpose(1,0,2)).transpose(1,0,2).reshape(n,-1)@wt('self_attn.o_proj').T
  x=x+z*(w(key+'self_attn_layer_scale.scale') if decode else 1)
  a=norm(x,eps)*wt('post_attention_layernorm')
  z=(silu(a@wt('mlp.gate_proj').T)*(a@wt('mlp.up_proj').T))@wt('mlp.down_proj').T
  x=x+z*(w(key+'mlp_layer_scale.scale') if decode else 1)
 return norm(x,eps)*w(p+'norm.weight')
class Voice:
 def __init__(self,path):
  self.w=Weights(path,'talker.')
  self.dec=Weights(path/'speech_tokenizer','decoder.')
  self.vocab=json.loads((path/'vocab.json').read_text(encoding='utf8'))
  self.merges={tuple(x.split()):i for i,x in enumerate((path/'merges.txt').read_text(encoding='utf8').splitlines())}
 def tokens(self,text):
  if not text.isascii():raise ValueError('English ASCII text required')
  ids=[]
  for word in re.findall(r"(?i:'s|'t|'re|'ve|'m|'ll|'d)| ?[A-Za-z]+|[0-9]| ?[^A-Za-z0-9\s]+|\s+",text):
   a=list(word.replace(' ','Ġ'))
   while len(a)>1:
    ranks=[self.merges.get(pair,1e9) for pair in zip(a,a[1:])]
    if min(ranks)==1e9:break
    i=ranks.index(min(ranks));a[i:i+2]=[''.join(a[i:i+2])]
   ids.extend(self.vocab[t] for t in a)
  return ids
 def codes(self,text,voice,seed,limit=70):
  w=self.w;rng=np.random.default_rng(seed)
  def sample(z,temp):
   ids=np.argpartition(z,-40)[-40:]
   probs=np.exp((z[ids]-z[ids].max())/temp)
   return int(rng.choice(ids,p=probs/probs.sum()))
  def tx(ids):
   a=bf(w('model.text_embedding.weight')[ids])
   return linear(w,'text_projection.linear_fc2',silu(linear(w,'text_projection.linear_fc1',a)))
  emb=w('model.codec_embedding.weight')
  bos,eos,pad=tx([151672,151673,151671])
  ctx=emb[[2154,2156,2050,2157,{'ryan':3061,'aiden':2861}[voice],2148]]
  x=np.vstack([tx([151644,77091,198]),ctx[:-1]+pad,ctx[-1]+bos,tx(self.tokens(text)+[151673])+emb[2148],pad+emb[2149]])
  cache={};offset=0;codes=[];start=time.time()
  for j in range(limit):
   hid=transformer(w,'model.',x,28,cache,offset)[-1]
   offset+=len(x)
   logits=w('codec_head.weight')@hid
   logits[2048:2150]=-1e9;logits[2151:]=-1e9
   for i in set(c[0] for c in codes):logits[i]*=(1.05 if logits[i]<0 else 1/1.05)
   token=sample(logits,.76)
   if token==2150:break
   group=[token];total=emb[token].copy();y=np.stack([hid,total]);past={}
   for k in range(15):
    res=transformer(w,'code_predictor.model.',y,5,past,0 if not k else k+1)[-1]
    q=sample(w(f'code_predictor.lm_head.{k}.weight')@res,.8)
    group.append(q)
    y=w(f'code_predictor.model.codec_embedding.{k}.weight')[q:q+1];total+=y[0]
   codes.append(group);x=(total+pad)[None]
   if j%10==0:print(j,token,round(time.time()-start,2),flush=True)
  print(text,len(codes),flush=True)
  return np.array(codes)

 def decode(self,codes):
  w=self.dec
  def vq(name,ids):
   root='quantizer.rvq_'+name+'.'
   x=0
   for i,idx in enumerate(ids.T):
    b=root+f'vq.layers.{i}._codebook.'
    x=x+w(b+'embedding_sum')[idx]/np.maximum(1e-5,w(b+'cluster_usage')[idx,None])
   return x@w(root+'output_proj.weight')[:,:,0].T
  def conv(p,x,d=1):
   a=w(p+'.conv.weight');k=a.shape[-1]
   padded=np.pad(x,(((k-1)*d,0),(0,0)))
   out=np.zeros((len(x),a.shape[0]),'f')
   for j in range(k):
    part=padded[d*j:d*j+len(x)]
    if a.shape[1]==1:out+=part*a[:,0,j]
    else:out+=part@np.ascontiguousarray(a[:,:,j].T)
   return out+w(p+'.conv.bias')
  def up(p,x,s):
   a=w(p+'.conv.weight');c=a.shape[1]
   y=(x@a.reshape(len(a),-1)).reshape(len(x),c,-1).transpose(0,2,1)
   out=y[:,:s].copy()
   if y.shape[1]>s:out[1:]+=y[:-1,s:]
   return out.reshape(-1,c)+w(p+'.conv.bias')
  def snake(p,x):
   return x+np.sin(np.exp(w(p+'.alpha'))*x)**2/(np.exp(w(p+'.beta'))+1e-9)
  x=conv('pre_conv',vq('first',codes[:,:1])+vq('rest',codes[:,1:]))
  a=linear(w,'pre_transformer.input_proj',x)
  x=linear(w,'pre_transformer.output_proj',transformer(w,'pre_transformer.',a,8,{},0,True))
  for j in range(2):
   x=up(f'upsample.{j}.0',x,2)
   p=f'upsample.{j}.1.'
   a=conv(p+'dwconv',x)
   a=norm(a-a.mean(-1,keepdims=True))*w(p+'norm.weight')+w(p+'norm.bias')
   a=linear(w,p+'pwconv1',a)
   a=.5*a*(1+np.tanh(.79788456*(a+.044715*a**3)))
   x=x+linear(w,p+'pwconv2',a)*w(p+'gamma')
  x=conv('decoder.0',x)
  for i,s in enumerate([8,5,4,3]):
   root=f'decoder.{i+1}.block.'
   x=up(root+'1',snake(root+'0',x),s)
   for j,d in enumerate([1,3,9]):
    p=root+str(j+2)+'.'
    a=conv(p+'conv1',snake(p+'act1',x),d)
    x+=conv(p+'conv2',snake(p+'act2',a))
  y=conv('decoder.6',snake('decoder.5',x)).ravel()
  if not np.isfinite(y).all():raise ValueError('invalid waveform')
  return y
def save(path,y):
 print(path,len(y)/24000,np.std(y),max(abs(y)),flush=True)
 with wave.open(str(path),'wb') as w:
  w.setparams((1,2,24000,0,'NONE','NONE'))
  w.writeframes((np.clip(y,-1,1)*32767).astype('<i2').tobytes())

def snapshot(folder=None):
 root=Path(folder).expanduser() if folder else Path.home()/'.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-0.6B-CustomVoice/snapshots'
 for candidate in [root,*sorted(root.glob('*'),reverse=True)]:
  if all((candidate/item).is_file() for item in ('config.json','vocab.json','merges.txt','model.safetensors','speech_tokenizer/model.safetensors')):
   cfg=json.loads((candidate/'config.json').read_text(encoding='utf8'))
   if cfg.get('tts_model_type')=='custom_voice' and cfg.get('tts_model_size')=='0b6' and cfg.get('tokenizer_type')=='qwen3_tts_tokenizer_12hz':
    return candidate
 raise FileNotFoundError('Local 0.6B CustomVoice checkpoint missing. Supply --qwen-dir pointing to the snapshot folder.')

def narrate(pack,output,voice='aiden',folder=None,seed=37):
 if voice not in ('aiden','ryan'):raise ValueError('Choose aiden or ryan')
 lines=[t for s in pack['scenes'] for t in s['lines']]
 if any(not t.isascii() or not t.strip() or len(t)>75 for t in lines):
  raise ValueError('Use short, plain English phrases with ASCII punctuation')
 model=Voice(snapshot(folder))
 print('Offline Qwen3-TTS 0.6B CustomVoice',voice,flush=True)
 for i,text in enumerate(lines):
  limit=max(80,min(200,22*len(text.split())))
  tokens=model.codes(text,voice,seed+i,limit)
  if len(tokens)<4 or len(tokens)>=limit:
   raise ValueError(f'Incomplete generation on phrase {i}. Change seed or shorten text.')
  result=model.decode(tokens)
  if len(result)!=len(tokens)*1920 or np.std(result)<.002:
   raise ValueError(f'Unexpected output on phrase {i}')
  save(output/f'line{i}.wav',result)
 (output/'voice.json').write_text(json.dumps(dict(checkpoint='Qwen3-TTS-12Hz-0.6B-CustomVoice',speaker=voice,seed=seed,phrases=lines),indent=2),encoding='utf8')

if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser()
 ap.add_argument('plan',type=Path)
 ap.add_argument('out',type=Path)
 ap.add_argument('--voice',choices=['aiden','ryan'],default='aiden')
 ap.add_argument('--qwen-dir',type=Path)
 ap.add_argument('--seed',type=int,default=37)
 args=ap.parse_args()
 narrate(json.loads(args.plan.read_text(encoding='utf-8-sig')),args.out,args.voice,args.qwen_dir,args.seed)
