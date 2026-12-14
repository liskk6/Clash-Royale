import os

import cv2

video = cv2.VideoCapture("../video/2026-12-14 22-38-13.mkv")

PATH = "video_frames"

try:
    os.mkdir(PATH)
except FileExistsError:
    print("Directory is already exists")

FRAME = 0
SAVED_COUNT = 0
while video.isOpened():
    success, img = video.read()

    if not success:
        break

    cv2.imshow("Clash Royale", img)

    if FRAME % 8 == 0:
        cv2.imwrite(PATH+"/frame"+str(SAVED_COUNT)+".jpg", img)
        SAVED_COUNT += 1

    FRAME += 1

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

(x, y, weight, height) = cv2.selectROI("Frame", PATH+"/frame106.jpg")
video.release()
cv2.destroyAllWindows()