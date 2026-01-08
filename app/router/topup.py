from fastapi import APIRouter,HTTPException,status,Depends
from sqlalchemy.orm import Session 
from .. import model,database,oauth,schema
router=APIRouter()

@router.post("/topup",tags=["top up"])
def top_up(amount:int,db:Session=Depends(database.get_db),get_data:int=Depends(oauth.get_user)):
    user_data=db.query(model.valid).filter(model.valid.id==get_data.id).first()
    balance=user_data.current_balance
    if not user_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="user doesnot exist")
    data=model.topup(user_id=user_data.id,balance_to_top_up=amount)
    db.add(data)
    db.commit()
    user_data.current_balance+=amount
    db.add(user_data)
    db.commit()
    return{"message":f"sucessfully added the the amount privious balance is {balance} and after top up new balace is {user_data.current_balance}"}
    
@router.get("/all_top_up_detail")
def get_all_top_up_detail(db:Session=Depends(database.get_db),get_data: schema.token_data = Depends(oauth.get_user)):
    if get_data.role=="supervisor":

        data=db.query(model.topup).all()
        if not data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="till now no top up happen")
        return data
    else:
        data=db.query(model.topup).filter(model.topup.user_id==get_data.id)
        if not data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="till now no top up happen")
        return data
    