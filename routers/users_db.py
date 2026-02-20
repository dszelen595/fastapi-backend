# usersdb
from fastapi import APIRouter, HTTPException,status
from db.models.users import userclass
from db.schemas.users import users_schema, users_list_schema
from db.client import db_client
from pymongo.errors import DuplicateKeyError #insert id duplicado
from pymongo import ReturnDocument # para update
from typing import List
from bson import ObjectId #objeto que interpreta el strin del ID clave

router = APIRouter(
    prefix="/userdb",
    tags=["userdb"],
    responses={
        status.HTTP_404_NOT_FOUND: {
            "description": "No encontrado"
        }
    }
)


# get algun lugar que es una barra, GET quiero obtener lo que esta en moure.dev 
@router.get("/", response_model=list[userclass]) 
async def users(): # funcion asincrona
    return users_list_schema(db_client.users.find())# falta paginar

#path
@router.get("/{id}")  #http://127.0.0.1:8000/user/2
async def user_func(id:str): # funcion asincrona
    return search_usu("_id", ObjectId(id))
   
@router.get("/userque/") #@routers_users.get("/userquery")
async def user_func(id: str):
    return search_usu("_id", ObjectId(id))
   
#Asi lo busco por query y si quiero concatenar
#http://127.0.0.1:8000/userdb/userque/?id=6991afcb5d21e14d6e1a82c7
#http://127.0.0.1:8000/userquery/?star=1&end=10&car=3   pagina 1 a la 10 y el coche cuatro, url dinamica

#crear nuevo usuario post OK=201
@router.post("/", response_model=userclass, status_code= status.HTTP_201_CREATED)
async def create_user(user: userclass):
    
    if search_user_by_email(user.email) is not None:
        raise HTTPException(
               status_code= status.HTTP_400_BAD_REQUEST,
               detail=f"El usuario ya existe!!"
               )
    
    user_dict= user.model_dump()# json es un diccionario
    #user_dict= user

    del user_dict["id"] # elimino id del usuario form asi mongo crea uno nuevo en mi db
    
    #Abro base de datos y creo tabla users
    try:
        inserted_id = db_client.users.insert_one(user_dict).inserted_id
    except DuplicateKeyError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="El email ya está registrado"
        )
    #newuser= users_schema(db_client.users.find_one({"_id": inserted_id})) # busca en la base de datos
    #return userclass(**newuser) # creo el objeto
    new_user = db_client.users.find_one({"_id":inserted_id})
    return users_schema(new_user)
    """
    OR...

    return {
        "id": str(user["_id"]),
        "username": user["username"]
    }
    """

#   ------------------------------------------------------#
#Parxa actutalizar put, ahora pach!! es mas avanzado verlo

@router.put("/{id}", response_model=userclass)
async def update_user(id: str, user: userclass):

    try:
        object_id = ObjectId(id)
    except:
        raise HTTPException(status_code=400, detail="ID inválido")

    updated = db_client.users.find_one_and_update(
        {"_id": object_id}, 
        {"$set": user.model_dump(exclude={"id"})},
        return_document=ReturnDocument.AFTER
    )
    """ si quiero pasar campo por campo
        {
            "$set": {
                "email": data.email,
                "dni": data.dni,
                "username": data.username,
                "phone": data.phone
            }
        }
    """
    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Usuario no encontrado"
        )

    return users_schema(updated)


# delete
@router.delete("/{id}",status_code= status.HTTP_204_NO_CONTENT)
async def user_delete(id: str):
    found= db_client.users.find_one_and_delete({"_id" :ObjectId(id)})
    print("muestro found: ", found)
    if found is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Usuario no encontrado"
        )
    return
    
# ------------------------------------------------#   
    
def search_usu(field: str, key: str):
    #usuario = next((u for u in users_list if u.id == id), None)
    usuario= db_client.users.find_one({field : key})
    if usuario is None:
        return None
    #si no se da alta, clase y esquema
    return userclass(**users_schema(usuario)) 

    


# busca el usuario en la db ** importante, PPOST
def search_user_by_email(email:str):
         useremail= db_client.users.find_one({"email":email})
         if useremail is None:
             return None
        #si no se da alta, clase y esquema
         return userclass(**users_schema(useremail)) 

    
