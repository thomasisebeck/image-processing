import cv2 as cv
import numpy as np 
import matplotlib.pyplot as plt 
import os 

# return the negative variance 
# def otsu_objective(): 
    # 

def otsuThresh(currThreshK, path): 

    # read as greyscale image 
    root = os.getcwd();
    impath = os.path.join(root, *path);
    imGrey = cv.imread(impath, cv.IMREAD_GRAYSCALE);

    print('grey')
    print(imGrey)

    print('getting the grey')

    # plot the image 
    plt.figure()
    plt.subplot(131)
    plt.imshow(imGrey, cmap='gray')
    plt.title('gray')

    # Display the Matplotlib window
    plt.subplot(132)

    # threshold the image 
    maxVal = 255
    _,imgThresh = cv.threshold(imGrey, currThreshK, maxVal, cv.THRESH_BINARY)

    # show that image that was thresholded 
    plt.imshow(imgThresh, cmap='gray')
    plt.title('global')
    plt.show()


if __name__ == '__main__':
    threshValuesK = [3, 5, 7, 9 ,11, 12]

    datasets = [ {
        "name": "BDS500",
        "images": [
            "img1.png",
#           "img2.png",
#           "img3.png",
#           "img4.png",
#           "img5.png",
#           "img6.png",
#           "img7.png",
#           "img8.png",
#           "img9.png",
#           "img10.png"
            ]
        },
#       {
#           "name": "CHAOS_DATA",
#           "images": [
#           "IMG-0003-00010.png",
#           "IMG-0004-00010.png",
#           "IMG-0006-00010.png",
#           "IMG-0010-00010.png",
#           "IMG-0011-00010.png",
#           "IMG-0012-00010.png",
#           "IMG-0016-00010.png",
#           "IMG-0017-00010.png",
#           "IMG-0020-00010.png",
#           "IMG-0022-00010.png",
#           "IMG-0028-00010.png",
#           "IMG-0040-00010.png",
#           "IMG-0052-00010.png",
#           "IMG-0058-00010.png",
#           "IMG-0082-00010.png"
#           ]
#       },
    ]

    for dataset in datasets:
        for image in dataset["images"]:
            path = ['datasets', dataset["name"], image]
            print(f"Loading from path array: {path}")
            otsuThresh(threshValuesK[0], path)





