from ultralytics import YOLO
import cv2

class FireDetector:
    def __init__(self, model_path):
        # Load file best.pt bạn vừa train xong
        self.model = YOLO(model_path)

    def track_fire(self, frame, conf_threshold=0.4):
        # Sử dụng ByteTrack để theo dấu đám cháy
        results = self.model.track(
            source=frame, 
            conf=conf_threshold, 
            persist=True, 
            tracker="bytetrack.yaml"
        )
        return results