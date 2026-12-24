"""Step 1: show the webcam in a window.

A video is just a fast series of pictures, called "frames".
Later, the hand detector will look at these frames one at a time.
Nothing is recorded or saved.

To stop: click the video window, then press the Q key.
"""

import cv2  # OpenCV, a library for working with images and cameras

# If you see the wrong camera or a black picture, change this to 1 or 2.
CAMERA_NUMBER = 0

camera = cv2.VideoCapture(CAMERA_NUMBER)

if not camera.isOpened():
    raise SystemExit("Could not open the camera. Try another CAMERA_NUMBER.")

try:
    while True:  # repeat until we choose to stop
        # Ask the camera for one picture. "worked" is True if we got one.
        worked, frame = camera.read()
        if not worked:
            print("The camera stopped sending pictures.")
            break

        # A frame is a grid of dots (pixels). Its shape is height, width, colours.
        height, width, colours = frame.shape

        # Draw a green box in the middle. A detector's answer is a box like this:
        # one corner (left, top) and the opposite corner (right, bottom).
        left, top = width // 4, height // 4
        right, bottom = width * 3 // 4, height * 3 // 4
        green = (0, 255, 0)  # OpenCV orders colours as blue, green, red
        cv2.rectangle(frame, (left, top), (right, bottom), green, 2)
        cv2.putText(frame, "put your hand here", (left, top - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, green, 2)

        cv2.imshow("Webcam", frame)

        # Wait 1 millisecond for a key press, and stop if it was Q.
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    # Always switch the camera off and close the window.
    camera.release()
    cv2.destroyAllWindows()
