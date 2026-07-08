from fastapi import FastAPI, Depends, Request, status
from sqlalchemy.orm import Session
from datetime import datetime

from database import Base, engine, get_db
from model import *
from service import *

app = FastAPI(
    title="Parking Lot Management",
    description="Quản lý vị trí xe",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

@app.post(
    "/parking-slots",
    status_code=status.HTTP_201_CREATED
)
def add_parking(
    parking: ParkingCreate,
    request: Request,
    db: Session = Depends(get_db)
):

    result = create_parking(parking, db)

    return {
        "statusCode": 201,
        "message": "Thêm vị trí đỗ xe thành công",
        "error": None,
        "data": result,
        "path": request.url.path,
        "timestamp": datetime.utcnow()
    }

@app.get(
    "/parking-slots",
    status_code=status.HTTP_200_OK
)
def get_all(
    request: Request,
    db: Session = Depends(get_db)
):

    result = get_all_parking(db)

    return {
        "statusCode": 200,
        "message": "Lấy danh sách thành công",
        "error": None,
        "data": result,
        "path": request.url.path,
        "timestamp": datetime.utcnow()
    }

@app.get(
    "/parking-slots/{slot_id}",
    status_code=status.HTTP_200_OK
)
def get_one(
    slot_id: int,
    request: Request,
    db: Session = Depends(get_db)
):

    result = get_parking_by_id(slot_id, db)

    return {
        "statusCode": 200,
        "message": "Lấy chi tiết thành công",
        "error": None,
        "data": result,
        "path": request.url.path,
        "timestamp": datetime.utcnow()
    }

# @app.get('/test')
# def test(db : Session = Depends(get_db)):
#     try: 
#         db.execute(text('SELECT 1'))
#         return {
#             'status_code': 200,
#             'message': 'Kết nối thành công'
#         }
#     except Exception as e:
#         raise HTTPException(
#             status_code= 404,
#             detail= 'Kết nối thất bại'
#         )
