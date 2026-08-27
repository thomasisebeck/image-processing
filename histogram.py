import cv2
import numpy as np
import matplotlib.pyplot as plt

def plot_hist(img) -> None: 
    # 1 column, 256 rows
    # all filled with 0's 
    H = np.zeros(shape=(256, 1))

    # get the shape of the image 
    shp = img.shape

    for i in range(shp[0]): 
        for j in range(shp[1]): 
            # intensity value of that row and col
            pixel_val = img[i, j]
            # increment that bin (number on the histotgram) by 1
            # eg: if pixel value is 128
            # the bin H[128] gets incremented
            H[pixel_val,0] = H[pixel_val,0] + 1

    plt.plot(H)
    plt.show()

# show the image and wait for a keypress
def show_image(name: str, img: np.ndarray) -> None:
    cv2.imshow(name, img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


flower = cv2.imread("flower.jpg")

# resize the image to help the processing 
flower = cv2.resize(flower, (800, 600))
# cv2.imshow('original', flower) # show the image 
# cv2.waitKey(0) # press key 0 to escape

shp = flower.shape
print("Histogram (R,G,B):")
print(shp)

# make it black and white 
# just want the histogram, so no need for colour
flowerGray = cv2.cvtColor(flower, cv2.COLOR_BGR2GRAY)
#show_image('greyscale', flowerGray)

plot_hist(flowerGray)





# 1) compute the histogram 
# 2) iterate though all the threshold values
# 3) find the one that minimises the weighted class variance 
# 4) basically sigma w for the two classes 
# 5) once you have the value, threshold the image with that value 
