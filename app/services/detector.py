from ultralytics import YOLO
import cv2

model = YOLO("app/models/best.pt")

def detect_plate(image_path):

    results = model(image_path)

    image = cv2.imread(image_path)

    for box in results[0].boxes.xyxy:

        x1, y1, x2, y2 = map(int, box)

        plate = image[y1:y2, x1:x2]

        return plate

    return None