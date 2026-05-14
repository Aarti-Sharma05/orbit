from app.models.users import User

def create_user(request,db):
    user = User(
        username = request["username"],
        email = request["email"],
        password = request["password"],
        is_active = True
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    return user

async def get_user_by_email(email,db):
    user = db.query(User).filter(User.email == email).first()
    return user

async def get_user_by_id(id,db):
    user = db.query(User).get(id)
    return user

async def update_user(data,db,current_user):
    updated_data = data.dict(exclude_unset = True)
    for key,values in updated_data.items():
        setattr(current_user,key,values)
    
    db.commit()
    
    return updated_data
