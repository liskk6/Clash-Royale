import cv2

PATH = "video_frames"

img = cv2.imread(PATH+"/frame106.jpg")

time = cv2.selectROI("Frame",img)
my_cards = cv2.selectROI("Frame",img)
next_card =  cv2.selectROI("Frame",img)

print(time)