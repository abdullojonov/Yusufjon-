import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
from PIL import Image,ImageFilter,ImageOps
U=D+'photos/'; O=D
P={'c1':('dbe2ef62',(6,6,1173,1158)),'c3':('680f25a8',(4,4,1175,882)),'c4':('cf0756df',(4,4,1175,800)),'c5':('780fd9bf',(4,4,1175,888)),'c6':('e0a9b8b8',(4,4,1175,806)),'c7':('06694151',(4,4,1154,712)),'c8':('1bfc177c',(3,3,699,1259))}
for k,(f,b) in P.items():
    im=Image.open(U+f+'-image.jpg').convert('RGB').crop(b)
    im=im.filter(ImageFilter.GaussianBlur(.45)).resize((im.width*2,im.height*2),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2))
    im.save(O+k+'.jpg',quality=93); print(k,im.size)
