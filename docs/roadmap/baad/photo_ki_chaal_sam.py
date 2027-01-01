"""Two states of one thing in a photo -> the thing itself moves from one to the other. SAM finds its outline in both; code matches the outlines and carries the pixels; what lies behind comes from the other photo. No subject is known here."""
import cv2, numpy as np, onnxruntime as ort, subprocess, sys, time
import os
D=os.environ['CHITRA']+'/'          # the folder chitra/ of a run; the SAM files (onnx-community/sam2.1-hiera-tiny-ONNX, Apache-2.0) lie where it is run
W,H=1280,720
_s={}
def sess(f):
    if f not in _s: _s[f]=ort.InferenceSession(f)
    return _s[f]
def photo(n): return cv2.resize(cv2.imread(D+n+'.jpg'),(W,H),interpolation=cv2.INTER_AREA)
def eyes(I):
    x=cv2.resize(I,(1024,1024))[:,:,::-1].astype(np.float32)/255; x=(x-np.array([.485,.456,.406],np.float32))/np.array([.229,.224,.225],np.float32); o=sess('vision_encoder.onnx').run(None,{'pixel_values':x.transpose(2,0,1)[None]}); return o
def mask(E,yes,no=(),want=None):
    p=np.array([[[ [x*10.24,y*10.24] for x,y in [*yes,*no] ]]],np.float32); l=np.array([[[1]*len(yes)+[0]*len(no)]],np.int64)
    iou,m,_=sess('prompt_encoder_mask_decoder.onnx').run(None,{'input_points':p,'input_labels':l,'input_boxes':np.zeros((1,0,4),np.float32),**{f'image_embeddings.{i}':E[i] for i in range(3)}})
    ms=[cv2.resize(m[0,0,k],(W,H),interpolation=cv2.INTER_CUBIC)>0 for k in range(3)]; area=[float(x.mean()) for x in ms]
    k=int(np.argmax(iou[0,0])) if want is None else int(np.argmin([abs(np.log((a+1e-6)/want)) - .6*float(iou[0,0,j]) for j,a in enumerate(area)]))
    M=ms[k].astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(M); M=(lab==1+int(np.argmax(st[1:,4]))).astype(np.uint8); return cv2.morphologyEx(M,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)),float(iou[0,0,k]),float(M.mean())
