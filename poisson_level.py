import numpy as np
import matplotlib.pyplot as plt

# 1. ساخت تصویر با سه سطح روشنایی
image = np.zeros((200, 300), dtype=np.uint8)

image[:, 0:100] = 25       # قسمت تاریک
image[:, 100:200] = 100    # قسمت متوسط
image[:, 200:300] = 225    # قسمت روشن

# 2. تبدیل به عدد اعشاری
image_float = image.astype(np.float32)

# 3. افزودن نویز پواسون
noisy = np.random.poisson(image_float)

# 4. محدود کردن مقادیر به بازه صفر تا 255
noisy = np.clip(noisy, 0, 255).astype(np.uint8)

# 5. نمایش تصاویر
plt.figure(figsize=(12, 5))

plt.subplot(1, 2, 1)
plt.imshow(image, cmap="gray", vmin=0, vmax=255)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 2, 2)
plt.imshow(noisy, cmap="gray", vmin=0, vmax=255)
plt.title("Poisson Noise")
plt.axis("off")

plt.tight_layout()
plt.show()

# 6. محاسبه انحراف معیار نویز در هر قسمت
print("Dark:", np.std(noisy[:, 0:100]))
print("Medium:", np.std(noisy[:, 100:200]))
print("Bright:", np.std(noisy[:, 200:300]))