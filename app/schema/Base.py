from pydantic import BaseModel
from datetime import datetime
from uuid import UUID


class BaseSchema(BaseModel):
    pass

class BaseResponse(BaseModel):
    id : UUID
    created_at : datetime