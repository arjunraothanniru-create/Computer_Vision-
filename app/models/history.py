from pydantic import BaseModel

class DetectionHistory(BaseModel):
    image_name: str
    plate_number: str
    timestamp: str