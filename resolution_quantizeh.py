
# 1. وارد کردن کتابخانه‌ها
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 2. خواندن تصویر سیب
image = cv2.imread("apple.jpg")

# 3. بررسی خواندن تصویر
if image is None:
    print("تصویر سیب پیدا نشد!")
    exit()

# 4. تبدیل تصویر از BGR به RGB
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# 5. دریافت ابعاد تصویر اصلی
height, width, channels = image.shape

print("ابعاد تصویر اصلی:", width, "x", height)

# 6. کاهش رزولوشن به نصف
small_image = cv2.resize(
    image,
    (width // 2, height // 2)
)

# 7. کاهش رزولوشن به یک چهارم
very_small_image = cv2.resize(
    image,
    (width // 4, height // 4)
)

# 8. تعریف تابع کوانتیزه کردن تصویر
def quantize_image(img, bits):

    # تعداد سطوح رنگی
    levels = 2 ** bits

    # فاصله بین سطوح رنگی
    step = 256 / levels

    # کاهش تعداد سطوح رنگی
    result = np.floor(img / step) * step

    return result.astype(np.uint8)

# 9. کوانتیزه کردن تصویر با عمق 8 بیت
image_8bit = quantize_image(image, 8)

# 10. کوانتیزه کردن تصویر با عمق 4 بیت
image_4bit = quantize_image(image, 4)

# 11. کوانتیزه کردن تصویر با عمق 2 بیت
image_2bit = quantize_image(image, 2)

# 12. نمایش تصاویر برای مقایسه
images = [
    image,
    small_image,
    very_small_image,
    image_8bit,
    image_4bit,
    image_2bit
]

titles = [
    "Original Image",
    "Resolution 50%",
    "Resolution 25%",
    "Quantization 8-bit",
    "Quantization 4-bit",
    "Quantization 2-bit"
]

plt.figure(figsize=(12, 8))

for i in range(6):

    plt.subplot(2, 3, i + 1)

    plt.imshow(images[i])

    plt.title(titles[i])

    plt.axis("off")

plt.tight_layout()
plt.show()
