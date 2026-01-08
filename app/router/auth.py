from fastapi import APIRouter,HTTPException,status,Depends
from sqlalchemy.orm import Session 
from .. import model,database,hash,oauth
from ..schema import userdata 
from fastapi.security import OAuth2PasswordRequestForm

router=APIRouter(tags=['/login'])

@router.post('/login_user')
def login(data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    user_data = db.query(model.valid).filter(model.valid.username == data.username).first()
    role = "user"
    if not user_data:
        user_data = db.query(model.super).filter(model.super.username == data.username).first()
        role = "supervisor"
    if not user_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User does not exist")
    if not hash.verify_password(data.password, user_data.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = oauth.get_acess_token({
        "user_id": user_data.id,
        "user_name": user_data.username,
        "role": role
    })

    return {"access_token": token, "token_type": "bearer"}











# def login_user(data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
#     user_data=db.query(model.valid).filter(model.valid.username==data.username).first()
#     if not user_data:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="user doesnot exist!")
#     valid=hash.verify_password(data.password,user_data.password)
#     if not valid:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="credentials error")
    
#     token=oauth.get_acess_token({"user_id":user_data.id,"user_name":user_data.username,"role":"user"})
    
#     return{"access_token":token,"token_type":"bearer"}

# @router.post('/login_supervisor')
# def login_user(data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(database.get_db)):
#     user_data=db.query(model.super).filter(model.super.username==data.username).first()
#     if not user_data:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="user doesnot exist!")
#     valid=hash.verify_password(data.password,user_data.password)
#     if not valid:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="credentials error")
    
#     token=oauth.get_acess_token({"user_id":user_data.id,"user_name":user_data.username,"role":"supervisor"})
    
#     return{"access_token":token,"token_type":"bearer"}

