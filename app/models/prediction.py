from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import Float
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text
from sqlalchemy import func

from app.database import Base

class Prediction(Base):
    __tablename__="predictions"
    id=Column(Integer,primary_key=True,autoincrement=True)
    request_id=Column(String,nullable=False)
    text=Column(Text,nullable=False)
    label=Column(String,nullable=False)
    score=Column(Float,nullable=False)
    processing_time=Column(Float,nullable=False)
    model_name=Column(String,nullable=False)
    model_version=Column(String, nullable=False, server_default="v1")
    created_at=Column(DateTime,server_default=func.now())
    