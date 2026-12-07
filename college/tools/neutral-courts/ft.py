from PIL import Image, ImageDraw, ImageFont
import sys
def word(text, path, axes=None, shear=0.0, px=100):
    f=ImageFont.truetype(path,px)
    if axes: f.set_variation_by_axes(axes)
    im=Image.new('RGBA',(int(px*len(text)*1.3),int(px*1.6)),(0,0,0,0)); d=ImageDraw.Draw(im); d.text((px*0.5,px*0.1),text,font=f,fill='white')
    if shear:
        im=im.transform(im.size,Image.AFFINE,(1,shear,-shear*im.height*0.5,0,1,0),Image.BICUBIC)
    return im.crop(im.getbbox())
if __name__=='__main__':
    ref=Image.open('/tmp/refs/ff26-HDiLuHcXIAE773S.jpg').crop((360,520,720,560)).resize((1080,120))
    out=Image.new('RGB',(1080,480),(15,27,40)); out.paste(ref,(0,0))
    y=130
    for im in [word('INDIANAPOLIS','/tmp/fonts/Unbounded.ttf',[900],0.3),word('INDIANAPOLIS','/tmp/fonts/DelaGothic.ttf',None,0.3)]:
        im=im.resize((1020,int(im.height*(1020/im.width)))); out.paste(im,(30,y),im); y+=im.height+20
    out.save('fonttest.png')
