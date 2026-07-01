import cv2
from capture import ScreenCapture

capture = ScreenCapture("_cc")
while True:

    frame = capture.grab()

    cv2.imshow("Capture", frame)

    if cv2.waitKey(1) == 27:
        break

cv2.destroyAllWindows()