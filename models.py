from pydantic import BaseModel
from typing import List

class NameCalorie(BaseModel):
    ingredients: str
    calorie: str

class PositionInfo(BaseModel):
    Dish: str
    Ingredients: List[str]
    Recipe: List[str]
    ###Total_Calories: List[NameCalorie]
    
   

class PositionInfoList(BaseModel):
    cuisine : List[PositionInfo]