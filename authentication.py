from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
from passlib.context import CryptContext

app=FastAPI()
pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

def hash_password(password: str)->str:
    return pwd_context.hash(password)
def verify_password(plain_password:str,hashed_password:str)->bool:
    return pwd_context.verify(plain_password,hashed_password)
users_db = []
class UserRegister(BaseModel):
    username:str
    password:str
class UserLogin(BaseModel):
    username:str
    password:str
@app.post("/register",status_code=201)
def register(user:UserRegister):
    for u in users_db:
        if u["username"] == user.username:
            raise HTTPExecution(status_code=400,detail="username already taken")

    hashed=hash_password(user.password)
    new_user ={
        "id": len(users_db) +1,
        "username": user.username,
        "hashed_password":hashed

    }
    users_db.append(new_user)
    return{"message":f"account created for{user.username}"}
@app.post("/login")
def login(user:UserLogin):

    found_user=None
    for u in users_db:
        if u["username"] == user.username:
            found_user=u
            break
    if not found_user:
        raise HTTPException(status_code=401, detail="invalid username or password")
    if not verify_password(user.password,found_user["hashed_password"]):
        raise HTTPException(status_code=401, detail="invalid username or password")
    return {"message":"login succesful","username":user.username}






