from app.models.work_item import WorkItem
import math
from app.models.history import ActionType,EntityType
from app.services.history import insert_data_history_table
from app.services.milestone_service import TRACKED_PROJECT_FIELDS

async def create_workitem(request,db,current_user):
    '''Create a workitem'''
    resp = WorkItem(
        name = request.name,
        description = request.description,
        project_id = request.project_id,
        milestone_id = request.milestone_id,
        created_by = current_user.id,
        assignee_id = request.assignee_id,
        status = request.status,
        priority = request.priority,
        work_type =  request.work_type,
        start_date = request.start_date,
        due_date = request.due_date,
        completed_at = request.completed_at
    )
    db.add(resp)
    db.commit()
    db.refresh(resp)
    data = {
            "organization_id" : resp.project.org_id,
            "action_type" : ActionType.created,
            "entity_type" : EntityType.work_item,
            "entity_id" : resp.id,
            "entity_name" : resp.name,
            "timestamp" : resp.created_at
        }
    await insert_data_history_table(data,db,current_user.id)
    return resp


async def update_workitem(request,db,work_item,current_user):
    '''Update work item '''
    updated_data = request.dict(exclude_unset = True)
    field_name,old_value,new_value = None,None,None

    for key,value in updated_data.items():
        if key in TRACKED_PROJECT_FIELDS:
            current_value = getattr(work_item, key)

            if current_value != value:
                field_name = key
                old_value = current_value
                new_value = value
                
        setattr(work_item,key,value)

    db.commit()
    db.refresh(work_item)
    data = {
            "organization_id" : work_item.project.org_id,
            "action_type" : ActionType.updated,
            "entity_type" : EntityType.work_item,
            "entity_id" : work_item.id,
            "entity_name" : work_item.name,
            "timestamp" : work_item.updated_at,
            "field_name" : field_name if field_name else None,
            "old_value" : old_value if old_value else None,
            "new_value " : new_value if new_value else None
        }
    await insert_data_history_table(data,db,current_user.id)
    return updated_data

async def get_workitem_by_id(db,workitem_id):
    '''Get workitem by id '''
    data = db.query(WorkItem).get(workitem_id)

    return data

async def delete_workitem(db, work_item,current_user):
    '''Delete work item'''
    work_item_id = work_item.id,
    work_item_name = work_item.name
    organization_id = work_item.project.org_id
    db.delete(work_item)
    db.commit()
    data = {
            "organization_id" : organization_id,
            "action_type" : ActionType.deleted,
            "entity_type" : EntityType.work_item,
            "entity_id" : work_item_id,
            "entity_name" : work_item_name,
        }
    await insert_data_history_table(data,db,current_user.id)
    return True


async def list_of_work_item(db,project_id, pagination,filter):
    '''List of work items of project'''
    query = (
    db.query(WorkItem)
    .filter(
        WorkItem.project_id == project_id
        )
    )

    if filter.status:
        query = query.filter(WorkItem.status == filter.status)
    
    total = query.count()

    work_items = (
        query
        .order_by(WorkItem.id.desc())
        .offset(pagination["offset"])
        .limit(pagination["limit"])
        .all()
    )

    total_pages = math.ceil(total / pagination["limit"])

    return {
        "items": work_items,
        "meta": {
            "page": pagination["page"],
            "limit": pagination["limit"],
            "total": total,
            "total_pages": total_pages,
        },
    }


