from sqlalchemy.orm import Session
import models
import schemas


def get_plants(db: Session):
    return db.query(models.Plant).all()


def get_plant(db: Session, plant_id: int):
    return db.query(models.Plant).filter(models.Plant.id == plant_id).first()

def create_plant(db: Session, plant: schemas.PlantCreate):
    db_plant = models.Plant(
        name=plant.name,
        scientific_name=plant.scientific_name,
        medicinal_use=plant.medicinal_use,
    )

    db.add(db_plant)
    db.commit()
    db.refresh(db_plant)

    return db_plant

def update_plant(db: Session, plant_id: int, plant: schemas.PlantCreate):
    db_plant = db.query(models.Plant).filter(models.Plant.id == plant_id).first()

    if db_plant:
        db_plant.name = plant.name
        db_plant.scientific_name = plant.scientific_name
        db_plant.medicinal_use = plant.medicinal_use

        db.commit()
        db.refresh(db_plant)

    return db_plant

def delete_plant(db: Session, plant_id: int):
    plant = db.query(models.Plant).filter(models.Plant.id == plant_id).first()

    if plant:
        db.delete(plant)
        db.commit()

    return plant