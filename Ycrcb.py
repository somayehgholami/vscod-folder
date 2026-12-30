
import cv2
import matplotlib.pyplot as plt

# خواندن تصویر
image = cv2.imread("apple.jpg")

# تبدیل BGR به RGB
rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# تبدیل RGB به YCrCb
ycrcb_image = cv2.cvtColor(rgb_image, cv2.COLOR_RGB2YCrCb)

# جدا کردن کانال‌ها
Y, Cr, Cb = cv2.split(ycrcb_image)

# نمایش تصاویر
plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.imshow(rgb_image)
plt.title("Original RGB")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(Y, cmap="gray")
plt.title("Y Channel")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(Cr, cmap="gray")
plt.title("Cr Channel")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(Cb, cmap="gray")
plt.title("Cb Channel")
plt.axis("off")

plt.tight_layout()
plt.show()
