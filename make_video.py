"""
مولّد فيديو عمودي بأسلوب الفيديو المرفق:
خلفية زرقاء، شخصية كرتونية بالثوب الأبيض، كلمات عربية تظهر كلمة كلمة داخل مربعات،
شعار/حساب في الزاوية، ونص "AI-generated" في الأسفل.
المخرج: MP4 بدقة 576x1024 و 30 إطار/ثانية.
"""
import subprocess, os, sys, shutil
from PIL import Image, ImageDraw, ImageFont
import arabic_reshaper
from bidi.algorithm import get_display

W, H, FPS = 576, 1024, 30
BG = (22, 92, 190)          # أزرق الخلفية
BOX = (20, 20, 20)          # صندوق الكلمات
WHITE = (255, 255, 255)
FONT = os.environ.get("ARABIC_FONT", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf")

def ar(text):
    """تشكيل الحروف العربية وترتيبها من اليمين لليسار"""
    return get_display(arabic_reshaper.reshape(text))

def font(size):
    return ImageFont.truetype(FONT, size)

def draw_character(d, x, y):
    """شخصية بسيطة: رأس، لحية، ثوب أبيض"""
    d.ellipse([x+35, y, x+115, y+80], fill=(224, 172, 130))          # الرأس
    d.chord([x+30, y+5, x+120, y+70], 180, 360, fill=(30, 25, 20))   # الشعر
    d.pieslice([x+45, y+55, x+105, y+105], 0, 180, fill=(30, 25, 20))  # اللحية
    d.rounded_rectangle([x+20, y+85, x+130, y+330], radius=30, fill=WHITE)  # الثوب
    d.rectangle([x+30, y+330, x+52, y+380], fill=(200, 200, 200))    # الساق
    d.rectangle([x+98, y+330, x+120, y+380], fill=(200, 200, 200))

def frame(words, shown, t):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # شخصية بحركة تنفس بسيطة
    bob = int(4 * ((t * 2) % 1))
    draw_character(d, 200, 520 - bob)
    # كلمات تظهر واحدة تلو الأخرى داخل مربعات
    y = 180
    for i, w in enumerate(words[:shown]):
        f = font(54)
        text = ar(w)
        bbox = d.textbbox((0, 0), text, font=f)
        tw, th = bbox[2]-bbox[0], bbox[3]-bbox[1]
        pad = 18
        x = (W - tw)//2
        d.rounded_rectangle([x-pad, y-pad, x+tw+pad, y+th+pad], radius=10, fill=BOX)
        d.text((x, y), text, font=f, fill=WHITE)
        y += th + pad*2 + 22
    # الحساب في الزاوية والنص السفلي
    d.text((W-170, H-120), "@your_channel", font=font(20), fill=WHITE)
    d.text((22, H-60), "AI-generated", font=font(18), fill=(200, 220, 255))
    return img

def render(words, out="out.mp4", seconds_per_word=0.9, tail=2.0):
    tmp = "frames"
    shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
    total = len(words)*seconds_per_word + tail
    n = int(total*FPS)
    for i in range(n):
        t = i / FPS
        shown = min(len(words), int(t // seconds_per_word) + 1)
        frame(words, shown, t).save(f"{tmp}/{i:05d}.png")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(FPS),
                    "-i", f"{tmp}/%05d.png", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", out], check=True)
    shutil.rmtree(tmp)
    print("تم إنشاء:", out)

if __name__ == "__main__":
    text = " ".join(sys.argv[1:]) or "لا تسيء الظن"
    render(text.split(), out="output.mp4")
