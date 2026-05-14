from pydantic import BaseModel
from typing import Optional
from app.models.history import ActionType,EntityType

class ActivityLogFilter(BaseModel):
    entity_type : Optional[EntityType] = None
    action_by: Optional[int] = None
    action_type : Optional[ActionType] = None