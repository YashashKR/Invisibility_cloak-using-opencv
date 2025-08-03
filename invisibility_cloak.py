# invisibility_cloak.py
import cv2
import numpy as np
import time

# Start capturing video from webcam
cap = cv2.VideoCapture(0)

# Allow the camera to warm up
print("Capturing background in 3 seconds. Please stay still.")
time.sleep(3)

# Capture the background frame (assume the cloak is not in frame)
for i in range(30):
    ret, background = cap.read()
background = np.flip(background, axis=1)  # Flip for natural viewing

print("Background captured. You can now wear the cloak.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame = np.flip(frame, axis=1)  # Mirror the image

    # Convert current frame from BGR to HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Define HSV range for detecting red color
    lower_red1 = np.array([0, 120, 70])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([170, 120, 70])
    upper_red2 = np.array([180, 255, 255])

    # Create masks to detect red
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    red_mask = mask1 + mask2

    # Refine mask using morphological operations
    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    red_mask = cv2.morphologyEx(red_mask, cv2.MORPH_DILATE, np.ones((3, 3), np.uint8))

    # Inverse mask for parts that are not red
    inverse_mask = cv2.bitwise_not(red_mask)

    # Segment out the cloak (red part)
    cloak_area = cv2.bitwise_and(background, background, mask=red_mask)

    # Segment the rest of the image where cloak is not present
    non_cloak_area = cv2.bitwise_and(frame, frame, mask=inverse_mask)

    # Combine both to get the final output
    final_output = cv2.addWeighted(cloak_area, 1, non_cloak_area, 1, 0)

    window_name = 'Invisibility Cloak - Press ESC to Exit'
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.setWindowProperty(window_name, cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)
    cv2.imshow(window_name, final_output)

    # Break loop on ESC key
    if cv2.waitKey(1) == 27:
        break

cap.release()
cv2.destroyAllWindows()



