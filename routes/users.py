from fastapi import APIRouter, HTTPException, status
from models.users import User, UserSignIn

user_router = APIRouter()

@user_router.post("/signup")
async def sign_user_up(user: User):
    existing_user = await User.find_one(User.email == user.email)
    if existing_user:
        raise HTTPException(status_code=409, detail="User already exists")
    
    await user.create()
    return {"message": "User created"}

@user_router.post("/signin")
async def sign_user_in(user: UserSignIn):
    user_exist = await User.find_one(User.email == user.email)
    if not user_exist:
        raise HTTPException(status_code=404, detail="User not found")
    
    if user_exist.password == user.password:
        return {"message": "Signed in"}
    
    raise HTTPException(status_code=401, detail="Invalid password")