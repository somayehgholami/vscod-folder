import numpy as np
import cv2
import matplotlib.pyplot as plt
img=np.random .randint(100,150,(200,200), dtype = np.uint8)
cv2.imwrite("test_low_contrast.jpg",img)
print("عکس تست ساخته شد ")
img = cv2.imread("test_low_contrast.jpg",cv2.IMREAD_GRAYSCALE)
print ("ابعاد عکس:",img.shape)
print ("کمینه روشنایی:",img.min())
print ("بیشینه روشنایی:",img.max())
eq_img=cv2.equalizeHist(img)
print ("---قبل از متعادلسازی ---")
print("کمینه:",img.min(),"بیشینه:",img.max())
print("---بعد از متعادل سازی ")
print("کمینه :",eq_img,"بیشینه:",eq_img)
plt.figure (figsize=(10,4))
plt.subplot(1,2,1)
plt.imshow(img,cmap='gray',vmin=0,vmax=255)
plt.title("original(low Contrast)")
plt.axis('off')
plt.subplot(1,2,2)
plt.imshow(eq_img,cmap='gray', vmin=0 ,vmax = 255)
plt.title("Equarlized (High Contrast)")
plt.axis('off')
plt.tight_layout()
plt.savefig("output/histogram.png",dpi=150)
plt.show()


