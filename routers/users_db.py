from fastapi import FastAPI, HTTPException, APIRouter, status
from pydantic import BaseModel
from db.models.user import User
from db.client import db_client
from db.schemas.user import user_schema
from bson import ObjectId
router = APIRouter(prefix="/userdb",
                   tags=["userdb"],
                   responses={status.HTTP_404_NOT_FOUND: {"message":"No encontrado"}})



@router.get("/")
async def users(id : str):
    return search_user("_id",ObjectId(id))

#Por Path
@router.get("/{id}")
async def post_user(id: str):
    return search_user("_id",ObjectId(id))

@router.post("/",response_model= User,status_code=status.HTTP_201_CREATED)
async def user(user: User):
        if type(search_user_by_email(user.email)) == User:
            raise HTTPException(status_code=status.HTTP_204_NO_CONTENT, detail="El usuario ya existe")
        user_dict = dict(user)
        del user_dict["id"]
        id = db_client.users.insert_one(user_dict).inserted_id
        
        new_user =user_schema(db_client.users.find_one({"_id":id}))
        
        
        return User(**new_user)

@router.put("/",response_model=User)
async def update_user(new_user: User):
    try:
        user_dict = dict(new_user)
        del user_dict["id"]
        db_client.users.find_one_and_replace({"_id":ObjectId(user.id)}, user_dict)
    except:
        return {"error":"No se ha actualizado el usuario"}
    return search_user("_id",ObjectId(user.id))

@router.delete("/",status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(id : str):
    found = db_client.users.find_one_and_delete({"_id":ObjectId(id)})
    if not found:
        return {"error": "No se ha podido eliminar el usuario"}



#Por Query
@router.get("/")
async def userquery(id: str):
    #users = filter(lambda user: user.id == id, fakedb_users)
    try:
        return #list(users)[0]
    except:
        return {"error":"User not found"}
#http://127.0.0.1:8000

def search_user(field: str, key):
    try:
            user= db_client.users.find_one({field:key})
            return User(**user_schema(user))
    except:
            return {"error":"User not found"}


def search_user_by_email(email: str):
    try:
            user= db_client.users.find_one({"email":email})
            return User(**user_schema(user))
    except:
            return {"error":"User not found"}