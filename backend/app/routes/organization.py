from fastapi import APIRouter,Depends,status,HTTPException
from app.core.dependency import get_db,get_user
from app.services.organization_service import *
from app.services.organization_service import link_user_organization
from sqlalchemy.orm import Session
from app.models.users import User
from app.core.security import generate_token,hash_token
from app.tasks.email import send_email
from app.services.user_service import get_user_by_email
from datetime import datetime,timedelta
from app.utils.email_templates import send_invite_template
from app.schemas.organization import OrganizationCreate,InviteUser,JoinLink,OrganizationFilter,OrganizationUpdate,OrganizationProjectsFilter
from app.core.pagination import pagination_params
from app.services.project_service import list_of_projects

router = APIRouter(prefix="/organization",tags=["Organizatons"])

@router.post("")
async def generate_organization(request: OrganizationCreate,db : Session =  Depends(get_db),current_user : User = Depends(get_user)):
    response = await create_organization(request,db,current_user)
    return {
        "message" : "Organization created successfully",
        "data" : {
            "id" : response.id,
            "name" : response.name,
            "email" : response.email,
            "owner_id" : response.owner_id
        } 
    }
    
@router.get("")
async def list_organization(db : Session = Depends(get_db),current_user: User = Depends(get_user),pagination= Depends(pagination_params),filter : OrganizationFilter = Depends()):
    response = await organization_list(db,current_user,pagination = pagination,filter = filter)
    return {
        "message" : "List of organization",
        "data" : response["items"],
        "meta" : response["meta"]
    }

@router.get("/{organization_id}")
async def get_organization(organization_id : int,db: Session = Depends(get_db),current_user : User = Depends(get_user)):
    '''Get organization details '''
    organization = await get_organization_by_id(db,organization_id,current_user.id)
    return {
        "message" : "Organization details",
        "data" : organization
    }

@router.get("/{organization_id}/users")
async def get_organizations_user(organization_id : int,pagination = Depends(pagination_params), db: Session = Depends(get_db), current_user : User = Depends(get_user)):
    organization_users = await get_organization_user_by_id(db,organization_id,current_user,pagination)
    return {
         {
        "message" : "List of Users",
        "data" : organization_users["items"],
        "meta" : organization_users["meta"]
      }
    }

@router.patch("/{organization_id}")
async def update_organization(request: OrganizationUpdate,organization_id : int ,db : Session = Depends(get_db),current_user: User = Depends(get_user)):
    organization = await get_organization_by_id(db,organization_id,current_user.id)
    if not organization:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Organization not found")
    
    if organization.owner_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Access Restricted")
    
    response = await update_organizations(request,db,organization)

    return {
        "message" : "Organization updated successfully",
        "data" : response
    }

@router.delete("/{organization_id}")
async def delete(
    organization_id : int,
    db : Session = Depends(get_db),
    current_user : User = Depends(get_user)
):
    organization = get_organization_by_id(db,organization_id)
    if not organization:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Organization Not found")
    
    if organization.owner_id!=current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Restricted access")
    
    db.delete(organization)
    db.commit()

    return {
        "message" : "Organization deleted successfully"
    }

@router.post("/send-invite")
async def invite_user(request: InviteUser,db: Session = Depends(get_db),current_user: User = Depends(get_user)):
    '''Send the invite link to user to join the organization'''

    organization = await get_organization_by_id(db,id=request.organization_id)
    user = await get_user_by_email(request.user_email,db=db)

    if not organization:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Organization Not found")
    
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")
    
    if user.id == current_user.id:
        raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST, detail="You cannot invite yourself")
    
    if organization.owner_id != current_user.id:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN,detail="Restricted access")
    
    if user in organization.users:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail = "User already member")
    
    token = generate_token()
    data = {
        "user_id" : user.id,
        "organization_id" : organization.id,
        "token" : hash_token(token),
        "expires_at" : datetime.now() + timedelta(days=3)
    }
    response = await invite_user_organization(db,data)
    message = await send_invite_template(org_name=organization.name,token= token,invite_link="test",inviter_name=current_user.username)
    send_email.delay(to = user.email,subject= f"Invite Link to join {organization.name}",message = message)
    return {
        "message" : "Invite Link sent successfully",
        "data" : {
            "organization_invite_id" : response.id,
            "organization_id" : response.org_id,
            "user_id" : response.invite_user_id
        }
    }
    
@router.post("/join-link")
async def join_organization(request: JoinLink, db: Session= Depends(get_db)):
    '''Join the organization via invite link'''
    token = request.token
    user_invite = await get_user_organization_invite(db,hash_token(token))
    if not user_invite:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Invalid or expired token")
    
    response = await link_user_organization(db,user_invite.invite_user_id, user_invite.org_id)
    return {
        "message" : "Organization Joined successfully",
        "data" : {
            "id" : response.id,
            "joined_at" : response.created_at
        }
    }

@router.get("/{organization_id}/projects")
async def get_projects(
    organization_id : int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_user),
    pagination = Depends(pagination_params),
    filter : OrganizationProjectsFilter = Depends()
):
    '''Get projects of organization'''
    organization = await get_organization_by_id(db,organization_id,current_user.id)
    if not organization:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Organization not found")
    
    response = await list_of_projects(db,organization_id,current_user,pagination = pagination,filter = filter)
    return {
        "message" : "List of Projects",
        "data" : response["items"],
        "meta" : response["meta"]
    } 

@router.get("/{organization_id}/joined-users")
async def list_of_users_joined(
    organization_id : int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_user),
    pagination = Depends(pagination_params),
    ):
    '''Get list of joined users of organization'''
    organization = await get_organization_by_id(db,organization_id,current_user.id)
    if not organization:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Organization not found")
    
    response = await list_of_user_joined(db,organization_id,current_user,pagination = pagination)
    return {
        "message" : "List of Joined users",
        "data" : response["items"],
        "meta" : response["meta"]
    } 