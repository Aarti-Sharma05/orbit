from app.models.milestone import Milestone,MilestoneStatus
import math
from app.models.history import ActionType,EntityType
from app.services.history import insert_data_history_table

TRACKED_PROJECT_FIELDS = {"status", "start_date", "due_date"}

async def create_milestones(request,db,current_user):
    '''Create Milestone'''
    data = Milestone(
        name = request.name,
        description = request.description,
        project_id = request.project_id,
        position = request.position,
        status =  request.status,
        start_date = request.start_date,
        due_date = request.due_date,
        created_by = current_user.id
    )
    db.add(data)
    db.commit()
    db.refresh(data)
    log = {
            "organization_id" : data.project.org_id,
            "action_type" : ActionType.created,
            "entity_type" : EntityType.milestone,
            "entity_id" : data.id,
            "entity_name" : data.name,
            "timestamp" : data.created_at
        }
    await insert_data_history_table(log,db,current_user.id)
    return data

async def get_milestone_by_id(db,id):
    resp = db.query(Milestone).get(id)
    return resp

async def update_milestones(request,db,milestone,user_id):
    updated_data= request.dict(exclude_unset = True)
    field_name = None
    old_value = None
    new_value = None
    for key,value in updated_data.items():
        if key in TRACKED_PROJECT_FIELDS:
            current_value = getattr(milestone, key)

            if current_value != value:
                field_name = key
                old_value = current_value
                new_value = value
        setattr(milestone,key,value)

    db.commit()
    db.refresh(milestone)
    data = {
            "organization_id" : milestone.project.org_id,
            "action_type" : ActionType.updated,
            "entity_type" : EntityType.milestone,
            "entity_id" : milestone.id,
            "entity_name" : milestone.name,
            "timestamp" : milestone.updated_at,
            "field_name" : field_name if field_name else None,
            "old_value" : old_value if old_value else None,
            "new_value " : new_value if new_value else None
        }
    await insert_data_history_table(data,db,user_id)

    return milestone

async def delete_milestones(db,milestone,current_user):
    milestone_id = milestone.id
    milestone_name = milestone.name
    organization_id = milestone.project.org_id
    db.delete(milestone)
    db.commit()
    data = {
            "organization_id" : organization_id,
            "action_type" : ActionType.deleted,
            "entity_type" : EntityType.milestone,
            "entity_id" : milestone_id,
            "entity_name" : milestone_name,
        }
    await insert_data_history_table(data,db,current_user.id)

    return True

async def list_of_milestones(db,project_id,pagination,filter):
    '''List of milestones of project'''
    query = (
    db.query(Milestone)
    .filter(Milestone.project_id == project_id))
    
    if filter.status:
        query = query.filter(Milestone.status == filter.status)

    total = query.count()

    projects = (
        query
        .order_by(Milestone.id.desc())
        .offset(pagination["offset"])
        .limit(pagination["limit"])
        .all()
    )

    total_pages = math.ceil(total / pagination["limit"])

    return {
        "items": projects,
        "meta": {
            "page": pagination["page"],
            "limit": pagination["limit"],
            "total": total,
            "total_pages": total_pages,
        },
    }