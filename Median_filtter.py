
import cv2
import numpy as np
import matplotlib.pyplot as plt

# 1. خواندن تصویر
image = cv2.imread('image.jpg', 0)

# 2. تابع ایجاد نویز نمک و فلفل
def salt_pepper_noise(image, noise_amount):

    noisy = image.copy()

    noise = np.random.random(image.shape)

    # نویز فلفل (سیاه)
    noisy[noise < noise_amount / 2] = 0

    # نویز نمک (سفید)
    noisy[noise > 1 - noise_amount / 2] = 255

    return noisy


# 3. ایجاد سه شدت مختلف نویز
noisy_5 = salt_pepper_noise(image, 0.05)
noisy_10 = salt_pepper_noise(image, 0.10)
noisy_20 = salt_pepper_noise(image, 0.20)


# 4. اعمال فیلتر میانه
filter_5_3 = cv2.medianBlur(noisy_5, 3)
filter_5_5 = cv2.medianBlur(noisy_5, 5)
filter_5_7 = cv2.medianBlur(noisy_5, 7)

filter_10_3 = cv2.medianBlur(noisy_10, 3)
filter_10_5 = cv2.medianBlur(noisy_10, 5)
filter_10_7 = cv2.medianBlur(noisy_10, 7)

filter_20_3 = cv2.medianBlur(noisy_20, 3)
filter_20_5 = cv2.medianBlur(noisy_20, 5)
filter_20_7 = cv2.medianBlur(noisy_20, 7)


# 5. نمایش تصاویر در یک پنجره
images = [
    image,
    noisy_5, filter_5_3, filter_5_5, filter_5_7,
    noisy_10, filter_10_3, filter_10_5, filter_10_7,
    noisy_20, filter_20_3, filter_20_5, filter_20_7
]

titles = [
    'Original',
    'Noise 5%', 'Median 3x3', 'Median 5x5', 'Median 7x7',
    'Noise 10%', 'Median 3x3', 'Median 5x5', 'Median 7x7',
    'Noise 20%', 'Median 3x3', 'Median 5x5', 'Median 7x7'
]

plt.figure(figsize=(15, 15))

for i in range(len(images)):
    plt.subplot(4, 4, i + 1)
    plt.imshow(images[i], cmap='gray')
    plt.title(titles[i])
    plt.axis('off')

plt.tight_layout()
plt.show()
