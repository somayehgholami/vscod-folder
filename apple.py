import cv2
import matplotlib.pyplot as plt
img_bgr = cv2.imread("apple.jpg")
img_rgb = cv2.cvtColor (img_bgr,cv2.COLOR_BGR2RGB)
plt.imshow(img_rgb)
plt.axis("off")
plt.show()