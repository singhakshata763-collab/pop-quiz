from flask import Flask, render_template, request, jsonify, session
import json
import random

app = Flask(__name__)
app.secret_key = "quiz_secret_key_2024"

QUESTIONS = {
    "python": [
        {
            "id": "py1",
            "question": "What is the output of `type([])` in Python?",
            "options": ["<class 'array'>", "<class 'list'>", "<class 'tuple'>", "<class 'dict'>"],
            "answer": 1,
            "explanation": "`[]` creates a list literal in Python, so `type([])` returns `<class 'list'>`."
        },
        {
            "id": "py2",
            "question": "Which keyword is used to define a function in Python?",
            "options": ["function", "fun", "def", "define"],
            "answer": 2,
            "explanation": "In Python, `def` is used to define a function."
        },
        {
            "id": "py3",
            "question": "What does the `*args` parameter allow in a Python function?",
            "options": ["Keyword arguments only", "A fixed number of arguments", "Variable number of positional arguments", "No arguments"],
            "answer": 2,
            "explanation": "`*args` allows a function to accept any number of positional arguments as a tuple."
        },
        {
            "id": "py4",
            "question": "Which of the following is an immutable data type in Python?",
            "options": ["list", "dict", "set", "tuple"],
            "answer": 3,
            "explanation": "Tuples are immutable in Python — once created, their elements cannot be changed."
        },
        {
            "id": "py5",
            "question": "What is the result of `2 ** 3` in Python?",
            "options": ["6", "8", "9", "5"],
            "answer": 1,
            "explanation": "`**` is the exponentiation operator in Python. `2 ** 3` = 2³ = 8."
        },
        {
            "id": "py6",
            "question": "Which method is used to add an element at the end of a list?",
            "options": ["add()", "insert()", "append()", "extend()"],
            "answer": 2,
            "explanation": "`list.append(element)` adds a single element to the end of the list."
        },
        {
            "id": "py7",
            "question": "What does `len({'a': 1, 'b': 2, 'c': 3})` return?",
            "options": ["6", "3", "2", "Error"],
            "answer": 1,
            "explanation": "`len()` on a dict returns the number of key-value pairs — here it's 3."
        },
        {
            "id": "py8",
            "question": "What is a lambda function in Python?",
            "options": ["A named function", "An anonymous one-line function", "A recursive function", "A class method"],
            "answer": 1,
            "explanation": "Lambda functions are anonymous single-expression functions defined with the `lambda` keyword."
        },
        {
            "id": "py9",
            "question": "Which module is used for regular expressions in Python?",
            "options": ["regex", "re", "regexp", "string"],
            "answer": 1,
            "explanation": "Python's built-in `re` module provides regular expression support."
        },
        {
            "id": "py10",
            "question": "What is the output of `'hello'[::-1]`?",
            "options": ["hello", "olleh", "Error", "helo"],
            "answer": 1,
            "explanation": "`[::-1]` reverses the string using slice notation with step -1. `'hello'` becomes `'olleh'`."
        },
        {
            "id": "py11",
            "question": "Which of the following is used to handle exceptions in Python?",
            "options": ["try/catch", "try/except", "try/handle", "catch/except"],
            "answer": 1,
            "explanation": "Python uses `try/except` blocks for exception handling, not `try/catch` like Java."
        },
        {
            "id": "py12",
            "question": "What does `range(1, 10, 2)` generate?",
            "options": ["1 to 10", "1, 3, 5, 7, 9", "2, 4, 6, 8", "1 to 9"],
            "answer": 1,
            "explanation": "`range(start, stop, step)` generates numbers from 1 to 9 with step 2: 1, 3, 5, 7, 9."
        },
        {
            "id": "py13",
            "question": "What is a Python decorator?",
            "options": ["A GUI component", "A function that modifies another function", "A type of loop", "A data structure"],
            "answer": 1,
            "explanation": "Decorators are functions that wrap another function to extend or modify its behavior using `@decorator` syntax."
        },
        {
            "id": "py14",
            "question": "How do you open a file for reading in Python?",
            "options": ["open('file', 'w')", "open('file', 'r')", "open('file', 'a')", "open('file', 'x')"],
            "answer": 1,
            "explanation": "`open('file', 'r')` opens a file in read mode. 'w' is write, 'a' is append, 'x' is create."
        },
        {
            "id": "py15",
            "question": "What is the purpose of `__init__` in a Python class?",
            "options": ["To delete an object", "To initialize an object's attributes", "To inherit from a class", "To define class methods"],
            "answer": 1,
            "explanation": "`__init__` is the constructor method called automatically when an object is created, used to initialize attributes."
        }
    ],
    "java": [
        {
            "id": "ja1",
            "question": "Which keyword is used to inherit a class in Java?",
            "options": ["implements", "extends", "inherits", "super"],
            "answer": 1,
            "explanation": "In Java, `extends` is used to inherit from a parent class. `implements` is for interfaces."
        },
        {
            "id": "ja2",
            "question": "What is the default value of an `int` variable in Java?",
            "options": ["null", "1", "0", "undefined"],
            "answer": 2,
            "explanation": "In Java, the default value of `int` instance variables is `0`. Local variables have no default."
        },
        {
            "id": "ja3",
            "question": "Which of these is NOT a Java access modifier?",
            "options": ["private", "protected", "internal", "public"],
            "answer": 2,
            "explanation": "Java has four access modifiers: `private`, `default` (no keyword), `protected`, and `public`. `internal` is from C#."
        },
        {
            "id": "ja4",
            "question": "What does JVM stand for?",
            "options": ["Java Virtual Module", "Java Variable Machine", "Java Virtual Machine", "Java Verified Module"],
            "answer": 2,
            "explanation": "JVM stands for Java Virtual Machine — it executes Java bytecode and provides platform independence."
        },
        {
            "id": "ja5",
            "question": "Which interface must be implemented to create a thread in Java?",
            "options": ["Thread", "Runnable", "Callable", "Executable"],
            "answer": 1,
            "explanation": "The `Runnable` interface with its `run()` method is implemented to define a thread's task."
        },
        {
            "id": "ja6",
            "question": "What is the size of a `long` data type in Java?",
            "options": ["32 bits", "16 bits", "64 bits", "128 bits"],
            "answer": 2,
            "explanation": "A `long` in Java is 64 bits (8 bytes), ranging from -2⁶³ to 2⁶³-1."
        },
        {
            "id": "ja7",
            "question": "Which collection class allows duplicate elements and maintains insertion order?",
            "options": ["HashSet", "TreeSet", "ArrayList", "HashMap"],
            "answer": 2,
            "explanation": "`ArrayList` implements the `List` interface, allowing duplicates and maintaining insertion order."
        },
        {
            "id": "ja8",
            "question": "What is method overloading in Java?",
            "options": ["Same method name, different return types only", "Same method name, different parameters", "Redefining a parent class method", "Creating multiple constructors only"],
            "answer": 1,
            "explanation": "Method overloading means having multiple methods with the same name but different parameter lists in the same class."
        },
        {
            "id": "ja9",
            "question": "Which keyword prevents a method from being overridden?",
            "options": ["static", "abstract", "final", "sealed"],
            "answer": 2,
            "explanation": "`final` keyword when applied to a method prevents it from being overridden in subclasses."
        },
        {
            "id": "ja10",
            "question": "What is the output of `System.out.println(10 / 3)` in Java?",
            "options": ["3.33", "3", "3.0", "Error"],
            "answer": 1,
            "explanation": "Integer division in Java truncates the decimal. `10 / 3` = 3 (not 3.33)."
        },
        {
            "id": "ja11",
            "question": "Which Java keyword is used to define a constant?",
            "options": ["const", "constant", "static", "final"],
            "answer": 3,
            "explanation": "`final` makes a variable's value unchangeable. Combined with `static`, it creates a class-level constant."
        },
        {
            "id": "ja12",
            "question": "What does the `super` keyword refer to?",
            "options": ["The current class", "The parent class", "The root Object class", "A static method"],
            "answer": 1,
            "explanation": "`super` refers to the immediate parent class and is used to call parent constructors or methods."
        },
        {
            "id": "ja13",
            "question": "Which exception is thrown when dividing by zero with integers?",
            "options": ["NullPointerException", "IllegalArgumentException", "ArithmeticException", "NumberFormatException"],
            "answer": 2,
            "explanation": "`ArithmeticException` with the message 'by zero' is thrown for integer division by zero in Java."
        },
        {
            "id": "ja14",
            "question": "What is an interface in Java?",
            "options": ["A class with only static methods", "A fully abstract blueprint with no implementation", "A class that cannot be instantiated", "A type of constructor"],
            "answer": 1,
            "explanation": "An interface is a fully abstract type that defines a contract — it contains method signatures (and default methods since Java 8)."
        },
        {
            "id": "ja15",
            "question": "Which of the following is used for multi-line string in Java 15+?",
            "options": ["String blocks with \"\"\"", "Multi-line strings with '''", "Heredoc strings", "Raw strings with r\"\""],
            "answer": 0,
            "explanation": "Java 15 introduced Text Blocks using triple-quotes `\"\"\"` for clean multi-line string literals."
        }
    ]
}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/questions', methods=['POST'])
def get_questions():
    data = request.json
    topic = data.get('topic', 'python')
    count = int(data.get('count', 10))

    questions = QUESTIONS.get(topic, [])
    selected = random.sample(questions, min(count, len(questions)))

    # Return questions without answers
    safe_questions = []
    for i, q in enumerate(selected):
        safe_questions.append({
            "index": i,
            "id": q["id"],
            "question": q["question"],
            "options": q["options"]
        })

    session['quiz'] = {
        "topic": topic,
        "questions": selected,
        "total": len(selected)
    }

    return jsonify({"questions": safe_questions, "total": len(selected)})


@app.route('/api/submit', methods=['POST'])
def submit_quiz():
    data = request.json
    answers = data.get('answers', {})

    quiz = session.get('quiz')
    if not quiz:
        return jsonify({"error": "No active quiz"}), 400

    questions = quiz['questions']
    results = []
    score = 0

    for i, q in enumerate(questions):
        user_ans = answers.get(str(i))
        correct = q['answer']
        is_correct = (user_ans == correct)
        if is_correct:
            score += 1

        results.append({
            "index": i,
            "question": q["question"],
            "options": q["options"],
            "user_answer": user_ans,
            "correct_answer": correct,
            "is_correct": is_correct,
            "explanation": q["explanation"]
        })

    percentage = round((score / len(questions)) * 100)
    grade = "S" if percentage >= 90 else "A" if percentage >= 80 else "B" if percentage >= 70 else "C" if percentage >= 60 else "D"

    return jsonify({
        "score": score,
        "total": len(questions),
        "percentage": percentage,
        "grade": grade,
        "results": results,
        "topic": quiz['topic']
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)
