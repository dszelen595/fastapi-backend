#jwt_auth_basic.py
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel # entidad que nos sirve para definir usuarios
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm #autenticar modulos
# OAuth2PasswordBearer esta clase gestiona aoutenticación (usuario y clave)
# OAuth2PasswordRequestForm gestiona la forma que el cliente envia el usuario y clave 
#tambien es la forma que nuestro backend va a capturar el usuario u clave para saber si 
# pertenece al usuario a nuestro sistema.
from jose import jwt #importo libreria para encriptar
from jose import JWTError
from passlib.context import CryptContext #define este contexto
from datetime import datetime, timedelta # timedelta permite calcular fecha

ALGORITHM="HS256" # ES EL AGORITmo de encriptación que voy a utilizar
secret="824c8d07bf868fe5339c3f28208a797b78a2322822284508cf2b739b50a8787d"
#necesita un esquema, este schemes define el tipo de encriptación
#crypt=CryptContext(schemes=["bcrypt"], deprecated= "auto") 
crypt = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

access_token_duracion= 1

"""
MEJORA:
1️⃣ Hash de password (passlib)
2️⃣ JWT real (python-jose)
3️⃣ Persistencia real (DB)

JWT (json web Token), ya la db de usuario se encuentra encriptado.para ello instalo
pip install "python-jose[cryptography]"
- - - - - - - - - - - - - - - - - - - - - - - - 
Algoritmo de importación se encuentra en:
pip install “passlib[bcrypt]”
pip install motor - base de datos
"""
# instancia en nuestro sistema de auteticación
auth_users = APIRouter(
    prefix="/auth",
    tags=["auth"]
)

outh2 = OAuth2PasswordBearer(tokenUrl="/auth/login") # Dependencia


"""
Para prueba encripto el password voy a google y busco bcrypt
https://bcrypt-generator.com/

"""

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
        "password":"$argon2id$v=19$m=65536,t=3,p=4$bq3Veu+dE6IUIoSwlhKCsA$xjPCNe5OaUYiSqj1IIbDjZuQuQ+TuipfVmIcJjqZc/k"
     },
     "leozelen":{
        "username": "leozelen",
        "full_name":"Leonardo Mauricio Zelen",
        "email": "leozelen@correoargentino.com.ar",
        "disabled":True,
        "password":"$argon2id$v=19$m=65536,t=3,p=4$iXEOYUyp1TrnXKu1NsZYSw$PJ/Q+yCTwirG2cIyQ7Hy1ucwo+OGRoORoM7BPLog+/I" 
     }
}

# busca el usuario en la db ** importante, PPOST
def busca_users(username:str):
     if username in users_dic_db:
          return users_db(**users_dic_db[username]) 

#GET, autoriza token
async def auth_user(token: str= Depends(outh2) ):
     excepcion= HTTPException(
            status_code= status.HTTP_401_UNAUTHORIZED,
            detail=f"Credenciales de autenticación invalida",
            headers={"WWW-Authenticate": "Bearer"} #{id} insertar variables o expresiones”
          )
     try:
          username=jwt.decode(token,secret,algorithms=[ALGORITHM]).get("sub")
          if username is None:
               raise excepcion

     except JWTError:
          raise excepcion
     return busca_users(username)
     
#busca cual es el usuario de la sesion "GET viene"
async def current_user(user: Users = Depends(auth_user)):
     if user.disabled == True:
          raise HTTPException(
               status_code= status.HTTP_403_FORBIDDEN,
               detail=f"El usuario deshabilitado",
               headers={"WWW-Authenticate": "Bearer"} #{id} insertar variables o expresiones”
               )
     
     return user

#operacion de autenticación
@auth_users.post("/login")     
async def login(form: OAuth2PasswordRequestForm= Depends()):
     usuario_ok=  users_dic_db.get(form.username)
     
     if not usuario_ok:
          raise HTTPException(
          status_code= status.HTTP_400_BAD_REQUEST,
          detail=f"El usuario {form.username} no es correcto" #{id} insertar variables o expresiones”
          )
     
     user= busca_users(form.username) #form.username es viene
    
     if not crypt.verify(form.password,user.password) :
          raise HTTPException(
          status_code=400,
          detail=f"La clave del usuario no es correcta {form.password}" 
          )
     #crea el token cifrado
     expire = datetime.utcnow() + timedelta(minutes=access_token_duracion)
     payload = {
          "sub": user.username,
          "exp": expire
          }
     """"
     token = jwt.encode(payload, "SECRET_KEY_SUPER_SECRETA", algorithm=ALGORITHM)
     return {
          "access_token": token,
          "token_type": "bearer"
          }
     """
     # veo plano el token y suauario sin cifrar.
     #return{"access_token":payload, "token_type":"bearer"} 
     return{"access_token":jwt.encode(payload, secret, algorithm=ALGORITHM), "token_type":"bearer"}
   
  


""""
SECRET_KEY = "SECRET_KEY_SUPER_SECRETA"

def get_current_user(token: str = Depends(outh2)) -> Users:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Credenciales inválidas",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str | None = payload.get("sub")

        if username is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = busca_users(username)

    if user is None:
        raise credentials_exception

    if user.disabled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Usuario deshabilitado"
        )

    return user

@auth_users.get("/users/me", response_model=Users)
async def read_users_me(
    current_user: Users = Depends(get_current_user)
):
    return current_user
"""
@ auth_users.get("/users/me",response_model=Users) #response_model filtro de salida.la clase Users,  no contiene pasword, valida y transforma al modelo
async def me(user:Users= Depends(current_user)):
     
     return user
