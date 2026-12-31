"""Tuong phan chu tren the trong mo, tren diem nen xau nhat; va tren chinh anh nen."""
import json, sys, glob, numpy as np
from PIL import Image
def L(a): a=np.asarray(a,float)/255; a=np.where(a<=.04045,a/12.92,((a+.055)/1.055)**2.4); return a@[.2126,.7152,.0722]
def h(m): m=m[-6:]; return np.array([int(m[i:i+2],16) for i in (0,2,4)],float)
def c(a,b): a,b=np.maximum(a,b),np.minimum(a,b); return (a+.05)/(b+.05)
for d in sorted(glob.glob(str(__import__('pathlib').Path(__file__).resolve().parents[2]/'themes')+'/*/')):
    for j,p in (('colors.json','background.jpg'),('day.json','day.jpg')):
        try: m=json.load(open(d+j))
        except FileNotFoundError: continue
        r={k:round(float(c(L(h(m[k])),L(h(m[n])))),1) for k,n in (('text','bg'),('textDim','bg'),('textDim','card'),('line','card'))}
        try: a=np.asarray(Image.open(d+p).convert('RGB').resize((320,180)),float)
        except FileNotFoundError: print(d.rstrip('/').rsplit('/',1)[-1],j,r); continue
        t=int(m['cardTranslucent'][1:3],16)/255; the=a*(1-t)+h(m['card'])*t
        r['mo_the']=round(float(c(L(the),L(h(m['textDim']))).min()),1); x=c(L(a),L(h(m['text']))); r['chu_anh_min/5%']=(round(float(x.min()),1),round(float(np.percentile(x,5)),1)); y=c(L(a),L(h(m['textDim']))); r['phu_anh_5%/trai']=(round(float(np.percentile(y,5)),1),round(float(np.percentile(y[:,36:150],5)),1))
        print(d.rstrip('/').rsplit('/',1)[-1],j,r)
