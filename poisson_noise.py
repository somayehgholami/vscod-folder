import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. خواندن تصویر
image = cv2.imread("images1.jpg")

# 2. تبدیل تصویر رنگی به خاکستری
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 3. تبدیل تصویر به اعداد اعشاری
gray_float = gray.astype(np.float32)

# 4. ایجاد نویز پواسون
noisy = np.random.poisson(gray_float).astype(np.float32)

# 5. تبدیل تصویر نویزی به اعداد صحیح بین صفر تا 255
noisy = np.clip(noisy, 0, 255).astype(np.uint8)

# 6. فیلتر میانگین
mean = cv2.blur(noisy, (3, 3))

# 7. فیلتر گاوسی
gaussian = cv2.GaussianBlur(noisy, (3, 3), 0)

# 8. فیلتر میانه
median = cv2.medianBlur(noisy, 3)

# 9. فیلتر دوطرفه
bilateral = cv2.bilateralFilter(noisy, 9, 50, 50)

# 10. ذخیره تصاویر
cv2.imwrite("poisson_noise.jpg", noisy)
cv2.imwrite("poisson_mean.jpg", mean)
cv2.imwrite("poisson_gaussian.jpg", gaussian)
cv2.imwrite("poisson_median.jpg", median)
cv2.imwrite("poisson_bilateral.jpg", bilateral)

# 11. نمایش شش تصویر در یک پنجره
plt.figure(figsize=(14, 9))

plt.subplot(2, 3, 1)
plt.imshow(gray, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(noisy, cmap="gray")
plt.title("Poisson Noise")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(mean, cmap="gray")
plt.title("Mean Filter")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(gaussian, cmap="gray")
plt.title("Gaussian Filter")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(median, cmap="gray")
plt.title("Median Filter")
plt.axis("off")

plt.subplot(2, 3, 6)
plt.imshow(bilateral, cmap="gray")
plt.title("Bilateral Filter")
plt.axis("off")

plt.tight_layout()
plt.show()
