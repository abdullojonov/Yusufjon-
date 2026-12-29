import os;D=os.path.dirname(os.path.abspath(__file__))+'/'
from PIL import Image,ImageFilter
# C1 (watermark) and C2 (a coyote) are replaced by drawings
P={'c3':((4,4,1154,929),2),'c4':((400,515,1170,948),2.6),'c5':((4,4,1175,797),2),'c6':((3,3,1176,627),2),'c7':((40,385,1170,1018),2),'c8':((4,4,1175,813),2),'c9':((4,4,1175,851),2)}
for k,(b,z) in P.items():
    im=Image.open(D+'photos/'+k+'.jpg').convert('RGB').crop(b)
    im=im.filter(ImageFilter.GaussianBlur(.45)).resize((int(im.width*z),int(im.height*z)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(2.2,70,2)); im.save(D+k+'.jpg',quality=92)
