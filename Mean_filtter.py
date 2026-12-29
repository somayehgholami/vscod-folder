import cv2
import numpy as np
import matplotlib.pyplot as plt
#خواندن تصویر 
image = cv2.imread("image.jpg")
#تبدبل تصویر به خاکستری 
gray = cv2.cvtColor ( image,cv2.COLOR_BGR2GRAY)
#تبدبل تصویر به اعشار 
gray = gray.astype(np.float32)
#ایجاد نویز گاوسی
mean = 0
sigma = 50
noise = np.random.normal(mean,sigma,gray.shape)
#اضافه کردن نویز به تصویر
noisy = noise + gray 
#محدود کردن مقادیر بین 0تا255
noisy = np.clip(noisy,0,255)
#تبدیل به عدد صحیح
noisy = noisy.astype(np.uint8)
#اعمال فیلتر میانگین با ماسک (3*3)

filtter_3 = cv2.blur( noisy , (3,3) )

#اعمال فیلتر میانگین با ماسک (5*5)

filtter_5 = cv2.blur(noisy,(5,5))

#اعمال فیلتر میانگین با ماسک (7*7)

filtter_7 = cv2.blur(noisy,(7,7))
#نمایش همه تصاویر
plt.figure(figsize = (12,8))

plt.subplot(2,3,1)

plt.imshow(gray,cmap="gray")
plt.title("original Image")
plt.axis("off")

plt.subplot(2,3,2)
plt.imshow(noisy,cmap="gray")
plt.title("Gussian Noise")
plt.axis("off")

plt.subplot(2,3,3)
plt.imshow(filtter_3,cmap="gray")
plt.title("Mean filtter_3*3")
plt.axis("off")

plt.subplot(2,3,4)
plt.imshow(filtter_5,cmap="gray")
plt.title("Mean filtter_5*5")
plt.axis("off")

plt.subplot(2,3,5)
plt.imshow(filtter_7,cmap="gray")
plt.title("Mean filtter_7*7")
plt.axis("off")


plt.tight_layout()
plt.show()





