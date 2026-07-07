from pydantic import BaseModel

class PlantCreate(BaseModel):
    name: str
    scientific_name: str
    medicinal_use: str


class PlantResponse(PlantCreate):
    id: int

    class Config:
        from_attributes = True