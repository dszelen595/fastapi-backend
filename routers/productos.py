from fastapi import APIRouter, HTTPException

list_productos = [
    {"id": 1, "nombre": "Tv Smart", "cantidad": 2},
    {"id": 2, "nombre": "Pc Escritorio", "cantidad": 4},
    {"id": 3, "nombre": "Notebooks", "cantidad": 1}
]

 # predeterminado la url /productos
router = APIRouter(
    prefix="/productos",
    tags=["productos"], #agrupa la documentación, nombre del fichero
    responses={
        404: {"description": "Producto no encontrado"}
    }
)

@router.get("/{id}") # el objeto router  predeternuba /productos 
async def product(id:int): # funcion asincrona
     producto = next((u for u in list_productos if u["id"] == id), None) #es diccionario,NOO objeto  u[id] 
     if producto:
          # return producto devuelvo todo los campos
          return {
            "nombre": producto["nombre"],
            "cantidad": producto["cantidad"]
        }

     
     raise HTTPException(
          status_code=404,
          detail=f"Producto con id {id} no encontrado" #{id} insertar variables o expresiones”
          )

     
        
     
     
     
         
    