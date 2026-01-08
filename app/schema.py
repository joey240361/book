from pydantic import BaseModel,field_validator,EmailStr,Field

class movie(BaseModel):
    movie_name:str
    about_content:str
    status:bool
    movie_link:str

class movie_return(BaseModel):
    movie_link:str

class userdata(BaseModel):
    username:str
    password:str
    

class super_userdata(BaseModel):
    username:EmailStr=Field(...,examples=['xyz@chidimar.com'])
    password:str
    @field_validator('username')
    @classmethod
    def check(cls,username):
        valid_data=['chidimar.com']
        data=username.split('@')[-1]
        if data not in valid_data:
            raise ValueError("invalid domain")
        else:
            return username



class returnmovie(BaseModel):
    about_content:str
    movie_link:str
   
class token_data(BaseModel):
    id:int
    username:str
    role:str