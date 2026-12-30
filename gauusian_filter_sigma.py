
# 1. وارد کردن کتابخانه ها
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 2. خواندن تصویر اصلی
image = cv2.imread("girl.jpg")

# 3. تبدیل تصویر از BGR به RGB
image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# 4. تبدیل تصویر به عدد اعشاری
image_float = image.astype(np.float32)

# 5. ایجاد نویز گاوسی
noise = np.random.normal(0, 20, image.shape)

# 6. اضافه کردن نویز به تصویر
noisy_image = image_float + noise

# 7. محدود کردن مقادیر بین صفر و 255
noisy_image = np.clip(noisy_image, 0, 255)

# 8. تبدیل تصویر به عدد صحیح
noisy_image = noisy_image.astype(np.uint8)

# 9. تعیین مقادیر مختلف سیگما
sigmas = [0.5, 1, 2, 3]

# 10. ایجاد پنجره نمایش
plt.figure(figsize=(12, 8))

# 11. نمایش تصویر اصلی
plt.subplot(2, 3, 1)
plt.imshow(image)
plt.title("Original Image")
plt.axis("off")

# 12. نمایش تصویر نویزی
plt.subplot(2, 3, 2)
plt.imshow(noisy_image)
plt.title("Gaussian Noise")
plt.axis("off")

# 13. اعمال فیلتر گاوسی با سیگماهای مختلف
for i, s in enumerate(sigmas):

    filtered = cv2.GaussianBlur(
        noisy_image,
        (7, 7),
        sigmaX=s
    )

    # 14. نمایش تصویر فیلترشده
    plt.subplot(2, 3, i + 3)
    plt.imshow(filtered)
    plt.title("Sigma = " + str(s))
    plt.axis("off")

# 15. نمایش همه تصاویر
plt.tight_layout()
plt.show()
