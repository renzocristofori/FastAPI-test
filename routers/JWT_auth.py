from fastapi import APIRouter,Depends,HTTPException,status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import jwt, JWTError
from passlib.context import CryptContext
from datetime import datetime,timedelta,timezone
import os
from dotenv import load_dotenv
load_dotenv()
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")


router = APIRouter(
    prefix="/jwtauth",
    tags=["jwtauth"],
    responses={status.HTTP_404_NOT_FOUND: {"message": "No encontrado"}}
)
oauth2 = OAuth2PasswordBearer(tokenUrl="login")
ACCESS_TOKEN_DURATION = 1
crypt = CryptContext(schemes=["bcrypt"])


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
            "password":"$2a$12$dULKNHfPk5hzb088msAnZecokqkmhxDuVIvPXjx9uIyf2xTZhdSxm"},
            "Renzoc2":
            {"username": "Renzoc2",
            "full_name":"Renzo Cristofori2",
            "email":"renzocristofori2@4321@gmail.com",
            "disabled" : True,
            "password":"$2a$12$A.NL/yyGMwzBVqnzN5byruqHB8b9YWNlqcKAdTsIfkSiqr4FYO5MW"}
}
def search_user(username: str):
    if username in users_db:
        return User(**users_db[username])
def search_user_db(username: str) -> UserDB | None:
    if username in users_db:
        return UserDB(**users_db[username])




async def auth_user(token : str = Depends(oauth2)):
    exception = HTTPException(status_code= status.HTTP_401_UNAUTHORIZED, detail="Credenciales de autenticación invalidas",headers={"WWW-Authenticate":"Bearer"})
    try:
        username = jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM]).get("sub")  # type: ignore[arg-type]
        if username is None:
            raise exception
    except JWTError:
        raise exception
    return search_user(username)


async def current_user(user: User = Depends(auth_user)):
    if user.disabled:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST,detail="Usuario inactivo")
    
    return user



@router.post("/login")
async def login(form : OAuth2PasswordRequestForm = Depends()):
    
    user_db = users_db.get(form.username)
    if not user_db:
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail="El usuario no es correcto")
    user = search_user_db(form.username)
    assert user is not None
    
    if not crypt.verify(form.password,user.password):
        raise HTTPException(status_code= status.HTTP_400_BAD_REQUEST, detail="La contraseña no es correcta") 
    
    access_token = {"sub":user.username,"exp":datetime.now(timezone.utc) +  timedelta(minutes=ACCESS_TOKEN_DURATION)}
    
    
    return {"access_token": jwt.encode(access_token,key=SECRET_KEY,algorithm= ALGORITHM) ,"token_type":"bearer"}  # type: ignore[arg-type]



@router.get("/users/me")
async def me(user: User = Depends(current_user)):
    return user