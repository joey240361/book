from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session 
from .. import model,database,hash
from ..schema import super_userdata
router=APIRouter()
@router.post('/supervisor',tags=["super_visor"])
def creat_accout(d1:super_userdata,db:Session=Depends(database.get_db)):
    password=hash.hash_password(d1.password)
    d1.password=password
    data=model.super(**d1.dict())
    db.add(data)
    db.commit()
    return{"message":f"created data sucessfully with id = {data.id}"}
