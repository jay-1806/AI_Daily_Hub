from pydantic import BaseModel
from typing import List

class Challenge(BaseModel):
    id: int
    title: str
    description: str
    difficulty: str
    timeEstimate: str
    category: str
    hints: List[str]
    solution: str = ""

class Tool(BaseModel):
    id: int
    name: str
    description: str
    category: str
    pricing: str
    url: str
    logo: str
    features: List[str]