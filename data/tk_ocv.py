import cv2

# Initialize the webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    raise IOError("Cannot open webcam")

# Counter for saved images
img_counter = 0

while True:
    # Read a frame from the live feed
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    # Display the frame in a window named "Webcam"
    cv2.imshow("Webcam - Press SPACE to capture, 'q' to quit", frame)

    # Wait for a key press (waits 1ms)
    k = cv2.waitKey(1)

    if k % 256 == 27 or k == ord('q'):
        # 'q' or ESC key was pressed
        print("Quitting...")
        break
    elif k % 256 == 32:
        # SPACE key was pressed
        img_name = f"photo_{img_counter}.jpg"
        cv2.imwrite(img_name, frame)
        print(f"{img_name} saved!")
        img_counter += 1

# Release the camera and close the window
cap.release()
cv2.destroyAllWindows()