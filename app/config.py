from pydantic_settings import BaseSettings
class Setting(BaseSettings):
    DATABASE_URL: str
    ALGORITHM: str
    SECRET_CODE: str
    ACESS_TIME: int
    class config:
        env_file= ".env"

setting=Setting()
    

