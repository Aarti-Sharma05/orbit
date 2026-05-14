from app.models.refresh_token import RefreshToken

def get_refresh_token(refresh_token,db):
    return db.query(RefreshToken).filter(RefreshToken.token == refresh_token,RefreshToken.is_revoked == False).first()

def store_refresh_token_db(refresh_token,expiry,user_id,db):
    token = RefreshToken(
        token = refresh_token,
        user_id = user_id,
        expires_at = expiry
    )
    db.add(token)
    db.commit()
    db.refresh(token)

    return token

def revoke_token(token,db):
    token.is_revoked = True
    db.add(token)
    db.commit()
    db.refresh(token)

    return True

def user_logout(token,db,user_id):
    refresh_token = db.query(RefreshToken).filter(
        RefreshToken.token==token,
        RefreshToken.user_id==user_id
    ).first()

    db.delete(refresh_token)
    db.commit()
    return True

async def change_password(password, db, user):
    '''change password '''
    user.password = password
    db.commit()
    db.refresh(user)
    return user