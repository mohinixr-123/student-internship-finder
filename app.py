from flask import Flask, render_template, request

app = Flask(__name__)

# 1. Internship roles listed on the homepage
ROLES = {
    "python": {"title": "Python Developer", "company": "ABC Technologies", "location": "Remote", "stipend": "₹12,000/month"},
    "web": {"title": "Web Developer", "company": "DesignHub", "location": "Delhi", "stipend": "₹10,000/month"},
    "data": {"title": "Data Analyst", "company": "DataWorks", "location": "Mumbai", "stipend": "₹15,000/month"}
}

# 2. 5 Tough Multiple-Choice Questions for each role
QUIZZES = {
    "python": [
        {"id": "q1", "text": "1. What is the main memory advantage of a generator expression over a list comprehension?", 
         "options": ["List comprehension uses less memory", "Generator evaluates lazily, saving memory", "Generators run faster always", "No memory difference"], "answer": "Generator evaluates lazily, saving memory"},
        {"id": "q2", "text": "2. What is the purpose of __slots__ in a Python class?", 
         "options": ["Prevents method overriding", "Makes all variables private", "Saves memory by suppressing __dict__", "Enables multithreading lock"], "answer": "Saves memory by suppressing __dict__"},
        {"id": "q3", "text": "3. Which decorator caches function return values to optimize execution time?", 
         "options": ["@functools.lru_cache", "@typing.overload", "@asyncio.coroutine", "@dataclass"], "answer": "@functools.lru_cache"},
        {"id": "q4", "text": "4. How does Python's Global Interpreter Lock (GIL) affect execution?", 
         "options": ["Blocks native OS threads entirely", "Prevents concurrent execution of Python bytecode in one process", "Converts sync functions to async", "Locks file I/O operations"], "answer": "Prevents concurrent execution of Python bytecode in one process"},
        {"id": "q5", "text": "5. Which dictionary method safely retrieves a value without raising a KeyError?", 
         "options": [".get()", ".fetch()", ".find()", ".pop()"], "answer": ".get()"}
    ],
    "web": [
        {"id": "q1", "text": "1. Which CSS display property enables 2-dimensional layouts (rows AND columns)?", 
         "options": ["display: flex", "display: inline-block", "display: grid", "display: block"], "answer": "display: grid"},
        {"id": "q2", "text": "2. What is the main operational difference between localStorage and sessionStorage?", 
         "options": ["localStorage encrypts data automatically", "localStorage data persists after closing browser; sessionStorage clears", "localStorage only accepts strings", "sessionStorage has no limit"], "answer": "localStorage data persists after closing browser; sessionStorage clears"},
        {"id": "q3", "text": "3. What determines CSS Specificity when multiple rules target an element?", 
         "options": ["Lowest written rule always wins", "Weighted score: Inline > IDs > Classes > Elements", "External files always override <style> tags", "Preprocessors determine it"], "answer": "Weighted score: Inline > IDs > Classes > Elements"},
        {"id": "q4", "text": "4. In JavaScript, what is a Closure?", 
         "options": ["Function executing immediately", "Function bundled with references to its outer scope", "Method to close database connections", "Error handling block"], "answer": "Function bundled with references to its outer scope"},
        {"id": "q5", "text": "5. Which HTTP header helps prevent Cross-Site Scripting (XSS) attacks?", 
         "options": ["Access-Control-Allow-Origin", "Content-Security-Policy", "Cache-Control", "X-Forwarded-For"], "answer": "Content-Security-Policy"}
    ],
    "data": [
        {"id": "q1", "text": "1. What is the main structural difference between WHERE and HAVING in SQL?", 
         "options": ["WHERE filters rows before aggregation; HAVING filters groups after GROUP BY", "HAVING works only on strings", "WHERE requires ORDER BY", "They are identical aliases"], "answer": "WHERE filters rows before aggregation; HAVING filters groups after GROUP BY"},
        {"id": "q2", "text": "2. Which Pandas method joins two DataFrames based on index or key columns?", 
         "options": ["pd.concat()", "pd.merge()", "pd.append()", "pd.pivot()"], "answer": "pd.merge()"},
        {"id": "q3", "text": "3. What metric measures the strength and direction of a linear relationship?", 
         "options": ["Standard Deviation", "Pearson Correlation Coefficient", "Interquartile Range", "Variance"], "answer": "Pearson Correlation Coefficient"},
        {"id": "q4", "text": "4. For heavily skewed numerical data, which metric is preferred over Mean?", 
         "options": ["Mode", "Median", "Standard Error", "Range"], "answer": "Median"},
        {"id": "q5", "text": "5. Which SQL JOIN returns all left table rows and fills unmatched right rows with NULL?", 
         "options": ["INNER JOIN", "RIGHT JOIN", "LEFT JOIN", "FULL OUTER JOIN"], "answer": "LEFT JOIN"}
    ]
}

@app.route("/")
def home():
    # Render home page with the 3 role options
    return render_template("index.html", roles=ROLES)

@app.route("/quiz/<role>", methods=["GET", "POST"])
def quiz(role):
    if role not in QUIZZES:
        return "Role not found", 404

    questions = QUIZZES[role]
    role_info = ROLES[role]

    if request.method == "POST":
        score = 0
        total = len(questions)
        review = []

        # Evaluate answers
        for q in questions:
            user_ans = request.form.get(q["id"])
            is_correct = (user_ans == q["answer"])
            if is_correct:
                score += 1
            
            review.append({
                "question": q["text"],
                "user_answer": user_ans,
                "correct_answer": q["answer"],
                "is_correct": is_correct
            })

        percentage = int((score / total) * 100)

        return render_template(
            "result.html", 
            role_info=role_info, 
            percentage=percentage, 
            score=score, 
            total=total, 
            review=review
        )

    return render_template("quiz.html", role_info=role_info, questions=questions, role=role)

if __name__ == "__main__":
    app.run(debug=True)