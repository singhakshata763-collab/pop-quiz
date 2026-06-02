# CodeQuiz — Python & Java MCQ App

A sleek, full-stack MCQ quiz application built with **Flask (Python)** backend and a custom **HTML/CSS/JS** frontend.

## Features
- 15 Python questions + 15 Java questions
- Choose topic & number of questions (5 / 10 / 15)
- Live timer during quiz
- Instant feedback with correct answer highlight
- Detailed results screen with grade (S/A/B/C/D), score ring animation
- Full answer review with explanations

## Project Structure
```
mcq_quiz/
├── app.py                  # Flask backend & question bank
├── requirements.txt
├── templates/
│   └── index.html          # Main HTML template
└── static/
    ├── css/style.css        # All styling
    └── js/quiz.js           # Frontend quiz logic
```

## Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the app
python app.py

# 3. Open in browser
http://localhost:5000
```

## How It Works
- **Home**: Pick Python or Java, choose 5/10/15 questions, hit Start
- **Quiz**: Answer MCQs one by one with a live timer
- **Results**: See your grade, score breakdown, and full review with explanations
