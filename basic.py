import cv2

frameWidth = 640
frameHeight = 100


cap = cv2.VideoCapture('sample-3.mp4')

# cap.set(3,frameWidth)
# cap.set(4,frameHeight)

while True:
    sucess , img =cap.read()
    img =cv2.resize(img,(frameWidth,frameHeight))
    cv2.imshow('video', img)


    if cv2.waitKey(1) & 0xFF== ord('q'):
        break









# img = cv2.imread('lena.png')


# cv2.imshow('lena image', img)

# cv2.waitKey(0)