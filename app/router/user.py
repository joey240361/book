from fastapi import APIRouter,HTTPException,status,Depends
from sqlalchemy.orm import Session 
from .. import model,database,hash
from ..schema import userdata 

router=APIRouter(tags=["creat"])

@router.post("/create_user",status_code=status.HTTP_201_CREATED)
def create_user(d1:userdata,db:Session=Depends(database.get_db)):
    passsword=hash.hash_password(d1.password)
    d1.password=passsword
    data=model.valid(**d1.dict())
    db.add(data)
    db.commit()
    return {"message":f"user created sucessfully with user id {data.id}"}