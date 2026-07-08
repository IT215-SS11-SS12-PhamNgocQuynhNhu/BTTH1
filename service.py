from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException
from model import ParkingCreate, Parking

def create_parking(parking: ParkingCreate, db: Session):

    check_slot = db.query(Parking).filter(
        Parking.slot_code == parking.slot_code
    ).first()

    if check_slot:
        raise HTTPException(
            status_code=400,
            detail="Slot code already exists"
        )

    try:
        new_parking = Parking(
            slot_code=parking.slot_code,
            zone_name=parking.zone_name,
            max_weight=parking.max_weight,
            is_available=parking.is_available
        )

        db.add(new_parking)
        db.commit()
        db.refresh(new_parking)

        return new_parking

    except SQLAlchemyError:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Database error"
        )

def get_all_parking(db: Session):
    return db.query(Parking).all()

def get_parking_by_id(slot_id: int, db: Session):

    parking = db.query(Parking).filter(
        Parking.id == slot_id
    ).first()

    if not parking:
        raise HTTPException(
            status_code=404,
            detail="Parking slot not found"
        )

    return parking