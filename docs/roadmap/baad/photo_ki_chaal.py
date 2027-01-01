# Two photos of one thing (Codex: open, shut); the outline of each part in both; code carries the picture from one outline to the other.
import cv2, numpy as np, time, subprocess, sys
import os
S=os.environ['CHITRA']+'/'          # the folder chitra/ of the run vm-an1-g-tasveer-11104-brain-studio (branch blindtest-results)
W,h=1280,720; A,B=[cv2.resize(cv2.imread(S+n),(W,h),interpolation=cv2.INTER_AREA).astype(np.float32) for n in ('ghar-patti-ki-sateh.jpg','ghar-patti-ki-sateh-2.jpg')]
ox,oy=W//2-170,int(h*.47)-150
pa=[(17,143),(36,112),(70,86),(118,66),(150,70),(172,82),(152,110),(146,135),(152,165),(173,200),(140,205),(80,190),(35,168), (179,82),(205,66),(250,80),(300,112),(324,145),(300,178),(250,200),(205,208),(177,200),(192,165),(198,135),(192,108)]
pb=[(26,146),(42,129),(70,115),(120,101),(150,103),(168,110),(171,122),(171.5,140),(171,160),(171,178),(140,183),(80,175),(45,162), (178,110),(205,101),(250,108),(290,125),(312,147),(290,165),(250,178),(205,182),(176,178),(175,160),(174.5,140),(175,122)]
fix=[(x,y) for x in range(-60,401,46) for y in (-60,42,222,300)]+[(x,y) for x in (-60,-25,365,400) for y in (80,120,160,200)]
PA=np.array(pa+fix,np.float64)+(ox,oy); PB=np.array(pb+fix,np.float64)+(ox,oy)
x0,x1,y0,y1=ox-60,ox+401,oy-60,oy+300; gy,gx=np.mgrid[y0:y1,x0:x1].astype(np.float64)
def tps(P,Q,X,Y):                       # the smoothest map that takes each point of P to its point in Q (thin plate)
    U=lambda r2:np.where(r2>0,r2*np.log(r2+1e-12),0); n=len(P); K=U(((P[:,None]-P[None])**2).sum(2))+np.eye(n)*6; L=np.zeros((n+3,n+3)); L[:n,:n]=K; L[:n,n]=L[n,:n]=1; L[:n,n+1:]=P; L[n+1:,:n]=P.T
    c=np.linalg.solve(L,np.vstack([Q-P,np.zeros((3,2))])); o=np.zeros(X.shape+(2,)); 
    for i in range(n): o+=U((X-P[i,0])**2+(Y-P[i,1])**2)[...,None]*c[i]
    return o+c[n]+X[...,None]*c[n+1]+Y[...,None]*c[n+2]
edge=np.minimum.reduce([gx-x0,x1-1-gx,gy-y0,y1-1-gy]); soft=np.clip(edge/24,0,1)[...,None]
def at(s):
    P=(1-s)*PA+s*PB; out=[]
    for I,Q in ((A,PA),(B,PB)):
        d=tps(P,Q,gx,gy)*soft; out.append(cv2.remap(I,(gx+d[...,0]).astype(np.float32),(gy+d[...,1]).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE))
    w=np.clip((s-.15)/.7,0,1); w=w*w*(3-2*w); F=(A*(1-w)+B*w); F[y0:y1,x0:x1]=out[0]*(1-w)+out[1]*w; return np.clip(F,0,255).astype(np.uint8)
if __name__=='__main__':
    R=(slice(oy,oy+300),slice(ox,ox+340)); cv2.imwrite('kadam3.jpg',np.hstack([at(s)[R] for s in (0,.25,.5,.75,1)]))
    t=time.time(); N=30; fr=[at((k/N)**2*(3-2*k/N)) for k in range(N+1)]; print('31 frames in',round(time.time()-t,1),'s')
    seq=[fr[0]]*24+fr+[fr[-1]]*24+fr[::-1]+[fr[0]]*12
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{h}','-r','24','-i','-','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart','photo.mp4'],stdin=subprocess.PIPE)
    for f in seq: p.stdin.write(f.tobytes())
    p.stdin.close(); p.wait(); print(len(seq)/24,'s clip')
