from fastapi import APIRouter, HTTPException
#from fastapi import HTTPException
from pydantic import BaseModel #entidad que nos sirve para definir usuarios

routers_users= APIRouter(prefix="/user",
    tags=["user"])

#Entidad user
class userin(BaseModel): #este modulo paso los parametros 
    id:int
    name: str
    surname:str
    url:str
    age:int

users_list=[userin(id=1, name="Brais", surname="Moure", url="https:/moure.dev", age= 36),
            userin(id=2, name="Damian", surname="Zelen", url="https:/mouredev.com", age= 55),
            userin(id=3, name="Leonardo", surname="Zelen", url="https:/moure.dev", age= 10)
            ]

@routers_users.get("/usersjson") # get algun lugar que es una barra, GET quiero obtener lo qie esta en moure.dev 
async def usersjson(): # funcion asincrona
    return [{"name":"Brais", "surname":"Moure", "url":"https:/moure.dev", "age":35},
            {"name":"Damian", "surname":"Zelen", "url":"https:/mouredev.com", "age":55},
            {"name":"Leonardo", "surname":"Zelen", "url":"https:/infobae.com", "age":10}]

@routers_users.get("/users") # get algun lugar que es una barra, GET quiero obtener lo qie esta en moure.dev 
async def users(): # funcion asincrona
    return users_list
#path
@routers_users.get("/{id}")  #http://127.0.0.1:8000/user/2
async def user_func(id:int): # funcion asincrona
    return search_usu(id)
   # usuarios= filter(lambda user: user.id == id, users_list)
   # try:
   #     return list(usuarios)[0] #primer elemento de la lista
   # except:
   #     return {"error": "No existe el usuario"}
    
@routers_users.get("/") #@routers_users.get("/userquery")
async def user_func(id: int):
    return search_usu(id)

"""
MAS ORDENADO ES ASI...

@routers_users.get("/user/{id}")
async def user_func(id: int):
    usuario = next((u for u in users_list if u.id == id), None)
    if usuario:
        return usuario
    return {"error": "No existe el usuario"}
"""
#Asi lo busco por query y si quiero concatenar
#http://127.0.0.1:8000/userquery/?id=3
#http://127.0.0.1:8000/userquery/?star=1&end=10&car=3   pagina 1 a la 10 y el coche cuatro, url dinamica

#crear nuevo usuario post OK=201
@routers_users.post("/", response_model=userin, status_code=201)
async def create_user(user: userin):
    usuario = next((u for u in users_list if u.id == user.id), None)

    if usuario:
        raise HTTPException(
            status_code=409,
            detail="Usuario existente. No se puede crear"
        )
       # return {"error": "Usuario existente No se   puede crear", "user": user}
       
    users_list.basic_auth_usersend(user)
    return user

#   ------------------------------------------------------#
#Para actutalizar put, ahora pach!! es mas avanzado verlo

@routers_users.put("/")
async def create_user(user: userin):
    for index, u in enumerate(users_list):
        if u.id == user.id:
            users_list[index]= user
            return {"message": "Usuario Actualizado", "user": user}
        
    return  {"error": "No se pudo actualizar el Usuario", "user": user}
  
# delete
@routers_users.delete("/{id}")
async def user_delete(id: int):
    for index, u in enumerate(users_list):
        if u.id == id:
            eliminado= users_list.pop(index)
            return {"message": "El usuario fue eliminado","user": eliminado}
    return {"error": "Usuario no encontrado", "user":id}

# ------------------------------------------------#   
    
def search_usu(id):
    usuario = next((u for u in users_list if u.id == id), None)
    if usuario:
        return usuario
    return {"error": "No existe el usuario"}


    
