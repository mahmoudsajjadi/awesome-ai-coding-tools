"""Optional: pip install Pillow; python scripts/growth/social_card.py"""
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
root=Path(__file__).resolve().parents[2];out=root/'docs/growth/social-card.png';im=Image.new('RGB',(1280,640),'#0b1220');d=ImageDraw.Draw(im)
def font(size,bold=False):
    names=['DejaVuSans-Bold.ttf','Arial Bold.ttf','arialbd.ttf'] if bold else ['DejaVuSans.ttf','Arial.ttf','arial.ttf']
    for n in names:
        try:return ImageFont.truetype(n,size)
        except OSError:pass
    return ImageFont.load_default(size=size)
d.rounded_rectangle((43,43,1237,597),radius=30,outline='#34435a',width=3)
d.text((88,90),'OPEN CATALOG  /  LOCAL + CLOUD',font=font(28,True),fill='#8ee6c5');d.text((88,169),'Find your AI',font=font(78,True),fill='#eef3fa');d.text((88,257),'coding stack.',font=font(78,True),fill='#eef3fa');d.text((91,382),'Compare agents, editors & local models.',font=font(31),fill='#b3c2d6');d.text((91,429),'Estimate GPU memory. Choose with evidence.',font=font(31),fill='#b3c2d6');d.rounded_rectangle((90,508,511,560),radius=12,fill='#8ee6c5');d.text((110,518),'OPEN-SOURCE DEVELOPER GUIDE',font=font(20,True),fill='#0b1220');im.save(out)
