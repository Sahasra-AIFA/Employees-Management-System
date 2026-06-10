from fastapi import HTTPException, status
from app.schemas.user_schema import UserCreate
from app.schemas.login_schema import Login
from app.middleware.auth import verify_password, create_access_token, hash_password
from app.db_handle.user_model import User

def login(user: Login, db):

    db_user = db.query(User).filter(
        User.username == user.username
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    if not verify_password(
        user.password,
        db_user.password
    ):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        {
            "sub": db_user.username
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }

def create_user(
    user: UserCreate,
    db
):

    new_user = User(
        username=user.username,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()

    return {"message": "User created"}

def profile(current_user):
    return {
        "username": current_user.username
    }
