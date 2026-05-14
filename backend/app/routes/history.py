from fastapi import APIRouter,Depends,HTTPException,status
from app.services.history import history_logs
from app.core.dependency import get_db,get_user
from sqlalchemy.orm import Session
from app.models.users import User
from app.services.organization_service import get_organization_by_id
from app.schemas.history import ActivityLogFilter
from app.core.pagination import pagination_params

router = APIRouter(prefix="/activity-log",tags=["Activity log"])


@router.get("/{organization_id}")
async def get_activity_logs(organization_id : int,db: Session = Depends(get_db), current_user : User = Depends(get_user),filter : ActivityLogFilter = Depends(),pagination = Depends(pagination_params) ):
    '''Get Activity logs of an organization'''
    org  = await  get_organization_by_id(db,organization_id,current_user.id)

    if not org:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail = "Organization not found")
    is_member = any(user.id == current_user.id for user in org.users)

    if not is_member and org.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access Denied"
        )
    resp = await history_logs(db,current_user,organization_id,filter,pagination)

    return {
        "message" : "History logs"
        ,"data" : resp
    }
