
# 1. وارد کردن کتابخانه ها
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 2. خواندن تصویر
image = cv2.imread("apple.jpg")

# 3. تبدیل تصویر رنگی به خاکستری
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 4. تبدیل تصویر به اعداد اعشاری و نرمال سازی
gray = gray.astype(np.float32) / 255.0

# 5. تعیین مشخصات نویز گاوسی
mean = 0
sigma = 0.2

# 6. تولید نویز تصادفی
noise = np.random.normal(mean, sigma, gray.shape)

# 7. اعمال نویز اسپکل
noisy = gray + gray * noise

# 8. محدود کردن مقادیر بین صفر و یک
noisy = np.clip(noisy, 0, 1)

# 9. تبدیل تصویر نویزی به اعداد صحیح 0 تا 255
noisy = (noisy * 255).astype(np.uint8)

# 10. اعمال فیلتر میانگین
average = cv2.blur(noisy, (3, 3))

# 11. اعمال فیلتر گاوسی
gaussian = cv2.GaussianBlur(noisy, (3, 3), 0)

# 12. اعمال فیلتر میانه
median = cv2.medianBlur(noisy, 3)

# 13. اعمال فیلتر دوطرفه
bilateral = cv2.bilateralFilter(noisy, 9, 75, 75)

# 14. تبدیل تصویر اصلی به اعداد صحیح 0 تا 255
original = (gray * 255).astype(np.uint8)

# 15. نمایش تصاویر با متپلاتلیب
plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.imshow(original, cmap='gray')
plt.title("Original")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(noisy, cmap='gray')
plt.title("Speckle Noise")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(average, cmap='gray')
plt.title("Average Filter")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(gaussian, cmap='gray')
plt.title("Gaussian Filter")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(median, cmap='gray')
plt.title("Median Filter")
plt.axis("off")

plt.subplot(2, 3, 6)
plt.imshow(bilateral, cmap='gray')
plt.title("Bilateral Filter")
plt.axis("off")

# 16. مرتب کردن فاصله تصاویر
plt.tight_layout()

# 17. نمایش همه تصاویر
plt.show()

# 18. ذخیره تصویر نویزی
cv2.imwrite("speckle_noise.jpg", noisy)