def line(M,n=160):
    c=max(cv2.findContours(M,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0],key=cv2.contourArea)[:,0].astype(float)
    if cv2.contourArea(c.astype(np.float32),True)<0: c=c[::-1]
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.r_[c,c[:1]],axis=0).T))]; u=np.linspace(0,d[-1],n,endpoint=False); q=np.r_[c,c[:1]]; return np.stack([np.interp(u,d,q[:,i]) for i in (0,1)],1)
def match(P,Q,keep=44):                       # which point of one outline is which of the other: the cheapest walk round both
    f=lambda C:(C-C.min(0))/np.maximum(np.ptp(C,axis=0),1); tg=lambda C:(lambda d:d/np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1e-6))(np.roll(C,-3,0)-np.roll(C,3,0))
    a,b=f(P),f(Q); ta,tb=tg(P),tg(Q); n=len(P); C=((a[:,None]-b[None])**2).sum(2)*3+.35*(1-(ta[:,None]*tb[None]).sum(2)); best=None
    for s in range(0,n,4):
        c=np.roll(C,-s,1); G=np.full((n+1,n+1),1e9); G[0,0]=0
        for i in range(1,n+1):
            r=G[i-1]; row=G[i]; ci=c[i-1]
            for j in range(max(1,i-50),min(n,i+50)+1): row[j]=ci[j-1]+min(r[j-1],r[j]+.02,row[j-1]+.02)
        if best is None or G[n,n]<best[0]: best=(G[n,n],s,G)
    _,s,G=best; i=j=n; W_=[]
    while i>0 and j>0:
        W_.append((i-1,(j-1+s)%n)); k=int(np.argmin([G[i-1,j-1],G[i-1,j]+.02,G[i,j-1]+.02])); i,j=(i-1,j-1) if k==0 else (i-1,j) if k==1 else (i,j-1)
    W_=W_[::-1]; seen={}; [seen.setdefault(x,[]).append(y) for x,y in W_]; at=[(P[x],np.mean([Q[y] for y in ys],0) if max(ys)-min(ys)<n/2 else Q[ys[0]]) for x,ys in sorted(seen.items())]
    at=at[::max(1,len(at)//keep)]; return np.array([x for x,_ in at]),np.array([y for _,y in at]),best[0]/n
def tps(P,Q,box,lam=30.):
    x0,y0,x1,y1=box; Y,X=np.mgrid[y0:y1:4,x0:x1:4].astype(float); U=lambda r:np.where(r>0,r*np.log(r+1e-12),0); n=len(P); L=np.zeros((n+3,n+3)); L[:n,:n]=U(((P[:,None]-P[None])**2).sum(2))+np.eye(n)*lam; L[:n,n]=L[n,:n]=1; L[:n,n+1:]=P; L[n+1:,:n]=P.T
    c=np.linalg.solve(L,np.r_[Q,np.zeros((3,2))]); o=c[n]+X[...,None]*c[n+1]+Y[...,None]*c[n+2]
    for i in range(n): o+=U((X-P[i,0])**2+(Y-P[i,1])**2)[...,None]*c[i]
    return cv2.resize(o.astype(np.float32),(x1-x0,y1-y0),interpolation=cv2.INTER_LINEAR)
def banao(a,b,things,out,sec=1.25):
    A,B=photo(a),photo(b); EA,EB=eyes(A),eyes(B); T=[]; any_a=np.zeros((H,W),np.uint8); any_b=any_a.copy()
    for yes,no in things:
        ma,sa,area=mask(EA,yes,no); mb,sb,ab=mask(EB,yes,no,want=area); P,Q,cost=match(line(ma),line(mb)); print(f'{out}: sure {sa:.2f} {sb:.2f}, area {area*100:.1f}% -> {ab*100:.1f}%, outline cost {cost:.3f}'); T.append((ma,mb,P,Q)); any_a|=ma; any_b|=mb
    k=np.ones((9,9),np.uint8); da,db=cv2.dilate(any_a,k),cv2.dilate(any_b,k); bg=np.where((da==1)[...,None]&(db==0)[...,None],B,A).astype(np.uint8); both=(da&db).astype(np.uint8)*255; 
    bg=cv2.inpaint(bg,both,5,cv2.INPAINT_TELEA) if both.any() else bg; bg=bg.astype(np.float32); FA,FB=A.astype(np.float32),B.astype(np.float32)
    soft=lambda m:cv2.GaussianBlur(m.astype(np.float32),(0,0),1.1); T=[(soft(ma),soft(mb),P,Q) for ma,mb,P,Q in T]
    def at(s):
        w=np.clip((s-.1)/.8,0,1); w=w*w*(3-2*w); F=(FA*(1-w)+FB*w); near=cv2.GaussianBlur(cv2.dilate(any_a|any_b,np.ones((15,15),np.uint8)).astype(np.float32),(0,0),3)[...,None]; F=F*(1-near)+bg*near
        for ma,mb,P,Q in T:
            R=(1-s)*P+s*Q; lo=np.maximum(R.min(0)-14,0).astype(int); hi=np.minimum(R.max(0)+14,(W,H)).astype(int); box=(*lo,*hi); ga,gb=tps(R,P,box),tps(R,Q,box); r=lambda I,g:cv2.remap(I,g[...,0],g[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            al=(r(ma,ga)*(1-w)+r(mb,gb)*w)[...,None]; ob=r(FA,ga)*(1-w)+r(FB,gb)*w; S_=(slice(lo[1],hi[1]),slice(lo[0],hi[0])); F[S_]=F[S_]*(1-al)+ob*al
        return np.clip(F,0,255).astype(np.uint8)
    e=lambda t:t*t*(3-2*t); cv2.imwrite(out+'.jpg',np.hstack([cv2.resize(x,(480,270),interpolation=cv2.INTER_AREA) for x in (A,at(.25),at(.5),at(.75),B)])); t0=time.time(); N=int(sec*24); fr=[A]+[at(e(k/N)) for k in range(1,N)]+[B]; print(f'   {N-1} frames in {time.time()-t0:.1f} s')
    return fr
def film(fr,f,hold=20):
    seq=[fr[0]]*hold+fr+[fr[-1]]*hold+fr[::-1]+[fr[0]]*8; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-movflags','+faststart',f],stdin=subprocess.PIPE); [p.stdin.write(x.tobytes()) for x in seq]; p.stdin.close(); p.wait()
SAB={'stoma':('ghar-patti-ki-sateh','ghar-patti-ki-sateh-3',[([(44,46)],[(57,46)]),([(57,46)],[(44,46)])]),
 'tyre':('ghar-cycle-ki-tyre','ghar-cycle-ki-tyre-2',[([(44,65),(36,45),(44,92)],[])]),
 'makka':('ghar-makke-ka-paudha','ghar-makke-ka-paudha-2',[([(37.8,40.6),(37.8,60),(37.5,25)],[(29,58.7)])]),
 'paudha':('ghar-water-stress-wala-paudha','ghar-water-stress-wala-paudha-2',[([(50,55),(50,40)],[(49,75)])])}
if __name__=='__main__':
    for n in sys.argv[1:] or SAB: film(banao(*SAB[n],n),n+'.mp4')
