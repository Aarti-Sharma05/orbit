from app.models.history import History
import math


async def insert_data_history_table(request,db,current_user):
    history = History(
        organization_id = request["organization_id"],
        action_by = current_user,
        action_type = request["action_type"],
        entity_type = request["entity_type"],
        entity_id = request["entity_id"],
        entity_name = request["entity_name"],
        field_name=request.get("field_name"),
        old_value=request.get("old_value"),
        new_value=request.get("new_value"),

        timestamp=request.get("timestamp")
    )
    
    db.add(history)
    db.commit()
    db.refresh(history)

    return history

async def history_logs(db,current_user,organization_id, filter,pagination):
    '''History logs '''
    query = (
    db.query(History)
    .filter(
        History.organization_id == organization_id)
    )

    if filter.entity_type:
        query = query.filter( History.entity_type == filter.entity_type)

    if filter.action_type:
        query = query.filter(History.action_type == filter.action_type)
    
    if filter.action_by:
        query= query.filter(History.action_by == filter.action_by)

    total = query.count()
    logs = (
        query
        .order_by(History.id.desc())
        .offset(pagination["offset"])
        .limit(pagination["limit"])
        .all()
    )

    total_pages = math.ceil(total / pagination["limit"])

    return {
        "items": logs,
        "meta": {
            "page": pagination["page"],
            "limit": pagination["limit"],
            "total": total,
            "total_pages": total_pages,
        },
    }
    