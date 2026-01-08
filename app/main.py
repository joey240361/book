from fastapi import FastAPI
from . import model
from .database import engine
from .router import user,essential_things,topup,purchase,auth,supervisor
model.base.metadata.create_all(bind=engine)
app=FastAPI()

@app.get("/")
def home_page():
    return {'message':"this is home page"}
app.include_router(user.router)
app.include_router(essential_things.router)
app.include_router(topup.router)
app.include_router(auth.router)
app.include_router(purchase.router)
app.include_router(supervisor.router)


