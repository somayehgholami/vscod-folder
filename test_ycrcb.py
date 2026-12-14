import cv2
import matplotlib.pyplot as plt
#خواندن تصویرسیب
bgr_image=cv2.imread("apple3.jpg")
#تبدیل به RGB 
rgb_image =cv2.cvtColor(bgr_image,cv2.COLOR_BGR2RGB)
#تبدیل بهYCrCb
ycrcb_image = cv2.cvtColor(rgb_image,cv2.COLOR_RGB2YCrCb)
#جداکردن کانال ها 
Y,Cr,Cb = cv2.split(ycrcb_image)
#نمایش تصاویر 
plt.figure(figsize=(10,8))
#عکس اصلی رو در قسمت اول از صفحه ای که ساخته شده نشان بدم 
plt.subplot(2,2,1)
plt.imshow(rgb_image)
plt.title("Orginal image")
plt.axis("off")
#نمایش کانال Y
plt.subplot(2,2,2)
plt.imshow(Y,cmap="gray")
plt.title("Y chanel")
plt.axis("off")
#نمایش کانال Cr
plt.subplot(2,2,3)
plt.imshow(Cr,cmap="gray")
plt.title("Cr chanle")
plt.axis("off")
#نمایش کانال Cb
plt.subplot(2,2,4)
plt.imshow(Cb,cmap="gray")
plt.title("Cb chanle")
plt.axis("off")

plt.tight_layout
plt.show()