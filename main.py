from fastapi import FastAPI
from routers import productos, users, basic_auth_users, jwt_auth_basic,users_db
from fastapi.staticfiles import StaticFiles
app= FastAPI()


# routers-----------------------------------
    
app.include_router(productos.router) #router definido en productos.py router= APIRouter()
app.include_router(users.routers_users) # fichero = productos.py routers_users= APIRouter()
#app.include_router(basic_auth_users.auth_users)
app.include_router(jwt_auth_basic.auth_users)
#expongo recursos estáticos.
app.include_router(users_db.router)
app.mount("/estatic", StaticFiles(directory= "estatic"), name= "Salida_static")
#explorer url: http://127.0.0.1:8000/estatic/Imagenes/imagen.jpg


# fin routers ------------------------------

#inicia el servidor " uvicorn main:basic_auth_users --reload "
# /Personal/py/Backend/FastApi/estatic/Imagenes 


@app.get("/", tags=["main"]) # get algun lugar que es una barra, GET quiero obtener lo qie esta en moure.dev 
async def url2(): # funcion asincrona
    return {"url unica":"https://mouredev.com"} # return {"url2":"https://mouredev.com/python"}

