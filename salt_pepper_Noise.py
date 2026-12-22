
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. خواندن تصویر
image = cv2.imread("flower.jpg")

# 2. تبدیل تصویر رنگی به خاکستری
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# 3. کپی کردن تصویر
noisy = gray.copy()

# 4. تعیین مقدار نویز (5 درصد)
amount = 0.05

# 5. ساخت ماتریس اعداد تصادفی
random_matrix = np.random.rand(*gray.shape)

# 6. ایجاد نویز فلفل (نقاط سیاه)
noisy[random_matrix < amount / 2] = 0

# 7. ایجاد نویز نمک (نقاط سفید)
noisy[random_matrix > 1 - amount / 2] = 255

# 8. اعمال فیلتر میانگین
mean_filter = cv2.blur(noisy, (3, 3))

# 9. اعمال فیلتر گاوسی
gaussian_filter = cv2.GaussianBlur(noisy, (3, 3), 0)

# 10. اعمال فیلتر میانه
median_filter = cv2.medianBlur(noisy, 3)

# 11. نمایش تصاویر
plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.imshow(gray, cmap="gray")
plt.title("Original Image")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(noisy, cmap="gray")
plt.title("Salt and Pepper Noise")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(mean_filter, cmap="gray")
plt.title("Mean Filter")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(gaussian_filter, cmap="gray")
plt.title("Gaussian Filter")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(median_filter, cmap="gray")
plt.title("Median Filter")
plt.axis("off")

plt.tight_layout()
plt.show()
