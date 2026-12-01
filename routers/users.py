from fastapi import FastAPI, HTTPException, APIRouter
from pydantic import BaseModel

router = APIRouter(prefix="/user",
                   tags=["user"],
                   responses={404: {"message":"No encontrado"}})

class User(BaseModel):
    name: str 
    surname: str 
    url: str
    age: int
    id : int


fakedb_users = [
    User(
        name="Renzo",
        surname="Cristofori",
        url="https://renzo.cristofori",
        age=20,
        id= 1
    ),
    User(
        name="Renzo",
        surname="Cristo",
        url="https://renzo.cristo",
        age=40,
        id=2
    ),
    User(
        name="Renzo",
        surname="Crist",
        url="https://renzo.crist",
        age=24,
        id=3
    )
]

@router.get("/json")
async def json():
    return [{"name": "Renzo", "surname": "Cristofori", "url": "https://renzo.cristofori", "age": 20, "id": 1},
            {"name": "Renzo", "surname": "Cristo", "url": "https://renzo.cristo", "age": 40, "id":2},
            {"name": "Renzo", "surname": "Crist", "url": "https://renzo.crist", "age": 24,"id":3}]
@router.get("/users")
async def users():
    return User(name="Renzo",surname="Cristofori",url="https://renzo.cristofori",age=20, id= 1)

#Por Path
@router.get("/{id}")
async def post_user(id: int):
    users = filter(lambda user: user.id == id, fakedb_users)
    try:
        return list(users)[0]
    except:
        return {"error":"User not found"}

@router.post("/",response_model= User,status_code=201)
async def user(user: User):
    if type(search_user(user.id)) == User:
        raise HTTPException(status_code=204, detail="El usuario ya existe")
    else:
        fakedb_users.append(user)
        return user

@router.put("/{id}")
async def update_user(id: int):
    
    found = False
    
    for index,saved_user in enumerate(fakedb_users):
        if saved_user.id == id:
            del fakedb_users[index]
            found = True
    if not found:
        return {"error":"No se ha actualizado el usuario"}

@router.delete("/")
async def delete_user(user: User):
    found = False
    for index,saved_user in enumerate(fakedb_users):
        if saved_user.id == user.id:
            fakedb_users.pop(index)
            found = True
    if not found:
        return {"error": "No se ha podido eliminar el usuario"}

#Por Query
@router.get("/")
async def userquery(id: int):
    users = filter(lambda user: user.id == id, fakedb_users)
    try:
        return list(users)[0]
    except:
        return {"error":"User not found"}
#http://127.0.0.1:8000

def search_user(id:int):
    users = filter(lambda user: user.id == id, fakedb_users)
    try:
            return list(users)[0]
    except:
            return {"error":"User not found"}