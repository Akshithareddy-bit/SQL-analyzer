from flask import Flask, render_template, request
import joblib

app = Flask(__name__)

model, vectorizer = joblib.load(
    "model/intent_model.pkl"
)

history = []

def get_sql(intent):

    mapping = {

        "all_students":
        "SELECT * FROM students;",

        "all_employees":
        "SELECT * FROM employees;",

        "salary_filter":
        """
SELECT *
FROM employees
WHERE salary > 50000;
""",

        "age_filter":
        """
SELECT *
FROM students
WHERE age > 18;
"""
    }

    return mapping.get(
        intent,
        "-- Query not recognized"
    )

@app.route("/", methods=["GET","POST"])

def home():

    sql_query = ""

    if request.method == "POST":

        text = request.form["question"]

        X = vectorizer.transform([text])

        intent = model.predict(X)[0]

        sql_query = get_sql(intent)

        history.append({
            "question": text,
            "sql": sql_query
        })

    return render_template(
        "index.html",
        sql_query=sql_query,
        history=history
    )

if __name__ == "__main__":
    app.run(debug=True)