from models import InventoryModel
from schemas import InventoryCreate
from sqlalchemy.orm import Session

def register(inven: InventoryCreate,db:Session):
    check = db.query(InventoryModel).filter(InventoryModel.warehouse_code == inven.warehouse_code).first()
    if check:
        return 1
    
    new_inventory = InventoryModel(warehouse_code = inven.warehouse_code,location = inven.location)
    db.add(new_inventory)
    db.commit()
    db.refresh(new_inventory)

    return new_inventory