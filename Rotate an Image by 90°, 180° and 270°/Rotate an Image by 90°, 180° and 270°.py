
import cv2
from tkinter import Tk, filedialog

root = Tk()
root.withdraw()

path = filedialog.askopenfilename()
img = cv2.imread(path)

r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
r180 = cv2.rotate(img, cv2.ROTATE_180)
r270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

cv2.imshow("Original", img)
cv2.imshow("90 Degrees", r90)
cv2.imshow("180 Degrees", r180)
cv2.imshow("270 Degrees", r270)

cv2.imwrite("rotate90.jpg", r90)
cv2.imwrite("rotate180.jpg", r180)
cv2.imwrite("rotate270.jpg", r270)

cv2.waitKey(0)
cv2.destroyAllWindows()
