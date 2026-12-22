
# تمرین: افزودن نویز گاوسی و مقایسه چهار فیلتر

# 1. وارد کردن کتابخانه ها
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 2. خواندن تصویر
image = cv2.imread("apple.jpg")

# 3. بررسی خوانده شدن تصویر
if image is None:
    print("Image not found!")
    exit()

# 4. تبدیل تصویر رنگی به خاکستری
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 5. تعیین میانگین و انحراف معیار نویز
mean = 0
sigma = 50


# 6. تولید نویز گاوسی
noise = np.random.normal(mean, sigma, gray.shape)

# 7. تبدیل تصویر به نوع اعشاری
gray_float = gray.astype(np.float32)

# 8. اضافه کردن نویز به تصویر
noisy = gray_float + noise

# 9. محدود کردن مقادیر بین صفر تا 255
noisy = np.clip(noisy, 0, 255)

# 10. تبدیل تصویر به عدد صحیح 8 بیتی
noisy = noisy.astype(np.uint8)


# ---------------------------------
# اجرای چهار فیلتر روی تصویر نویزی
# ---------------------------------

# 11. فیلتر میانگین
average = cv2.blur(noisy, (3, 3))

# 12. فیلتر میانه
median = cv2.medianBlur(noisy, 3)

# 13. فیلتر گاوسی
gaussian = cv2.GaussianBlur(noisy, (5, 5), 0)

# 14. فیلتر دوطرفه
bilateral = cv2.bilateralFilter(noisy, 9, 50, 50)


# ---------------------------------
# نمایش نتایج
# ---------------------------------

plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.imshow(gray, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(noisy, cmap="gray")
plt.title("Gaussian Noise")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(average, cmap="gray")
plt.title("Mean Filter")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(median, cmap="gray")
plt.title("Median Filter")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(gaussian, cmap="gray")
plt.title("Gaussian Filter")
plt.axis("off")

plt.subplot(2, 3, 6)
plt.imshow(bilateral, cmap="gray")
plt.title("Bilateral Filter")
plt.axis("off")

plt.tight_layout()
plt.show()
