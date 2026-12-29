
import cv2
from tkinter import Tk, filedialog

# Open file selection window
root = Tk()
root.withdraw()

# Select an image from files
image_path = filedialog.askopenfilename(
    title="Select an Image",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
)

# Read the image
img = cv2.imread(image_path)

# Convert image into grayscale
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Display original image
cv2.imshow("Original Image", img)

# Display grayscale image
cv2.imshow("Grayscale Image", gray_img)

# Wait and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()
