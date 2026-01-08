from fastapi import APIRouter,HTTPException,status,Depends
from typing import Annotated
from sqlalchemy.orm import Session 
from .. import model,database,oauth
from ..schema import returnmovie,movie
from datetime import datetime
db=Annotated[Session,Depends(database.get_db)]
router=APIRouter()
@router.get("/all_free_movie")
def get_movie(db:Session=Depends(database.get_db),get_data:int=Depends(oauth.get_user)):
    data=db.query(model.data).filter(model.data.status==False).all()

    if not data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no any data exist")
    return data

@router.get("/all_paid_movie")
def get_movie(db:Session=Depends(database.get_db),get_data:int=Depends(oauth.get_user)):
    data=db.query(model.data).filter(model.data.status==True).all()

    if not data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="no any data exist")
    return data


@router.get("/spefic_movie",response_model=returnmovie,tags=["movie"])
def get_spefic_movie(name:str,db:Session=Depends(database.get_db),data_:int=Depends(oauth.get_user)):
    if data_.role=="supervisor":
        data=db.query(model.data).filter(model.data.movie_name==name).first()
        if not data:

           raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="movie with this name doesnot exist!")
        return data

    else:

        data=db.query(model.data).filter(model.data.movie_name==name).first()
        purchase=db.query(model.purchase).filter(model.purchase.user_id==data_.id).first()
        if not purchase or purchase.expires_at<datetime.utcnow():
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="not purchase any plan")

        if not data:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="movie with this name doesnot exist!")
        return data

@router.post("/post_movie")
def post_movie(d1:movie,db:db,get_data:int=Depends(oauth.get_user)):
    if get_data.role != 'supervisor':

      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="error!")
    data=model.data(**d1.dict())
    db.add(data)
    db.commit()
    return{"message":"added data sucessfully"}

@router.get("/all user")
def get_all_user(db:Session=Depends(database.get_db),get_data:int=Depends(oauth.get_user)):
    if get_data.role != 'supervisor':
      

      raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,detail="error!")
    data=db.query(model.valid).all()
    if not data:
        raise HTTPException(status_code=status.HTTP_204_NO_CONTENT,detail="no even a single user")
    else:
     return data
