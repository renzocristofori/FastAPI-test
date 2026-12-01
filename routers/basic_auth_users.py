from fastapi import APIRouter, Depends, HTTPException,status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
router = APIRouter(
    prefix="/basicauth",
    tags=["basicauth"],
    responses={status.HTTP_404_NOT_FOUND: {"message": "No encontrado"}}
)
oauth2 = OAuth2PasswordBearer(tokenUrl="login")



class User(BaseModel):
    username: str
    email: str
    disabled : bool

class UserDB(User):
    password: str


users_db = {
    "Renzoc":{"username": "Renzoc",
            "full_name":"Renzo Cristofori",
            "email":"renzocristofori@4321@gmail.com",
            "disabled" : False,
            "password":"1234"},
            "Renzoc2":
            {"username": "Renzoc2",
            "full_name":"Renzo Cristofori2",
            "email":"renzocristofori2@4321@gmail.com",
            "disabled" : False,
            "password":"12345"}
    
}
def search_user_db(username: str) -> UserDB | None:
    if username in users_db:
        return UserDB(**users_db[username])
    return None

def search_user(username: str):
    if username in users_db:
        return User(**users_db[username])
    return None

@router.post("/login")
async def current_user(token: str = Depends(oauth2)):
    user = search_user_db(token)
    if not user:
        raise HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail="Credenciales de autenticación invalidas",headers={"WWW-Authenticate":"Bearer"})
    if user.disabled:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST,detail="Usuario inactivo")
    
    return user

async def login(form : OAuth2PasswordRequestForm = Depends()):
    user_db = users_db.get(form.username)
    if not user_db:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail="El usuario no es correcto")
    user = search_user_db(form.username)
    assert user is not None
    if not form.password == user.password:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail="La contraseña no es correcta") 
    return {"access_token": user.username,"token_type":"bearer"}



@router.get("/users/me")
async def me(user: User = Depends(current_user)):
    return user
    