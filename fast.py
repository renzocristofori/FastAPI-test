from fastapi import FastAPI
from routers import prod,users,JWT_auth,basic_auth_users,users_db
from fastapi.staticfiles import StaticFiles
app = FastAPI()

app.include_router(prod.router)
app.include_router(users.router)
app.include_router(basic_auth_users.router)
app.include_router(JWT_auth.router)
app.mount("/static",StaticFiles(directory="static"),name="static")
app.include_router(users_db.router)

@app.get("/")
async def root():
    return "FastAPI test"

#http://127.0.0.1:8000
#comando para iniciar uvicorn fast:app --reload
