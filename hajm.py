
import cv2

# خواندن تصویر سیب
image = cv2.imread("apple.jpg")

# بررسی بارگذاری تصویر
if image is None:
    print("تصویر پیدا نشد!")
else:
    # دریافت ابعاد تصویر
    height, width, channels = image.shape

    # محاسبه حجم خام بر حسب بایت
    raw_size = height * width * channels

    # تبدیل بایت به کیلوبایت
    raw_size_kb = raw_size / 1024

    # تبدیل بایت به مگابایت
    raw_size_mb = raw_size / (1024 * 1024)

    print("عرض تصویر:", width)
    print("ارتفاع تصویر:", height)
    print("تعداد کانال رنگی:", channels)
    print("حجم خام تصویر:", raw_size, "Bytes")
    print("حجم خام تصویر:", raw_size_kb, "KB")
    print("حجم خام تصویر:", raw_size_mb, "MB")
