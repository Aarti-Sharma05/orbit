from fastapi import APIRouter,HTTPException,Depends,status,Request
from fastapi.responses import JSONResponse
from app.schema.users import UserCreate,UserUpdate
from secrets import randbelow
from app.services.redis_service import RedisService
from app.tasks.email import send_email
from app.services.user_service import create_user,get_user_by_email,update_user
from app.core.dependency import get_db,get_user
from sqlalchemy.orm import Session
import json
from app.core.security import hash_password,verify_password,create_access_token,create_refresh_token,decode_access_token,hash_token
from datetime import datetime,timedelta
from app.core.config import Settings
from app.services.auth_service import store_refresh_token_db,get_refresh_token,revoke_token,user_logout
from app.utils.email_templates import send_otp_template
from app.schema.auth import VerifyOTP,ResendOTP,Login

settings = Settings()

router = APIRouter(prefix="/auth",tags=["Auth"])

@router.post("/register")
async def register(request: UserCreate):
    '''Register user with email'''
    email = request.email
    otp = randbelow(900000) + 100000  
    data = {
        "username" : request.username,
        "email" : email,
        "password" : hash_password(request.password)
    }
    redis = RedisService()
    await redis.set_value(f"register:{email}",json.dumps(data),ex=1800)
    await redis.set_value(f"otp:{email}",otp)
    message = send_otp_template(otp)
    send_email.delay(to = email,subject= "OTP verification",message = message)
    return {
        "message" : "OTP sent to registered email"
    }
    
@router.post("/verify_otp")
async def verify_otp(request : VerifyOTP, db: Session = Depends(get_db) ):
    '''Verify OTP of user'''
    email = request.email
    response_otp = request.otp
    redis = RedisService() 
    user_data = await redis.get(f"register:{email}")
    print(f" User data { user_data}")
    if user_data is None:
        raise HTTPException(
            status_code=400,
            detail="Registration session expired. Please register again."
        )
    
    stored_otp = await redis.get(f"otp:{email}")

    if not stored_otp:
        raise HTTPException(status_code = 404, detail = "OTP expired or Not found")
    
    if stored_otp != response_otp:
        raise HTTPException(status_code = 400, detail = f"Invalid otp {stored_otp} and {response_otp} ")
    user_data = json.loads(user_data)  
    user = create_user(user_data,db)
    await redis.delete(f"otp:{email}")
    await redis.delete(f"register:{email}")

    return {
        "message" : "User created successfully",
        "data"  : {
                    "user_id" : user.id,
                    "username" : user.username,
                    "email" : user.email
            }
    }
    
@router.post("/resend-otp")
async def resend_otp(request: ResendOTP):
    '''resend otp to user'''
    email = request.email
    otp = randbelow(900000) + 100000
    redis = RedisService()
    user_data = await redis.get(f"register:{email}")
    if user_data is None:
        raise HTTPException(
            status_code=400,
            detail="Registration session expired. Please register again."
        )
    
    await redis.set_value(f"otp:{email}",otp)
    message = send_otp_template(otp)
    send_email.delay(to=email,subject= "OTP verification",message = message)
    return {
        "message" : "OTP sent to registered email"
    }
    
@router.post("/login")
async def login(request: Login,db: Session = Depends(get_db)):
    '''Login with jwt token'''
    
    email = request.email
    password = request.password
    user = await get_user_by_email(email,db)
    if not user:
        raise HTTPException(
            status_code = 404,
            detail = "User not found"
        )
    
    if not verify_password(password, user.password):
        raise HTTPException(
            status_code = 400,
            detail = "Incorrect Password"
        )
    
    expiry = datetime.now() + timedelta(days=settings.REFRESH_TOKEN_EXPIRE)
    access_token = create_access_token({"user_id": user.id})
    refresh_token = create_refresh_token({"user_id": user.id},expiry)
    refresh_token_hash = hash_token(refresh_token)
    store_refresh_token_db(refresh_token_hash,expiry,user.id,db)
    response = JSONResponse(
        content = {
            "message" : "Login Successfully",
            "access_token" : access_token
        }
    )
    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=False    
    )
    return response
    
@router.post("/refresh-token")
async def refresh_token(request: Request,db: Session = Depends(get_db)):
    '''Generates Refresh token'''
    refresh_token = request.cookies.get("refresh_token")
    payload = decode_access_token(request.cookies.get(refresh_token))
    if not payload:
        raise HTTPException(status_code = 400, detail = "Invalid refresh token")
    
    token =  get_refresh_token(hash_token(refresh_token),db)
    if not token or token.expires_at < datetime.utcnow():
        raise HTTPException(status_code = 401,detail="Token revoked")
    
    revoke_token(token,db)
    access_token = create_access_token({"user_id": payload.get("user_id")})
    new_refresh_token = create_refresh_token({"user_id": payload.get("user_id")},token.expires_at)
    refresh_token_hash = hash_token(new_refresh_token)
    store_refresh_token_db(refresh_token_hash,token.expires_at,payload.get("user_id"),db)
    response = JSONResponse(
        content={
        "access_token" : access_token,
        "message" : "Token generated successfully"
    })
    response.set_cookie(
        key="refresh_token",
        value = new_refresh_token,
        httponly=True,
        secure=False    
    )
    return response
    
@router.patch("/user")
async def updateuser(request: UserUpdate,db : Session = Depends(get_db),current_user = Depends(get_user)):
    response = await update_user(request,db,current_user=current_user)
    return {
        "message" : "User updated successfully",
        "data" : {
            "updated_data" : response
        }
    }

@router.post("/logout")
async def logout(request:Request,db: Session = Depends(get_db),current_user = Depends(get_user)):
    '''Logout User'''
    refresh_token = get_refresh_token(hash_token(request.cookies.get("refresh_token")),db=db)
    if not refresh_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired refresh token"
        )
    
    response = user_logout(hash_token(request.cookies.get("refresh_token")),db,current_user.id)
    return {
        "message" : "Logout successfully",
        "data" : None
    }