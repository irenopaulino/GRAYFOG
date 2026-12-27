from cabeca import *;from PIL import Image
h=lambda c:[int(c[i:i+2],16) for i in(0,2,4)]
PAL={1:['000000','3b2b28','6f5449','9b7a69','bb9a86'],2:['0d0e11','171416','272120','302c2b','47413e'],9:['1b1817','1b1817','272120','302c2b','3d3633']}
def im(mat,T,z=22):
    o=np.zeros(mat.shape+(3,),np.uint8);o[:]=(62,75,80)
    for m in PAL:
        for t in range(5):o[(mat==m)&(T==t)]=h(PAL[m][t])
    return Image.fromarray(o[0:20,5:25]).resize((20*z,20*z),0)
if __name__=='__main__':
    c=Image.new('RGB',(1350,450))
    for i,y in enumerate((4,18,32)):c.paste(im(*pinta(0,y)[:2]),(i*450,0))
    c.save('v.png')
