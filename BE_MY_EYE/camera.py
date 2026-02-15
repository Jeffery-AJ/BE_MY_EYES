import cv2

def capture_image():
    cap = cv2.VideoCapture(0)
    ret, frame = cap.read()
    cap.release()

    if not ret:
        raise Exception("Camera not accessible")

    image_path = "captured.jpg"
    cv2.imwrite(image_path, frame)
    return image_path
