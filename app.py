"""
MyFitPal - Workout Plan Generator
Rule-based engine that generates a weekly workout split based on
goal, experience level, and available days.
Run: python app.py  ->  visit http://localhost:5000
"""
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

EXERCISES = {
    "push": ["Bench Press", "Overhead Press", "Tricep Dips", "Push-ups"],
    "pull": ["Deadlift", "Pull-ups", "Barbell Rows", "Bicep Curls"],
    "legs": ["Squats", "Lunges", "Leg Press", "Calf Raises"],
    "core": ["Plank", "Hanging Leg Raise", "Cable Crunch"],
    "cardio": ["Treadmill Intervals", "Cycling", "Jump Rope"],
}

def build_plan(goal: str, days: int, level: str):
    goal = goal.lower()
    level = level.lower()

    if goal == "fat loss":
        split = ["push", "cardio", "pull", "cardio", "legs", "cardio", "core"]
    elif goal == "muscle gain":
        split = ["push", "pull", "legs", "core", "push", "pull", "legs"]
    else:  # general fitness
        split = ["push", "legs", "cardio", "pull", "core", "cardio", "legs"]

    plan = []
    for day_num in range(1, days + 1):
        focus = split[(day_num - 1) % len(split)]
        exercises = EXERCISES[focus]
        sets_reps = "3x8-10" if level == "beginner" else "4x6-12"
        plan.append({
            "day": day_num,
            "focus": focus.capitalize(),
            "exercises": [{"name": ex, "sets_reps": sets_reps} for ex in exercises],
        })
    return plan


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/generate-plan", methods=["POST"])
def generate_plan():
    data = request.get_json(force=True)
    goal = data.get("goal", "general fitness")
    days = int(data.get("days", 3))
    level = data.get("level", "beginner")

    days = max(1, min(days, 7))
    plan = build_plan(goal, days, level)
    return jsonify({"goal": goal, "level": level, "days": days, "plan": plan})


if __name__ == "__main__":
    app.run(debug=True)
