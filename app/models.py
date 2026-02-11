from pydantic import BaseModel
from datetime import datetime

class Message(BaseModel):
    client_id : str
    content : str
    timestamp : datetime