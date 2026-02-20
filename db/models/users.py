# users db
from pydantic import BaseModel #entidad que nos sirve para definir usuarios

#Entidad user
class userclass(BaseModel): #este modulo paso los parametros 
    id:str | None = None
    username: str
    email:str


