from fastapi import APIRouter,Depends,HTTPException,status
from app.core.dependency import get_db,get_user
from sqlalchemy.orm import Session
from app.schemas.work_item import WorkItemCreate,WorkItemUpdate
from app.models.users import User
from app.services.work_item import create_workitem,update_workitem,get_workitem_by_id,delete_workitem

router = APIRouter(prefix="/work-item",tags=["work-item"])

@router.post("")
async def create_work_item(request: WorkItemCreate,db : Session = Depends(get_db),current_user : User = Depends(get_user)):
    '''Create Work Items'''
    resp = await create_workitem(request,db,current_user)

    return {
        "message" : "Work Item created successfully",
        "data" : {
            "id" : resp.id,
            "name" : resp.name
        }
    }

@router.patch("/{work_item_id}")
async def update_work_item(work_item_id : int,request: WorkItemUpdate,db : Session = Depends(get_db),current_user : User = Depends(get_user)):
    work_item = await get_workitem_by_id(db,work_item_id)
    if not work_item:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "Work item not found")
    
    await update_workitem(request,db,work_item,current_user)
    return {
        "message" : "Work Item updated successfully",
        "data" : {
            "id" : work_item.id,
        }
    }

@router.delete("/{work_item_id}")
async def delete_work_item(work_item_id : int, db : Session = Depends(get_db),current_user : User = Depends(get_user)):
    work_item =await get_workitem_by_id(db,work_item_id)
    if not work_item:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND, detail = "work item not found")
    
    await delete_workitem(db,work_item_id,current_user)
    return {
        "message" : "Work item deleted successfully"
    }