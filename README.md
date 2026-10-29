# My AI Study Planner

A beginner-friendly Python program that creates a simple personalized AI learning study plan.

## Features

- Asks for the student's name
- Asks for an AI learning goal
- Asks for study days per week
- Asks for daily study hours
- Calculates total weekly study hours
- Displays a personalized study plan
- Saves the plan to `study-plan.txt`
- Uses only basic Python

## Requirements

- Python 3
- No external packages
- No AI API
- No GUI
- No database

## How to Run

1. Open a terminal in this project folder.
2. Run:

```bash
python main.py
```

3. Enter the requested information.
4. The program will display the plan and create `study-plan.txt`.

## Example

If a student studies 5 days per week for 2 hours per day:

`5 × 2 = 10 total weekly study hours`

## Project Files

- `main.py` - the Python program
- `study-plan.txt` - generated personalized plan
- `README.md` - project documentation

## GitHub

To publish this project:

```bash
git init
git add .
git commit -m "Create My AI Study Planner"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/my-ai-study-planner.git
git push -u origin main
```

Create the GitHub repository named `my-ai-study-planner` before running the `git remote add` command.
