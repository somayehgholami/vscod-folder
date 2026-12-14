import cv2 
import matplotlib.pyplot as plt 

img_bgr=cv2.imread("apple.jpg")

img_hsv = cv2.cvtColor(img_bgr,cv2.COLOR_BGR2HSV)

h,s,v=cv2.split(img_hsv)

plt.figure(figsize=(10,8))

plt.subplot(2,2,1)
plt.imshow(cv2.cvtColor(img_bgr,cv2.COLOR_BGR2RGB))
plt.title("original(RGB)")
plt.axis("off")

plt.subplot(2,2,2)
plt.imshow(h,cmap="gray")
plt.title("HUE(H)")
plt.axis("off")

plt.subplot(2,2,3)
plt.imshow(s,cmap="gray")
plt.title("Saturation(S)")
plt.axis("off")

plt.subplot(2,2,4)
plt.imshow(v,cmap="gray")
plt.title("Value(V)")
plt.axis("off")

plt.tight_layout()
plt.show()