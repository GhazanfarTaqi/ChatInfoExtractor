from pydantic import BaseModel
from typing import Literal
from enum import Enum



class Sentiment(str, Enum):
    POSITIVE = "Positive"
    NEUTRAL = "Neutral"
    NEGATIVE = "Negative"

class Priority(str, Enum):
    HIGH = "High",
    LOW = "Low",
    Moderate = "Moderate"

class Information(BaseModel):

    CustomerName : str
    issue : str
    priority : Priority
    sentiment : Sentiment