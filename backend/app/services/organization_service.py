from app.models.organization import Organization,User_Organization,OrganizationInvite
from sqlalchemy.orm import selectinload
from sqlalchemy import or_
from datetime import datetime
import math

async def create_organization(request,db,current_user):
    '''Create organization of user'''
    name = request.name
    email = request.email
    owner_id = current_user.id
    data = Organization(
        name = name,
        email = email,
        owner_id = owner_id,
        is_active = True,
    )
    db.add(data)
    db.flush()
    print(f" Response {data}")
    organization_user = User_Organization(
        user_id = current_user.id,
        organization_id = data.id
    )
    db.add(organization_user)
    db.commit()
    return data

async def organization_list(db,current_user,pagination,filter):
    '''List of all organization user is linked to'''
    query = db.query(Organization).filter(
        or_(
        Organization.owner_id == current_user.id,
        Organization.users.any(id=current_user.id),
    ))
    if filter.is_active:
        query = query.filter(Organization.is_active == filter.is_active)
    
    total = query.count()

    organizations = (
        query
        .order_by(Organization.id.desc())
        .offset(pagination["offset"])
        .limit(pagination["limit"])
        .all()
    )

    total_pages = math.ceil(total / pagination["limit"])

    return {
        "items": organizations,
        "meta": {
            "page": pagination["page"],
            "limit": pagination["limit"],
            "total": total,
            "total_pages": total_pages,
        },
    }

async def get_organization_by_id(db,id,user_id):
    '''Get Organization by id'''
    response = db.query(Organization).filter(
        Organization.id==id,
        or_(
        Organization.owner_id == user_id,
        Organization.users.any(id=user_id)
    )).first()
    return response

async def get_organization_by_user_id(db,current_user):
    '''Get Organization by id'''
    response = db.query(Organization).filter(
        or_(
        Organization.owner_id == current_user.id,
        Organization.users.any(id=current_user.id)
    )).first()
    return response


async def get_organization_user_by_id(db, id, current_user,pagination):
    '''Get organization's user's '''
    query = db.query(Organization).options(selectinload(Organization.users)).filter(
        Organization.id == id,
        or_(
        Organization.owner_id == current_user.id,
        Organization.users.any(id=current_user.id)
    ))
    total = query.count()

    users = (
        query
        .order_by(Organization.users.id.desc())
        .offset(pagination["offset"])
        .limit(pagination["limit"])
        .all()
    )

    total_pages = math.ceil(total / pagination["limit"])

    return {
        "items": users,
        "meta": {
            "page": pagination["page"],
            "limit": pagination["limit"],
            "total": total,
            "total_pages": total_pages,
        },
    }
    
async def update_organizations(request,db,organization):
    '''Update organization '''
    updated_data= request.dict(exclude_unset = True)

    for key,value in updated_data.items():
        setattr(organization,key,value)

    db.commit()

    return updated_data

async def invite_user_organization(db,request):
    '''store token,org id and user id in Organization Invite table'''
    data = OrganizationInvite(
        token = request.get("token"),
        org_id = request.get("organization_id"),
        invite_user_id = request.get("user_id"),
        expires_at = request.get("expires_at")
    )

    db.add(data)
    db.commit()
    db.refresh(data)
    return data

async def get_user_organization_invite(db,token: str):
    '''Check whether the data exist'''
    data = db.query(OrganizationInvite).filter(OrganizationInvite.token == token,OrganizationInvite.expires_at>datetime.utcnow()).first()
    return data

async def link_user_organization(db,user_id, organization_id):
    '''Join user to organization'''
    response = User_Organization(
        user_id = user_id,
        organization_id = organization_id
    )
    db.add(response)
    db.commit()
    db.refresh(response)
    return response

async def list_of_user_joined(db,organization_id,current_user_id, pagination):
    '''List of users joined in organization'''
    query = (
    db.query(User_Organization)
    .filter(
        User_Organization.organization_id == organization_id,
        User_Organization.user_id != current_user_id
        )
    )
    
    total = query.count()

    user_joined = (
        query
        .order_by(User_Organization.id.desc())
        .offset(pagination["offset"])
        .limit(pagination["limit"])
        .all()
    )

    total_pages = math.ceil(total / pagination["limit"])

    return {
        "items": user_joined,
        "meta": {
            "page": pagination["page"],
            "limit": pagination["limit"],
            "total": total,
            "total_pages": total_pages,
        },
    }
