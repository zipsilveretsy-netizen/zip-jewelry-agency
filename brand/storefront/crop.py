# crop.py <src> <dst> <center_y_frac> [kind=banner|tile]
import sys; from PIL import Image
src,dst,cy=sys.argv[1],sys.argv[2],float(sys.argv[3]); kind=sys.argv[4] if len(sys.argv)>4 else 'banner'
im=Image.open(src).convert('RGB'); W,H=im.size
if kind=='banner':
    w=W; h=w//4
    if h>H: h=H; w=h*4
    out=(3360,840)
else:
    h=H; w=int(h*1700/1350)
    if w>W: w=W; h=int(w*1350/1700)
    out=(1700,1350)
y0=max(0,min(H-h,int(cy*H-h/2))); x0=(W-w)//2
c=im.crop((x0,y0,x0+w,y0+h)).resize(out,Image.LANCZOS); c.save(dst,quality=92)
c.resize((out[0]//2,out[1]//2)).save(r'C:/Users/Administrator/AppData/Local/Temp/claude/s/718701756736/scratchpad/cs/last_crop.jpg',quality=85)
print(im.size,'->',(x0,y0,w,h),out)
