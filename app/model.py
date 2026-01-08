from .database import base
from sqlalchemy  import Column,Integer,String,Boolean,ForeignKey,DateTime
from sqlalchemy.sql import func



class data(base):
    __tablename__='movie'
    id=Column(Integer,primary_key=True,autoincrement=True)
    movie_name=Column(String(255))
    about_content=Column(String(300))
    status=Column(Boolean)
    movie_link=Column(String(500))

class valid(base):
    __tablename__="user_data"
    id=Column(Integer,primary_key=True,autoincrement=True)
    username=Column(String(400),nullable=False)
    password=Column(String(400),nullable=False)
    created_at=Column(DateTime(timezone=True), server_default=func.now())
    current_balance=Column(Integer,default=0)

class purchase(base):
   
   __tablename__ = "purchase"
   id = Column(Integer, primary_key=True, index=True)
   user_id = Column(Integer,ForeignKey("user_data.id", ondelete="CASCADE"),nullable=False)
   plan = Column(String(20), nullable=False)  
   amount = Column(Integer, nullable=False)
   purchased_at = Column(DateTime(timezone=True),server_default=func.now())
   status=Column(Boolean)
   expires_at = Column(DateTime(timezone=True),nullable=False)

   
class topup(base):
    __tablename__="top_up"
    id=Column(Integer,primary_key=True,autoincrement=True)
    user_id=Column(Integer,ForeignKey("user_data.id",ondelete="CASCADE"))
    balance_to_top_up=Column(Integer)

class super(base):
    __tablename__="supervisior"
    id=Column(Integer,primary_key=True,autoincrement=True)
    username=Column(String(400),nullable=False)
    password=Column(String(400),nullable=False)


    
