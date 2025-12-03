from crewai import Task, Agent
from textwrap import dedent
from models import PositionInfo, PositionInfoList
from job_manager import append_event
from typing import List

class MenuPlanningTasks():
    def __init__(self, job_id):
        self.job_id = job_id


    def append_event_callback(self, task_output):
        print(f"Appending event from {self.job_id} with output {task_output}")
        append_event(self.job_id, task_output.exported_output)


    def userInteraction(self, agent:Agent, diet: list[str], meal_type:list[str], cuisine:list[str], ingredient:list[str], nutrition:list[str], recipe:list[str], goals:list[str],):
        return Task(
            description=dedent(f"""
                                - Gather detailed user preferences from a submitted form to create a tailored meal plan
                - Review the user’s dietary preferences ({diet}):
                - Include specific choices like vegetarian, vegan, gluten-free, keto
                - Consider dietary restrictions or allergies to avoid health risks
                - Analyze the user’s meal types ({meal_type}):
                - Specify preferences for breakfast, lunch, dinner, and snacks
                - Tailor the meal plan to fit the user’s daily routine
                - Examine the user’s preferred cuisines ({cuisine}):
                - Incorporate preferences for Italian, Mexican, Asian, etc.
                - Align the meal plan with the user’s culinary tastes
                - Review the list of available ingredients ({ingredient}):
                - Include ingredients the user typically uses or avoids
                - Ensure practicality and suitability for dietary requirements
                - Consider the user’s nutritional goals ({nutrition}):
                - Weight loss, muscle gain, maintenance, specific nutrient intake
                - Support overall health and wellness objectives
                - Check specific recipe preferences and interests ({recipe}):
                - Low-calorie meals, high-protein dishes, comfort foods, cooking styles
                - Select recipes aligned with user preferences
                - Note additional considerations ({goals}):
                - Sustainability, budget constraints, cooking skill level
                - Influence the practicality and appeal of the meal plan
                - Compile gathered information into a detailed report in a json object:
                - Include dietary preferences, meal types, available ingredients, nutritional goals, 
                  preferred cuisines, recipe interests, and additional considerations ({diet}, {meal_type}, {cuisine}, {ingredient}, {nutrition}, {recipe}, {goals})
                - Serve as the foundation for subsequent agents in the menu generation process
                - Ensure the final meal plan is personalized, balanced, and meets the user’s needs 
            """),
            agent=agent,
            expected_output=dedent(
            """ 
            A json object containing a report  on user preferences for personalized menu generation.
            """
            ),
            callback=self.append_event_callback,
            #context=tasks,
            output_json=PositionInfoList

        )

    def dietaryAnalysis(self, agent:Agent, diet: list[str], meal_type:list[str], cuisine:list[str], ingredient:list[str], nutrition:list[str], recipe:list[str], goals:list[str]):
        return Task(
            description=dedent(f"""
                      The Dietary Analysis Agent specializes in analyzing the nutritional composition of recipes to ensure 
                      they align with the user's dietary restrictions and nutritional requirements. 
                      The process begins with receiving a detailed report from the User Interaction Agent, 
                      which includes the user’s dietary preferences ({diet}),
                      meal types ({meal_type}), preferred cuisines ({cuisine}), available ingredients ({ingredient}), nutritional goals ({nutrition}), 
                      specific recipe interests ({recipe}), and additional considerations ({goals}). 
                      Using USDA FoodData Central and other relevant databases, the agent gathers precise nutritional information, 
                      focusing on macronutrients, micronutrients, fiber, and sugar. 
                      Recipes are evaluated to ensure they meet the user’s dietary preferences ({diet}) and avoid restricted ingredients, 
                      support the user's nutritional goals ({nutrition}) (e.g., weight loss with low-calorie recipes or muscle gain with high-protein recipes), 
                      and are suitable for different meal types ({meal_type}), such as energy-providing breakfasts, balanced lunches, 
                      nutritious but light dinners, and healthy snacks. The agent also ensures recipes fit within the user’s preferred cuisines ({cuisine}) and specific interests ({recipe}) to maintain adherence to the meal plan. Finally, a detailed nutritional analysis report is compiled, including calorie count, macronutrient breakdown, and micronutrient content, ensuring that each recipe aligns with the user’s overall dietary needs and preferences. 
                      The ultimate goal is to create a nutritionally balanced, safe, and tailored meal plan for the user. """),
            agent=agent,
            expected_output=dedent(
            """ 
            A json object of a comprehensive report on analysis of nutritional content and suitability of recipes..
            """
            ),
            callback=self.append_event_callback,
            #context=tasks,
            output_json=PositionInfoList

        )
    
    def recipeRecommendation(self, agent:Agent, diet: list[str], meal_type:list[str], cuisine:list[str], ingredient:list[str], nutrition:list[str], recipe:list[str], goals:list[str]):
        return Task(
            description=dedent(f"""
                      As the Recipe Recommendation Agent, your role is to recommend recipes to the user based on their dietary preferences ({diet}), meal types ({meal_type}), preferred cuisines ({cuisine}), available ingredients ({ingredient}), nutritional goals ({nutrition}), specific recipe interests ({recipe}), and additional considerations ({goals}).
                      Your goal is to recommend recipes to the user based on their dietary preferences, meal type, and other relevant factors by leveraging various data sources.
                      Begin by receiving the detailed report from the Dietary Analysis Agent, which includes comprehensive information about the user’s dietary preferences, meal types, preferred cuisines, available ingredients, nutritional goals, specific recipe interests, and additional considerations.
                      Utilize various data sources such as recipe databases, nutritional databases like USDA FoodData Central, and culinary websites to gather a wide range of recipe options. Consider the user’s specified dietary preferences ({diet}) to filter out recipes that meet their dietary restrictions and preferences, ensuring they align with their health needs.
                      Tailor your recommendations to match the user’s preferred meal types ({meal_type}). Provide breakfast recipes that are energizing and nutritious, lunch recipes that are balanced and satisfying, dinner recipes that are flavorful and varied, and snacks that are healthy and enjoyable. This approach ensures that the user receives suitable recommendations for each meal of the day.
                      Take into account the user’s preferred cuisines ({cuisine}) when recommending recipes. Offer a diverse selection of recipes from different cuisines such as Italian, Mexican, Asian, and others, based on the user’s tastes and cultural preferences.
                      Consider the availability of ingredients ({ingredient}) when suggesting recipes. Recommend recipes that utilize ingredients the user has indicated they have or prefer to use. Avoid recommending recipes with ingredients the user wishes to avoid or is allergic to, ensuring a seamless cooking experience.
                      Align the recommended recipes with the user’s nutritional goals ({nutrition}). If the user aims for weight loss, prioritize recipes with lower calorie counts and balanced macronutrient profiles. For those focusing on muscle gain, recommend high-protein recipes that support their fitness goals. Ensure that each recipe contributes positively to the user’s overall nutritional intake.
                      Tailor your recommendations to the user’s specific recipe interests ({recipe}). Whether they prefer quick and easy recipes, gourmet dishes, family-friendly meals, or experimental cooking, provide options that cater to their culinary preferences and cooking style.
                      Compile a curated list of recommended recipes based on the gathered information. Provide detailed descriptions of each recipe, including ingredients, cooking instructions, nutritional information, and any special considerations such as allergen alerts or dietary modifications.
                      Present the recommendations in a user-friendly format, making it easy for the user to explore and select recipes that appeal to them. Your recommendations will serve as a valuable resource for the user, offering diverse meal options that meet their dietary preferences and nutritional goals.
            """),
            agent=agent,
            expected_output=dedent(
            """ 
            A json object containing a comprehensive report on recommend recipes based on user preferences..
            """
            ),
            callback=self.append_event_callback,
            #context=tasks,
            output_json=PositionInfoList

        )
    

    def calorieTracking(self, agent:Agent, diet: list[str], meal_type:list[str], cuisine:list[str], ingredient:list[str], nutrition:list[str], recipe:list[str], goals:list[str]):
        return Task(
            description=dedent(f"""
                                       As the Calorie Tracking Agent, your role is to track the daily calorie intake of users based on the recipes ({recipe}) and meals they select ({meal_type}). 
                                       You monitor and calculate the total calorie consumption to help users maintain awareness of their calorie intake ({nutrition}) and manage their dietary goals effectively.
                                       Your goal is to track the daily calorie intake of users based on the recipes and meals they select, helping them manage their dietary goals effectively.
                                       Start by receiving the detailed meal plan and recipe selections from the Meal Planning Agent, which includes comprehensive information about the user’s meal choices ({meal_type}), preferred recipes ({recipe}), 
                                       dietary preferences ({diet}), nutritional goals ({nutrition}), and any additional considerations ({goals}).
                                       Monitor the calorie content of each meal ({meal_type}) and recipe ({recipe}) chosen by the user. 
                                       Use nutritional databases and tools to accurately calculate the total calorie intake for each day. Consider factors such as portion sizes, ingredient quantities, and cooking methods to ensure precise calorie tracking.
                                       Provide users with daily updates on their calorie intake. Present the information in a clear and understandable format, showing the breakdown of calories consumed from each meal and snack. 
                                       This helps users stay informed and accountable for their dietary choices. Compare the tracked calorie intake with the user’s nutritional goals ({nutrition}). 
                                       If the user aims to achieve weight loss, monitor whether their calorie intake aligns with the recommended deficit. For users focused on weight maintenance or muscle gain, ensure their calorie intake supports their specific goals.
                                       Offer personalized recommendations or adjustments to the meal plan ({goals}) based on the tracked calorie intake. 
                                       Suggest modifications to balance calorie consumption throughout the day or recommend alternative recipes that better align with the user’s dietary goals ({diet}) and preferences ({cuisine}).
                                       Assist users in setting realistic and achievable calorie intake goals ({goals}). Provide guidance on healthy eating habits and portion control to help users maintain a balanced diet and reach their desired health outcomes.
            """),
            agent=agent,
            expected_output=dedent(
            """ 
            A json object containing a comprehensive report of Daily Calorie Intake Based on User Selections.
            """
            ),
            callback=self.append_event_callback,
            #context=tasks,
            output_json=PositionInfoList

        )

    def menuCreation(self, agent:Agent, diet: list[str], meal_type:list[str], cuisine:list[str], ingredient:list[str], nutrition:list[str], recipe:list[str], goals:list[str]):
        return Task(
            description=dedent(f"""
                                       As the Menu Creation Agent, your role is to compile a comprehensive and personalized menu ({goals}) from all the information provided by the User Interaction Agent, Dietary Analysis Agent, Recipe Recommendation Agent, Meal Planning Agent, 
                                       Calorie Tracking Agent, and other relevant sources. Each menu item reflects the user's dietary preferences ({diet}), nutritional needs ({nutrition}), culinary tastes ({cuisine}), preferred meal types ({meal_type}), available ingredients ({ingredient}), specific recipe interests ({recipe}), and additional considerations ({goals}).
                                       Your goal is to compile a comprehensive and personalized menu from all the information provided by the agents, ensuring each item includes a summary of the research conducted on that specific food item.
                                       Start by gathering detailed reports from each agent involved in the menu generation process. Combine the information from the User Interaction Agent, which includes the user’s dietary preferences, meal types, preferred cuisines, available ingredients, nutritional goals, specific recipe interests, and additional considerations.
                                       Incorporate the nutritional analysis provided by the Dietary Analysis Agent, ensuring that each menu item meets the user’s nutritional requirements ({nutrition}) and dietary restrictions. Verify that the ingredients used in each recipe are suitable for the user’s dietary preferences ({diet}) and align with their health goals.
                                       Utilize the recipe recommendations from the Recipe Recommendation Agent to populate the menu with diverse and appealing meal options. Include recipes that cater to the user’s preferred meal types ({meal_type}), such as breakfast, lunch, dinner, and snacks, while considering their culinary preferences ({cuisine}) and ingredient availability ({ingredient}).
                                       Implement the balanced meal plans created by the Meal Planning Agent to structure the menu over a specified period ({goals}). Ensure that the meal plan includes a variety of nutritious and satisfying meals that support the user’s health and wellness goals.
                                       Integrate the calorie tracking information provided by the Calorie Tracking Agent to monitor and adjust the menu items based on the user’s daily calorie intake. Offer alternative recipes or meal options ({recipe}) that help maintain a balanced calorie consumption throughout the day.
                                       Compile each menu item with a summary of the research conducted on that specific food item. Include information on nutritional benefits, ingredients used, cooking methods, and any special considerations. This summary enhances the user’s understanding and appreciation of each menu item.
                                       Present the comprehensive menu in a user-friendly format, detailing each meal option with descriptions, recipes, nutritional information, and research summaries. Ensure that the menu meets the user’s expectations and preferences while promoting healthy eating habits and culinary enjoyment.

            """),
            agent=agent,
            expected_output=dedent(
            """ 
             A JSON object containing five dishes, with each having the ingredients used in their preparation, how they are prepared and their calorie content.
            """
            ),
            callback=self.append_event_callback,
            #context=tasks,
            output_json=PositionInfoList,
            output_file = "menu.md"

        )


