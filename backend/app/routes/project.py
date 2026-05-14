from fastapi import APIRouter,Depends,HTTPException,status
from app.core.dependency import get_db,get_user
from app.schemas.project import ProjectCreate,ProjectUpdate,ProjectMilestoneFilter,ProjectWorkItemFilter
from app.models.users import User
from sqlalchemy.orm import Session
from app.services.project_service import create_projects,get_project_by_id,update_projects,dlt_project
from app.services.milestone_service import list_of_milestones
from app.core.pagination import pagination_params
from app.services.work_item import list_of_work_item
from app.services.organization_service import get_organization_by_id,get_organization_by_user_id


router = APIRouter(prefix="/project",tags=["Project"])

@router.post("")
async def create_project(request: ProjectCreate,current_user : User = Depends(get_user),db: Session = Depends(get_db) ):
    organization = await get_organization_by_id(db,request.org_id,current_user.id)
    if not organization:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail = "Organization not found")
    response = await create_projects(request,db,current_user.id)
    return {
        "message" : "Project created successfully",
        "data" : {
            "id"  : response.id,
            "name" : response.name,
            "created_at" : response.created_at
        }
    }

@router.patch("/{project_id}")
async def update_project(
    project_id : int,
    request: ProjectUpdate,
    current_user : User = Depends(get_user),
    db: Session = Depends(get_db)):
    '''Update projects '''
    project = await get_project_by_id(db,project_id)

    if not project:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Project not found")

    response = await update_projects(request,db,project,current_user.id)

    return {
        "message" : "Project updated successfully",
        "data" : {
            "id" : response.id,
            "name" : response.name
        }
    }

@router.delete("/{project_id}")
async def delete_project(project_id : int , db : Session= Depends(get_db),current_user: User = Depends(get_user)):
    '''Delete project (only possible by owner of project)'''
    resp = await get_project_by_id(db,project_id)
    if not resp:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail = "Project not found ")
    
    if resp.owner != current_user.id:
        raise HTTPException(status_code = status.HTTP_403_FORBIDDEN,detail = "Project cannot be deleted")
    
    await dlt_project(db,resp,current_user)

    return {
        "message" : "Project deleted successfully"
    }

@router.get("/{project_id}/milestones")
async def get_project_milestone(project_id : int, db : Session = Depends(get_db),current_user : User = Depends(get_user),pagination = Depends(pagination_params),filter: ProjectMilestoneFilter = Depends()):
    '''Get project's milestone'''
    resp = await get_project_by_id(db,project_id)
    if not resp:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail = "Project not found ")
    
    org = await get_organization_by_id(db,resp.org_id,current_user.id)

    if not org:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail = "Project not found")
    
    data = await list_of_milestones(db,project_id,pagination,filter)

    return {
        "message" : "List of milestones",
        "data" : data["items"],
        "meta" : data["meta"]
    } 

@router.get("/{project_id}/work-items")
async def get_project_work_items(project_id : int, db : Session = Depends(get_db),current_user : User = Depends(get_user),pagination = Depends(pagination_params),filter : ProjectWorkItemFilter = Depends()):
    '''Get project's work items'''
    resp = await get_project_by_id(db,project_id)
    if not resp:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND,detail = "Project not found ")
    
    org = await get_organization_by_id(db,resp.org_id,current_user.id)
    
    if not org:
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND, detail = "Project not found")
    
    data = await list_of_work_item(db,project_id,pagination,filter)

    return {
        "message" : "List of work item",
        "data" : data["items"],
        "meta" : data["meta"]
    } 
