import jwt
from fastapi import Depends,HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from . import schema
from . import config
from datetime import datetime,timedelta
SECRET_KEY =config.setting.SECRET_CODE
ALGORITHM =config.setting.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = config.setting.ACESS_TIME
db_schema=OAuth2PasswordBearer(tokenUrl='login_user')


def get_acess_token(data:dict):
    encode_data=data.copy()
    expire_time=datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    encode_data.update({"expire_time":expire_time.timestamp()})
    encode_data_jwt=jwt.encode(encode_data,SECRET_KEY,algorithm=ALGORITHM)
    return encode_data_jwt

def verify_token(token:str,credential_exception):
    # print("RAW TOKEN RECEIVED:", repr(token))
    try:
        
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        id:int=payload.get("user_id")
        username:str=payload.get("user_name")
        role:str=payload.get("role")
        if not id or not role:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="not valid credential")
        token_data=schema.token_data(id=id,username=username,role=role)
    except Exception as e:
        print(e)
        raise credential_exception
    return token_data

def get_user(token:str=Depends(db_schema)):
      
      credential_exception=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate  credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
      return verify_token(token,credential_exception)


