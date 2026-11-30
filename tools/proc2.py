# Recorta solo silencios largos (nunca toca la voz) y acelera un poco.
import subprocess,json,re,numpy as np
def load(p):
    raw=subprocess.run(['ffmpeg','-loglevel','error','-i',p,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.int16).astype(np.float32)/32768
def proc2(d,tr,SP,mapping,tail=1.9,TH=0.0015,MINSIL=0.22,KEEP=0.09):
    x=load(f'{d}/voz.mp3');hop=160
    fr=np.array([np.sqrt((x[i:i+320]**2).mean()) for i in range(0,len(x)-320,hop)]);t=np.arange(len(fr))*hop/16000
    sil=fr<TH;cuts=[];i=0
    while i<len(sil):
        if sil[i]:
            j=i
            while j<len(sil) and sil[j]: j+=1
            a,b=t[i],t[min(j,len(t)-1)]
            if b-a>MINSIL and i>0: cuts.append((a+KEEP,b-KEEP))
            i=j
        else: i+=1
    N=len(x)/16000;keep=[];cur=0
    for a,b in cuts:
        if a>cur: keep.append((cur,a))
        cur=b
    keep.append((cur,N))
    f=''.join(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS[p{k}];" for k,(a,b) in enumerate(keep))
    f+=''.join(f"[p{k}]" for k in range(len(keep)))+f"concat=n={len(keep)}:v=0:a=1,atempo={SP}[o]"
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{d}/voz.mp3','-filter_complex',f,'-map','[o]',f'{d}/voz2.wav'],check=True)
    def nt(o):
        rem=sum(min(b,o)-a for a,b in cuts if a<o)
        return round((o-rem)/SP,2)
    s=lambda k: nt(max(0,tr[k][0]-0.03))
    T={'hook':0}
    for k,v in mapping.items(): T[k]=s(v) if isinstance(v,int) else v(s)
    T['moncu']=T['bio']
    dur=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{d}/voz2.wav'],capture_output=True,text=True).stdout)
    T['end']=round(max(T['bio']+tail,dur+0.6),2)
    h=open(f'{d}/index.html').read()
    h=re.sub(r'window\.T=\{[^}]*\};','window.T='+json.dumps(T).replace('"','').replace(' ','')+';',h)
    open(f'{d}/index.html','w').write(h); json.dump(T,open(f'{d}/tiempos.json','w'))
    # comprobación: energía de voz conservada
    y=load(f'{d}/voz2.wav');print(d,'voz',round(N,2),'->',round(dur,2),'energía conservada %.3f'%((y**2).sum()/(x**2).sum()*SP),T)
