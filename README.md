# MyFitPal – Workout Plan Generator

## Overview
A rule-based engine that generates a weekly workout split tailored to a
user's goal, training frequency, and experience level.

## Problem it Solves
Beginners don't know how to structure a weekly training split. This
module removes that guesswork with an instant, structured plan.

## Features
- Goal-based split logic (Fat Loss / Muscle Gain / General Fitness)
- Adjustable training days (1–7 per week)
- Beginner vs. Advanced set/rep schemes
- REST API (`/api/generate-plan`) + simple web UI

## Tech Stack
- Python 3.10+, Flask
- Vanilla JS/HTML frontend

## How to Run
```bash
pip install -r requirements.txt
python app.py
# visit http://localhost:5000
```

## Status
✅ MVP Complete

## Roadmap
- [ ] Replace rule-based logic with an ML recommendation model
- [ ] Add exercise video/GIF links
- [ ] Sync completed workouts to MyFitPal-ProgressDashboard
