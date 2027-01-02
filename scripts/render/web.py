# finished renders -> web pictures
from PIL import Image
import os,re
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__));O=HERE+'/out/';W=HERE+'/../../assets/work/'
def prod(n,out,size):
    i=Image.open(O+n+'.png').convert('RGBA');a=np.asarray(i).astype(float).copy();H,W_=a.shape[:2]
    # the floor shadow fades out before the edge of the picture, the devices stay as they are
    sh=(a[...,:3].max(2)<10)&(a[...,3]<252);x=np.minimum(np.arange(W_),np.arange(W_)[::-1])/(W_*.16);y=np.minimum(np.arange(H),np.arange(H)[::-1])/(H*.1);r=np.clip(np.minimum(x[None,:],y[:,None]),0,1);r=r*r*(3-2*r);a[...,3]=np.where(sh,a[...,3]*r,a[...,3]);i=Image.fromarray(a.round().astype('uint8'),'RGBA')
    for w in(1600,800):i.resize((w,round(w*size[1]/size[0])),Image.LANCZOS).save(f'{W}{out}-{w}.webp',quality=84,method=6,alpha_quality=90)
for n,o,s in(('sites','sites',(1600,1120)),('cash','cash',(1600,1600)),('apps-el','apps-el',(1600,1120)),('apps-en','apps-en',(1600,1120))):
    if os.path.exists(O+n+'.png'):prod(n,o,s)
    elif n=='apps-en':prod('apps-el',o,s)
def flat(n,o,w,h,q=82):Image.open(O+n+'.png').convert('RGB').resize((w,h),Image.LANCZOS).save(W+o+'.webp',quality=q,method=6)
for k,w,h in(('d',2200,1210),('p',1080,1500)):
    flat(f'ora-el-{k}',f'oraroute-el-{k}',w,h)
    e=f'{O}ora-en-{k}.png'
    if os.path.exists(e):
        a=Image.open(f'{O}ora-el-{k}.png').convert('RGB');b=Image.open(e).convert('RGB');B=[float(v)for v in open(O+f'box-{k}.txt').read().split()];c=[round(B[0]*a.width)+2,max(0,round(B[1]*a.height)+2),min(a.width,round(B[2]*a.width)-2),round(B[3]*a.height)-2]
        a.paste(b.crop(c),c[:2]);a.save(f'{O}m-en-{k}.png');flat(f'm-en-{k}',f'oraroute-en-{k}',w,h)
    else:flat(f'ora-el-{k}',f'oraroute-en-{k}',w,h)
flat('studio','studio',2400,900)
