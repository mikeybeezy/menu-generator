# Standard library imports
from datetime import datetime
import json
from threading import Thread
from uuid import uuid4
import os  # Import os for environment variables

# Related third-party imports
from flask import Flask, jsonify, request, abort
from flask_cors import CORS
from dotenv import load_dotenv

# Local application/library specific imports
from crew import MenuPlannerCrew
from job_manager import append_event, jobs, jobs_lock, Event
from utils.logging import logger

load_dotenv()

app = Flask(__name__)
CORS(app, resources={r"/api/*": {"origins": "*"}})

def kickoff_crew(job_id: str, diet: str, meal_type: str, cuisine: str, ingredient: str, nutrition: str, recipe: str, goals: str):
    print(f"Running crew for {job_id}")

    # SETUP THE CREW HERE
    results = None
    try:
        menu_planning_crew = MenuPlannerCrew(job_id)
        menu_planning_crew.setup_crew(diet, meal_type, cuisine, ingredient, nutrition, recipe, goals)
        results = menu_planning_crew.kickoff()
    
    except Exception as e:
        print(f"CREW FAILED: {str(e)}")
        append_event(job_id, f"CREW FAILED: {str(e)}")
        with jobs_lock:
            jobs[job_id].status = "ERROR"
            jobs[job_id].result = str(e)

    with jobs_lock:
        jobs[job_id].status = 'COMPLETE'
        jobs[job_id].result = results
        jobs[job_id].events.append(Event(timestamp=datetime.now(), data="CREW COMPLETED"))

@app.route('/api/crew', methods=['POST'])
def run_crew():
    data = request.json
    if not data or 'diet' not in data:
        abort(400, description="Invalid request: Missing Data")
    
    job_id = str(uuid4())
    diet = data['diet']
    meal_type = data['meal_type']
    cuisine = data['cuisine']
    ingredient = data['ingredient']
    nutrition = data['nutrition']
    recipe = data['recipe']
    goals = data['goals']

    # Run the crew
    thread = Thread(target=kickoff_crew, args=(job_id, diet, meal_type, cuisine, ingredient, nutrition, recipe, goals))
    thread.start()

    return jsonify({'job_id': job_id}), 200

@app.route('/api/crew/<job_id>', methods=['GET'])
def get_status(job_id):
    with jobs_lock:
        job = jobs.get(job_id)
        if not job:
            abort(404, description="Job not found")

    # Parse JSON data
    try:
        result_json = json.loads(job.result)
    except:
        result_json = job.result

    # Return everything
    return jsonify({
        'job_id': job_id,
        'status': job.status,
        'result': result_json,
        'events': [{"timestamp": event.timestamp.isoformat(), "data": event.data} for event in job.events]
    }), 200


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 3001))  
    app.run(debug=True, host='0.0.0.0', port=port)
