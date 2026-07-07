from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine, Base
import models

app = FastAPI(title="Medicinal Plant API")

Base.metadata.create_all(bind=engine)


# Create a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "Welcome to the Medicinal Plant API 🚀"}

import schemas
import crud


@app.post("/plants", response_model=schemas.PlantResponse)
def create_plant(
    plant: schemas.PlantCreate,
    db: Session = Depends(get_db)
):
    return crud.create_plant(db, plant)

@app.get("/plants", response_model=list[schemas.PlantResponse])
def get_all_plants(db: Session = Depends(get_db)):
    return crud.get_plants(db)

from fastapi import HTTPException

@app.get("/plants/{plant_id}", response_model=schemas.PlantResponse)
def get_plant(plant_id: int, db: Session = Depends(get_db)):
    plant = crud.get_plant(db, plant_id)

    if plant is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    return plant

@app.put("/plants/{plant_id}", response_model=schemas.PlantResponse)
def update_plant(
    plant_id: int,
    plant: schemas.PlantCreate,
    db: Session = Depends(get_db)
):
    updated = crud.update_plant(db, plant_id, plant)

    if updated is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    return updated

@app.delete("/plants/{plant_id}")
def delete_plant(
    plant_id: int,
    db: Session = Depends(get_db)
):
    deleted = crud.delete_plant(db, plant_id)

    if deleted is None:
        raise HTTPException(status_code=404, detail="Plant not found")

    return {"message": "Plant deleted successfully"}