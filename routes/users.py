from fastapi import APIRouter, HTTPException, status, Depends
from sqlmodel import Session, select
from database.connection import get_session
from models.users import User, UserSignIn

user_router = APIRouter(
    tags=["User"]
)

@user_router.post("/signup")
async def sign_new_user(user: User, session: Session = Depends(get_session)) -> dict:
    # ѕровер€ем, существует ли пользователь с таким email
    statement = select(User).where(User.email == user.email)
    existing_user = session.exec(statement).first()
    
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with supplied email exists already."
        )
    
    session.add(user)
    session.commit()
    session.refresh(user)
    
    return {
        "message": "User created successfully"
    }

@user_router.post("/signin")
async def sign_user_in(user: UserSignIn, session: Session = Depends(get_session)) -> dict:
    statement = select(User).where(User.email == user.email)
    user_exist = session.exec(statement).first()
    
    if not user_exist:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User with email does not exist."
        )
    
    if user_exist.password == user.password:
        return {
            "message": "User signed in successfully."
        }
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid details passed."
    )