from flask import Flask, render_template, request

app = Flask(__name__)

questions = [
    {
        "question": "What is the capital of Pakistan?",
        "options": ["Lahore", "Karachi", "Islamabad", "Peshawar"],
        "answer": "Islamabad"
    },
    {
        "question": "Which language is used for web apps with Flask?",
        "options": ["Python", "Java", "C++", "PHP"],
        "answer": "Python"
    },
    {
        "question": "2 + 2 = ?",
        "options": ["3", "4", "5", "6"],
        "answer": "4"
    },
    {
        "question": "Which planet is closest to the Sun?",
        "options": ["Venus", "Mars", "Mercury", "Earth"],
        "answer": "Mercury"
    },
    {
        "question": "What is the largest ocean on Earth?",
        "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
        "answer": "Pacific"
    },
    {
        "question": "How many continents are there on Earth?",
        "options": ["5", "6", "7", "8"],
        "answer": "7"
    },
    {
        "question": "What is the chemical symbol for water?",
        "options": ["O2", "H2O", "CO2", "HO"],
        "answer": "H2O"
    },
    {
        "question": "Which country is the largest by area?",
        "options": ["USA", "China", "Canada", "Russia"],
        "answer": "Russia"
    },
    {
        "question": "Who invented the telephone?",
        "options": ["Edison", "Tesla", "Bell", "Newton"],
        "answer": "Bell"
    },
    {
        "question": "What is the speed of light (approx)?",
        "options": ["100,000 km/s", "200,000 km/s", "300,000 km/s", "400,000 km/s"],
        "answer": "300,000 km/s"
    },
    {
        "question": "Which gas do plants absorb from the air?",
        "options": ["Oxygen", "Nitrogen", "Carbon Dioxide", "Hydrogen"],
        "answer": "Carbon Dioxide"
    },
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Madrid", "Rome", "Paris"],
        "answer": "Paris"
    },
    {
        "question": "How many bones are in the adult human body?",
        "options": ["186", "206", "226", "246"],
        "answer": "206"
    },
    {
        "question": "Which is the longest river in the world?",
        "options": ["Amazon", "Nile", "Yangtze", "Mississippi"],
        "answer": "Nile"
    },
    {
        "question": "What is the hardest natural substance?",
        "options": ["Gold", "Iron", "Diamond", "Platinum"],
        "answer": "Diamond"
    },
    {
        "question": "Which programming language is known as the 'language of the web'?",
        "options": ["Python", "Java", "JavaScript", "Ruby"],
        "answer": "JavaScript"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["Central Processing Unit", "Computer Personal Unit", "Core Processing Utility", "Central Program Unit"],
        "answer": "Central Processing Unit"
    },
    {
        "question": "How many players are on a football (soccer) team?",
        "options": ["9", "10", "11", "12"],
        "answer": "11"
    },
    {
        "question": "Which element has the atomic number 1?",
        "options": ["Helium", "Oxygen", "Hydrogen", "Carbon"],
        "answer": "Hydrogen"
    },
    {
        "question": "What year did World War II end?",
        "options": ["1943", "1944", "1945", "1946"],
        "answer": "1945"
    }
]


@app.route("/")
def home():
    return render_template("index.html", total=len(questions))


@app.route("/quiz", methods=["GET", "POST"])
def quiz():
    if request.method == "POST":
        score = 0
        results = []
        for i, q in enumerate(questions):
            user_answer = request.form.get(f"q{i}")
            correct = q["answer"]
            is_correct = user_answer == correct
            if is_correct:
                score += 1
            results.append({
                "question": q["question"],
                "user_answer": user_answer,
                "correct_answer": correct,
                "is_correct": is_correct
            })
        return render_template("result.html", score=score, total=len(questions), results=results)

    return render_template("quiz.html", questions=questions)


if __name__ == "__main__":
    app.run(debug=True)