from pydantic import BaseModel

class PlateResponse(BaseModel):
    plate_number: str