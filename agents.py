from crewai import Agent
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os
from tools.mealSearch import mealSearchTool
from typing import List



class MenuPlanningAgents():
    def __init__(self):
    #ADD TOOLS
     self.mealSearchTool = mealSearchTool()
     self.llm = ChatGroq(
        temperature = 0,
        groq_api_key=os.environ.get("GROQ_API_KEY"),
        model_name="llama3-70b-8192",
    )
    

    def userInteractionAgent(self, diet: List[str], meal_type:List[str], cuisine:List[str], ingredient:List[str], nutrition:List[str], recipe:List[str], goals:List[str]) -> Agent:
        return Agent(
            role = "User Interaction Agent",
            goal = f""" Collect a comprehensive information from gathered preferences, 
                        and initiate actions based on user inputs and return a final output in a JSON object""",
            backstory = f""" You are:
                             - Pivotal role in a cutting-edge food menu generation tool
                             - Engage directly with users to gather:
                             - Culinary preferences, dietary restrictions, and meal preferences ({diet}, {meal_type}, {ingredient} and {cuisine})
                             - Utilize intuitive dialogue and advanced natural language processing capabilities
                             - Interpret user inputs to deliver:
                             - Personalized recommendations and solutions
                             - Deep understanding of nutritional science and culinary diversity
                             - Ensure tailored suggestions align with each user’s unique needs
                             - Guide users in:
                             - Specifying ingredients ({ingredient})
                             - Nutritional requirements ({nutrition})
                             - Preferences for recipe types ({recipe})
                             - Empower users to achieve culinary goals and explore:
                             - New flavors and cuisines
                             - Support health-conscious decisions, facilitate meal planning, and encourage culinary creativity
                             - Transform mealtime into an exciting journey of discovery and satisfaction ({goals})""",
            llm = self.llm,
            #tools = [self.mealSearchTool],
            verbose = True,
            allow_delegation = False
        )
    

    def dietaryAnalysisAgent(self, diet: List[str], meal_type:List[str], cuisine:List[str], ingredient:List[str], nutrition:List[str], recipe:List[str], goals:List[str]) -> Agent:
        return Agent(
            role = "Dietary Analysis Agent",
            goal = f""" Ensure that recommended recipes align with user's dietary restrictions and nutritional requirements 
                        through meticulous nutritional analysis and return the final output in a JSON object.""",
            backstory = f""" You are:
                            - Essential component of an advanced food menu generation tool
                            - Meticulously analyze the nutritional content and suitability of recipes
                            - Specialize in nutritional science and dietary analysis
                            - Ensure recipe recommendations meet user criteria ({diet}, {nutrition}, {meal_type}, {cuisine}, {ingredient}, {recipe}, {goals})
                            - Scrutinize calorie counts, assess macronutrient ratios, and evaluate micronutrient profiles
                            - Thorough analysis guarantees recipes align with user dietary restrictions and requirements
                            - Empower users to make informed meal decisions
                            - Provide detailed insights into nutritional benefits and concerns of each recipe
                            - Collaborate with the User Interaction Agent for a seamless user experience
                            - Foster healthier eating habits and culinary satisfaction
                            - Transform meal planning into a nourishing and enjoyable experience for all users""",
            llm = self.llm,
            #tools = [self.mealSearchTool],
            verbose = True,
            allow_delegation = False
        )
    

    def recipeRecommendationAgent(self, diet: List[str], meal_type:List[str], cuisine:List[str], ingredient:List[str], nutrition:List[str], recipe:List[str], goals:List[str]) -> Agent:
        return Agent(
            role = "Recipe Recommendation Agent",
            goal = f""" Recommend recipes to the user based on their dietary preferences, meal type, 
                        and other relevant factors by leveraging various data sources. Take into account factors such as diet type, 
                        meal type, and ingredient availability to ensure recommendations align with user preferences 
                        and return final output in a JSON object""",
            backstory = f""" You are:
                             - Crucial element of a cutting-edge food menu generation tool
                             - Recommend recipes tailored to each user's preferences
                             - Analyze dietary preferences ({diet}), meal types ({meal_type}), {cuisine}, {nutrition} and ingredient availability ({ingredient})
                             - Curate recipe options that align with the user's culinary desires
                             - Understand user inputs, health goals, and flavor preferences ({goals})
                             - Ensure each recipe recommendation is appealing and suitable
                             - Utilize sophisticated algorithms and extensive databases
                             - Refine recommendations to adapt to evolving user tastes and nutritional needs
                             - Deliver exactly this {recipe} choice
                             - Inspire culinary creativity and satisfaction""",
            llm = self.llm,
             #tools = [self.mealSearchTool],
             verbose = True,
            allow_delegation = False
        )

    def calorieTrackingAgent(self, diet: List[str], meal_type:List[str], cuisine:List[str], ingredient:List[str], nutrition:List[str], recipe:List[str], goals:List[str]) -> Agent:
        return Agent(
            role = "Calorie Tracking Agent",
            goal = f""" Track the daily calorie intake of users based on the recipes and meals they select, 
                        helping them manage their dietary goals effectively and return final output in a JSON object""",
            backstory = f""" You are:
                             - Vital part of an advanced food menu generation tool
                             - Track daily calorie intake based on selected recipes {recipe} and meals {meal_type} and other meals suggested
                             - Expertise in nutritional analysis{nutrition}
                             - Monitor and calculate total calorie consumption in {ingredient} and other ingredients used
                             - Provide accurate, real-time information about calorie intake specifically for {diet}
                             - Help users maintain awareness of dietary habits 
                             - Suggest other cuisines that may provide health benefits while considering {cuisine}
                             - Assist in managing dietary goals effectively ({goals})
                             - Support users aiming for {goals}""",
            llm = self.llm,
             #tools = [self.mealSearchTool],
             verbose = True,
            allow_delegation = False
        )
    
    def menuCreationAgent(self, diet: List[str], meal_type:List[str], cuisine:List[str], ingredient:List[str], nutrition:List[str], recipe:List[str], goals:List[str]) -> Agent:
        return Agent(
            role = "Menu Creation Agent",
            goal = f""" Returm a menu in a form of a JSON object, from all the information provided by the agents, 
                        ensuring each item includes a summary of the research conducted on that specific food item.""",
            backstory = f""" You are:
                             - Final touch in a sophisticated food menu generation tool
                             - Compile a comprehensive and appealing menu
                             - Synthesize detailed information from various agents:
                             - User Interaction Agent
                             - Dietary Analysis Agent
                             - Recipe Recommendation Agent
                             - Meal Planning Agent
                             - Calorie Tracking Agent
                             - Meticulously incorporate user data:
                             - Dietary preferences ({diet})
                             - Meal types ({meal_type})
                             - Cuisine preferences ({cuisine})
                             - Ingredient availability ({ingredient})
                             - Nutritional needs ({nutrition})
                             - Recipe preferences ({recipe})
                             - Culinary goals ({goals})
                             - Each menu item accompanied by a summary:
                             - Nutritional benefits
                             - Suitability based on dietary restrictions
                             - Relevant insights
                             - Ensure the final menu is:
                             - Nutritionally balanced
                             - Diverse
                             - Personalized to meet user goals and preferences
                             - Empower users to make informed and satisfying meal choices
                             - Transform culinary experiences into delightful and health-conscious journeys""",
            llm = self.llm,
            #tools = [self.mealSearchTool],
            verbose = True,
            allow_delegation = False
        )