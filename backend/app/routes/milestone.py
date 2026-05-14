from fastapi import APIRouter,Depends,HTTPException,status
from app.schemas.milestone import MilestoneCreate,MilestoneUpdate
from app.services.milestone_service import create_milestones,update_milestones,delete_milestones,get_milestone_by_id
from app.core.dependency import get_db,get_user
from app.models.users import User
from sqlalchemy.orm import Session
from app.services.project_service import get_project_by_id

router = APIRouter(prefix="/milestone",tags=["milestones"])

@router.post("")
async def create_milestone(request:MilestoneCreate ,db : Session = Depends(get_db),current_user: User = Depends(get_user)):
    '''Create milestone'''
    project_data = await get_project_by_id(db,request.project_id)
    if not project_data:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Project not found")
    
    if project_data.start_date>request.start_date:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Milestone start date cannot be less than project's start date")
    
    if project_data.due_date<request.due_date:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="Milestone's end date cannot be greater than project's end date")

    resp = await create_milestones(request,db,current_user)
    return {
        "message" : "Milestone created successfully",
        "data" : {
            "id" : resp.id,
            "name" : resp.name,
            "description" : resp.description
        }
    }


@router.patch("/{milestone_id}")
async def update_milestone(milestone_id : int,request: MilestoneUpdate, db : Session = Depends(get_db), current_user : User = Depends(get_user)):
    '''Update mileston'''
    milestone = await get_milestone_by_id(db,milestone_id)
    if not milestone:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail="Milestone not found")

    resp = await update_milestones(request,db,milestone)

    return {
        "message" : "Milestone updated successsfully",
        "data" : {
            "id" : resp.id
        }
    }


@router.delete("/{milestone_id}")
async def delete_milestone(milestone_id : int, db : Session = Depends(get_db),current_user : User = Depends(get_user)):
    '''Delete milestone'''
    milestone = await get_milestone_by_id(db,milestone_id)
    if not milestone:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Milestone Not found")
    
    resp = await delete_milestones(db,milestone)

    return {
        "message" : "Milestone deleted successfully"
    }