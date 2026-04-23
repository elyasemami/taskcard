import datetime
from dataclasses import dataclass, field
import uuid

class card:
    id : int = uuid.uuid4()
    priority:int
    text:str
    done:bool
    time = datetime.datetime.date

    def __init__(self):
        self.id = card.id


        


