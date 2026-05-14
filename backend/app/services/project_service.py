from app.models.projects import Project
import math
from app.services.history import insert_data_history_table
from app.models.history import ActionType,EntityType
from app.services.milestone_service import TRACKED_PROJECT_FIELDS

async def create_projects(req,db,user_id):
    '''Create a project'''
    response = Project(
        name = req.name,
        description =req.description,
        status = req.status,
        owner = user_id,
        org_id = req.org_id,
        start_date = req.start_date,
        due_date = req.due_date
    )
    db.flush(response)
    data = {
            "organization_id" : response.org_id,
            "action_type" : ActionType.created,
            "entity_type" : EntityType.project,
            "entity_id" : response.id,
            "entity_name" : response.name,
            "timestamp" : response.created_at
        }
    await insert_data_history_table(data,db,user_id)

    return response

async def list_of_projects(db,organization_id,current_user_id, pagination,filter):
    '''List of projects of organization'''
    query = (
    db.query(Project)
    .join(Project.organization)
    .filter(
        Project.org_id == organization_id
        )
    )
    if filter.status:
        query = query.filter(Project.status == filter.status)
    
    if filter.owner:
        query= query.filter( Project.owner == filter.owner)

    if filter.start_date and filter.due_date:
        query = query.filter(Project.start_date>=filter.start_date, Project.due_date<=filter.due_date)

    total = query.count()

    projects = (
        query
        .order_by(Project.id.desc())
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

async def get_project_by_id(db, project_id):
    '''Get project by id'''
    response = db.query(Project).get(project_id)
    return response


async def update_projects(request,db,project,user_id):
    '''Update organization '''
    updated_data= request.dict(exclude_unset = True)

    field_name,old_value,new_value = None,None,None

    for key,value in updated_data.items():
        if key in TRACKED_PROJECT_FIELDS:
            current_value = getattr(project, key)

            if current_value != value:
                field_name = key
                old_value = current_value
                new_value = value

        setattr(project,key,value)

    db.commit()
    db.refresh(project)
    data = {
            "organization_id" : project.org_id,
            "action_type" : ActionType.updated,
            "entity_type" : EntityType.project,
            "entity_id" : project.id,
            "entity_name" : project.name,
            "timestamp" : project.updated_at,
            "field_name" : field_name if field_name else None,
            "old_value" : old_value if old_value else None,
            "new_value " : new_value if new_value else None
        }
    await insert_data_history_table(data,db,user_id)

    return project

async def dlt_project(db,project,current_user):
    '''delete project'''
    project_id = project.id
    project_name = project.name
    organization_id = project.org_id
    db.delete(project)
    db.commit()

    data = {
            "organization_id" :  organization_id,
            "action_type" : ActionType.deleted,
            "entity_type" : EntityType.project,
            "entity_id" : project_id,
            "entity_name" : project_name,
        }
    await insert_data_history_table(data,db,current_user.id)

    
    return True

