import imutils  # Resize
import cv2

# Define color range for detection
redLower = (58, 95, 80)
redUpper = (147, 255, 255)

# Initialize camera
camera = cv2.VideoCapture(0)

# Check if the camera opened successfully
if not camera.isOpened():
    print("Error: Could not open camera.")
    exit()

while True:
    grabbed, frame = camera.read()  # Read the frame

    # Check if the frame was successfully captured
    if not grabbed or frame is None:
        print("Error: Could not read frame from camera.")
        continue

    frame = imutils.resize(frame, width=1000)  # Resize
    blurred = cv2.GaussianBlur(frame, (11, 11), 0)
    hsv = cv2.cvtColor(blurred, cv2.COLOR_BGR2HSV)

    # Mask the selected color
    mask = cv2.inRange(hsv, redLower, redUpper)
    mask = cv2.erode(mask, None, iterations=2)
    mask = cv2.dilate(mask, None, iterations=2)

    # Find contours
    cnts = cv2.findContours(mask.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)[-2]
    center = None

    if len(cnts) > 0:
        c = max(cnts, key=cv2.contourArea)
        ((x, y), radius) = cv2.minEnclosingCircle(c)
        M = cv2.moments(c)

        # Ensure division by zero doesn't occur
        if M["m00"] != 0:
            center = (int(M["m10"] / M["m00"]), int(M["m01"] / M["m00"]))

            if radius > 10:
                cv2.circle(frame, (int(x), int(y)), int(radius), (0, 255, 255), 2)
                cv2.circle(frame, center, 5, (0, 0, 255), -1)

                # Determine direction based on position
                if radius > 250:
                    print("Stop")
                else:
                    if center[0] < 150:
                        print("Right")
                    elif center[0] > 450:
                        print("Left")
                    elif radius < 250:
                        print("Front")
                    else:
                        print("Stop")

    # Show the frame
    cv2.imshow("Frame", frame)

    # Exit loop when 'q' is pressed
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break

# Release resources
camera.release()
cv2.destroyAllWindows()
