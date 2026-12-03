# مولّد فيديوهات عربية بأسلوب كرتوني عمودي

## التشغيل محلياً
```bash
pip install -r requirements.txt
python make_video.py "لا تسيء الظن" "صاحبك تأخر عليك"
```
الناتج: `output.mp4` بدقة 576x1024.

يتطلب تثبيت ffmpeg، وخط عربي اختياري عبر متغير البيئة `ARABIC_FONT`.
[شاهد الفيديو](output.mp4)
