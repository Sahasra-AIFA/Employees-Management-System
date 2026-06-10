from app.repository.user_repository import login, create_user, profile

async def login_service(user, db):
    return login(user, db)

async def create_user_service(user,db):
    return create_user(user,db)

async def profile_service(current_user):
    return profile(current_user)

