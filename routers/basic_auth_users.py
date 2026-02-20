from fastapi import APIRouter, Depends, HTTPException, status
#from fastapi import FastAPI, Depends, HTTPException, status
from pydantic import BaseModel # entidad que nos sirve para definir usuarios
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm #autenticar modulos
# OAuth2PasswordBearer esta clase gestiona aoutenticación (usuario y clave)
# OAuth2PasswordRequestForm gestiona la forma que el cliente envia el usuario y clave 
#tambien es la forma que nuestro backend va a capturar el usuario u clave para saber si 
# pertenece el usuario a nuestro sistema.
"""
MEJORA:
1️⃣ Hash de password (passlib)
2️⃣ JWT real (python-jose)
3️⃣ Persistencia real (DB)
"""
#basic_auth_users= FastAPI()
# instancia en nuestro sistema de auteticación

auth_users = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

outh2 = OAuth2PasswordBearer(tokenUrl="/auth/login")
#outh2= OAuth2PasswordBearer(tokenUrl="login")

#Entidad user
class Users(BaseModel): #este modulo paso los parametros 
    username: str
    full_name:str
    email:str
    disabled:bool

class users_db(Users): #entidad representa al ususario de db
     password:str

users_dic_db={
     "dzelen":{  #usuario
        "username": "dzelen",
        "full_name":"Damian sergio Zelen",
        "email": "dzelen@correoargentino.com.ar",
        "disabled":False,
        "password":"123456"
     },
     "leozelen":{
        "username": "leozelen",
        "full_name":"Leonardo Mauricio Zelen",
        "email": "leozelen@correoargentino.com.ar",
        "disabled":True,
        "password":"12345678"
     }
}

def busca_users(username:str):
     if username in users_dic_db:
          return users_db(**users_dic_db[username])
     
#Autorizados queda por afuera de la api por securite, tambien aqui se busca el token generado         
async def current_user(token: str = Depends(outh2)):
     user= busca_users(token)
     if not user:
          raise HTTPException(
          status_code= status.HTTP_401_UNAUTHORIZED,
          detail=f"Credenciales de autenticación invalida",
          headers={"WWW-Authenticate": "Bearer"} #{id} insertar variables o expresiones”
          )  
     if user.disabled == True:
          raise HTTPException(
               status_code= status.HTTP_403_FORBIDDEN,
               detail=f"El usuario deshabilitado",
               headers={"WWW-Authenticate": "Bearer"} #{id} insertar variables o expresiones”
               )
     
     return user
        

@auth_users.post("/login")     
async def login(form: OAuth2PasswordRequestForm= Depends()):
     usuario_ok=  users_dic_db.get(form.username)
     if not usuario_ok:
          raise HTTPException(
          status_code= status.HTTP_400_BAD_REQUEST,
          detail=f"El usuario {form.username} no es correcto" #{id} insertar variables o expresiones”
          )
     
     user= busca_users(form.username) #form.username es viene
     
     if not form.password == user.password :
          raise HTTPException(
          status_code=400,
          detail=f"La clave del usuario no es correcta {form.password}" 
          )
     return {"access_token":user.username,"token_type": "bearer"} #se pasa un token generado no username
          
@ auth_users.get("/users/me",response_model=Users) #response_model filtro de salida.la clase Users,  no contiene pasword, valida y transforma al modelo
async def me(user:Users= Depends(current_user)):
     return user
          
