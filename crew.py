from job_manager import append_event
from agents import MenuPlanningAgents
from tasks import MenuPlanningTasks
from crewai import Crew
from typing import List


class MenuPlannerCrew:
    def __init__(self, job_id: str):
        self.job_id = job_id
        self.crew = None
    
    def setup_crew(self, diet:list[str], meal_type:list[str], cuisine:list[str], ingredient:list[str], nutrition:list[str], recipe:list[str], goals:list[str]):
        print(f"Setting up crew for {self.job_id} with {diet} diet")

        #SETUP AGENTS
        agents = MenuPlanningAgents()
        userInteractionAgent = agents.userInteractionAgent(diet, meal_type, cuisine, ingredient, nutrition, recipe, goals)
        dietaryAnalysisAgent = agents.dietaryAnalysisAgent(diet, meal_type, cuisine, ingredient, nutrition, recipe, goals)
        recipeRecommendationAgent = agents.recipeRecommendationAgent(diet, meal_type, cuisine, ingredient, nutrition, recipe, goals)
        calorieTrackingAgent =  agents.calorieTrackingAgent(diet, meal_type, cuisine, ingredient, nutrition, recipe, goals)
        menuCreationAgent = agents.menuCreationAgent(diet, meal_type, cuisine, ingredient, nutrition, recipe, goals)

        #SETUP TASKS
        tasks = MenuPlanningTasks(self.job_id)
        userInteraction_tasks = [
            tasks.userInteraction(userInteractionAgent, diet, meal_type, cuisine, ingredient, nutrition, recipe, goals) for diet in diet
        ]

        dietaryAnalysis_task = tasks.dietaryAnalysis(dietaryAnalysisAgent, diet, 
                             meal_type, cuisine, ingredient,  
                             nutrition, recipe, goals)
        
        recipeRecommendation_task = tasks.recipeRecommendation(recipeRecommendationAgent, diet, 
                             meal_type, cuisine, ingredient,  
                             nutrition, recipe, goals)

        calorieTracking_task = tasks.calorieTracking(calorieTrackingAgent, diet, 
                             meal_type, cuisine, ingredient,  
                             nutrition, recipe, goals)

        menuCreation_task = tasks.menuCreation (menuCreationAgent, diet, 
                             meal_type, cuisine, ingredient,  
                             nutrition, recipe, goals)


        #CREATE CREW
        self.crew = Crew(
            agents = [userInteractionAgent, dietaryAnalysisAgent, recipeRecommendationAgent, calorieTrackingAgent, menuCreationAgent],
            tasks = [*userInteraction_tasks, dietaryAnalysis_task, recipeRecommendation_task, calorieTracking_task, menuCreation_task],
            verbose = 2
        )
    
    def kickoff(self):
        if not self.crew:
            append_event(self.job_id, "Crew not set up")
            return "Crew not set up"

        append_event(self.job_id, "Task Started")
        try:
            results = self.crew.kickoff()
            append_event(self.job_id, "Task Complete")
            return results
        except Exception as e:
            append_event(self.job_id, f"An error occurred: {e}")
            return str(e)