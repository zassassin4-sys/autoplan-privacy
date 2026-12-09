from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math

W,H = 1024,500
F = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"

# background: dark navy gradient + glow
base = Image.new("RGB",(W,H),(8,13,24))
d = ImageDraw.Draw(base)
for y in range(H):
    t = y/(H-1)
    c = (int(8+16*t), int(13+22*t), int(24+38*t))
    d.line([(0,y),(W,y)], fill=c)

# radial glow behind icon
glow = Image.new("RGB",(W,H),(0,0,0))
gd = ImageDraw.Draw(glow)
gd.ellipse([-160,-160,420,420], fill=(30,90,200))
gd.ellipse([520,-220,1180,300], fill=(18,50,120))
glow = glow.filter(ImageFilter.GaussianBlur(120))
base = Image.blend(base, Image.blend(base, glow, 0.55), 0.9)

img = base.copy()

# icon
icon = Image.open("/workspace/downloads/autoplan-playstore-icon-512.png").convert("RGBA")
isize = 300
icon = icon.resize((isize,isize), Image.LANCZOS)
# rounded mask for icon
mask = Image.new("L",(isize,isize),0)
ImageDraw.Draw(mask).rounded_rectangle([0,0,isize-1,isize-1], radius=68, fill=255)
img.paste(icon,(72,100),mask)

d = ImageDraw.Draw(img)
f_title = ImageFont.truetype(F,74)
f_sub   = ImageFont.truetype(F,30)
f_pill  = ImageFont.truetype(F,24)

# title
d.text((412,120),"AutoPlan", font=f_title, fill=(255,255,255), stroke_width=1, stroke_fill=(255,255,255))
# subtitle
d.text((414,222),"알림을 읽어 캘린더에 자동 등록", font=f_sub, fill=(176,196,230))
# pill
label = "카톡 · 문자 · 메신저  →  구글 캘린더"
tw = d.textlength(label, font=f_pill)
d.rounded_rectangle([414,290,414+tw+56,290+58], radius=29, fill=(37,99,235))
d.text((442,304), label, font=f_pill, fill=(255,255,255))
# bottom accent line
d.line([(414,392),(414+tw+56,392)], fill=(245,200,120), width=3)

img.save("/workspace/downloads/autoplan-feature-1024x500.png")
print("ok", img.size)
