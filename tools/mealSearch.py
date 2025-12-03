from typing import List, Type
from pydantic.v1 import BaseModel, Field
import os
import requests
from crewai_tools import BaseTool

class mealSearchResults(BaseModel):
    menu: str
    meal_type: str
    ingredients: str
    calorie_content: str
    recipe: str

class mealSearchInput(BaseModel):
    """Input for meal search tool,"""
    keyword: str = Field(..., description="The search keyword.")
    meal: str = Field(..., description="The type of meal to search for")
    ingredient: str = Field(..., description="The type imgredients to include")
    max_results: int =  Field(
        5, description="The maximum number of results to return."
    )

class mealSearchTool(BaseTool):
    name: str = "Search Spooncular for Menu Details"
    description: str = "Search Spooncular database based on a keyword and returns a list of menu details from the search results."
    args_schema: Type[BaseModel] = mealSearchInput

    def _run(self, meal:str, ingredient:str, keyword: str, max_results: int = 5) -> List[mealSearchResults]:
        api_key = os.getenv("SPOONCULAR_API_KEY")
        url = "https://spoonacular-recipe-food-nutrition-v1.p.rapidapi.com/recipes/complexSearch"
        params = {
            "query":meal,
            "diet": keyword,
            "includeIngredients": ingredient,
            "addRecipeInformation":"true",
            "addRecipeInstructions":"true",
            "addRecipeNutrition":"true",
            "number": max_results,
            "key": api_key
        }

        response = requests.get(url, params=params)
        response.raise_for_status()
        items = response.json().get("items", [])

        results = []
        for item in items:
            menu = item["Name of dish"]["Menu"]
            meal_type = item ["Type of meal"]["meal"]
            ingredients = item["Ingredients used in menu"]["Ingredients"]
            calorie_content = item["Calorie content of each ingredient"]["Calorie content"]
            recipe = item["How meal is prepared"]["Recipe"]
            results.append(mealSearchResults(
                menu = menu,
                meal_type = meal_type,
                ingredients = ingredients,
                calorie_content = calorie_content,
                recipe = recipe
            ))
        
        return results
            