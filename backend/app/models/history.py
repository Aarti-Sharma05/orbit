from sqlalchemy import Integer,Text,String,DateTime,Column,ForeignKey,Enum
from app.db.base import Base
import enum
from  datetime import datetime
from sqlalchemy.orm import relationship

class EntityType(enum.Enum):
    project = "project"
    work_item = "work_item"
    milestone = "milestone"

class ActionType(enum.Enum):
    created = "created"
    updated = "updated"
    deleted = "deleted"


class History(Base):
    '''History table for activity logs'''
    __tablename__ = "history"

    id = Column(Integer,primary_key=True)

    organization_id = Column(Integer, ForeignKey("organizations.id"),nullable=False)
    # by who
    action_by = Column(Integer,ForeignKey("users.id"))
    # what action
    action_type = Column(Enum(ActionType),nullable = False)
    # where 
    entity_type = Column(Enum(EntityType),nullable= False)

    #which record
    entity_id = Column(Integer,nullable= False)
    entity_name = Column(String,nullable =False)

    #field name
    field_name = Column(String , nullable = True)
    old_value = Column(String)
    new_value = Column(String)

    timestamp = Column(DateTime,default = datetime.utcnow)

    user = relationship("User")
    organization = relationship("Organization")


