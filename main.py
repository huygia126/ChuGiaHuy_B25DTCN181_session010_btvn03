from database import *
from models import *
from schemas import *
from user_service import *
from fastapi import FastAPI,status,Depends,HTTPException
from sqlalchemy.orm import Session

Base.metadata.create_all(bind=engine)
app = FastAPI()

@app.post("/inventories",status_code=status.HTTP_201_CREATED,response_model=InventoryResponse)
def add_inventory(inven: InventoryCreate, db: Session=Depends(get_db)):
    check=register(inven,db)
    if check == 1:
        raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail='ma da bi trung'
        )
    return check