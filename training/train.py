from ultralytics import YOLO

model = YOLO("yolov8n.pt")

model.train(
    data="DATASET/data.yaml",
    epochs=10,
    imgsz=640,
    batch=2,
    workers=0
)