from flask import Flask, render_template, request
import pandas as pd
import matplotlib.pyplot as plt

app = Flask(__name__)

# Load dataset
data = pd.read_csv("skills.csv")

@app.route('/')
def home():
    roles = data['role'].tolist()
    return render_template("index.html", roles=roles)


@app.route('/analyze', methods=['POST'])
def analyze():
    role = request.form['role']
    level = request.form['level']

    # Get student skills (handle comma or space)
    raw_skills = request.form['skills'].lower()
    student_skills = raw_skills.replace(",", " ").split()

    # Get required skills
    required = data[data['role'] == role]['skills'].values[0].split()

    # Matched, missing, extra
    matched = [s for s in student_skills if s in required]
    missing = [s for s in required if s not in student_skills]
    extra = [s for s in student_skills if s not in required]

    # 📊 CHART CODE (✅ CORRECT PLACE)
    labels = ['Matched', 'Missing', 'Extra']
    values = [len(matched), len(missing), len(extra)]

    plt.figure()
    plt.bar(labels, values)
    plt.title("Skill Analysis")
    plt.xlabel("Category")
    plt.ylabel("Count")
    plt.savefig("static/chart.png")
    plt.close()

    # Score
    score = (len(matched) / len(required)) * 100

    # Smart suggestion based on level
    if level == "beginner":
        suggestion = missing[:2]
    elif level == "intermediate":
        suggestion = missing[:3]
    else:
        suggestion = missing

    return render_template(
        "index.html",
        roles=data['role'].tolist(),
        result=True,
        role=role,
        level=level,
        student_skills=student_skills,
        matched=matched,
        missing=missing,
        extra=extra,
        score=round(score, 2),
        suggestion=suggestion
    )


if __name__ == '__main__':
    app.run(debug=True)