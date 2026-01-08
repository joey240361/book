from fastapi import APIRouter,HTTPException,status,Depends
from sqlalchemy.orm import Session 
from .. import model,database,oauth
from datetime import datetime,timedelta
router=APIRouter(tags=["purchase"])

@router.post("/purchase")
def purchase(plan:str,db:Session=Depends(database.get_db),get_user:int=Depends(oauth.get_user)):
    amount_for_1_month=999
    amount_for_1_year=1999
    user_data=db.query(model.valid).filter(model.valid.id==get_user.id).first()
    if not user_data:
       raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="user not found")
    
    
    if plan=="month":
        if user_data.current_balance < amount_for_1_month:
         raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE,detail=f"not enough balance go to top up section for top up your current balace is {user_data.current_balance}")
        user_data.current_balance-=amount_for_1_month
        amout_choosen=amount_for_1_month
        time=30
    elif plan=="year":
        if user_data.current_balance < amount_for_1_year:
         raise HTTPException(status_code=status.HTTP_406_NOT_ACCEPTABLE,detail=f"not enough balance go to top up section for top up your current balace is {user_data.current_balance}")
        user_data.current_balance-=amount_for_1_year
        amout_choosen=amount_for_1_year
        time=365
    else:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="please mention clearly about your plan")
    expire_time=datetime.utcnow()+timedelta(days=time)
    db.add(user_data)
    db.commit()
    purchase_data=model.purchase(user_id=get_user.id,plan=plan,amount=amout_choosen,status=True,expires_at=expire_time)
    db.add(purchase_data)
    db.commit()
    return{"message":"sucessfully purchase"}

   

        
