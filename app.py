from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    tip = ""
    color = ""

    if request.method == "POST":
        q1 = request.form["q1"]
        q2 = request.form["q2"]

        if q1 == "night":
            result = "🦉 Night Owl"
            tip = "Study late, avoid distractions, use deep focus sessions."
            color = "#6c5ce7"
        elif q1 == "morning":
            result = "🌅 Early Bird"
            tip = "Start your day with tough subjects. Morning = power time."
            color = "#00b894"
        elif q2 == "yes":
            result = "⚡ Last-Minute Sprinter"
            tip = "Use Pomodoro (25 min focus) to beat procrastination."
            color = "#d63031"
        else:
            result = "🧘 Balanced Planner"
            tip = "Consistency is your superpower. Keep your routine stable."
            color = "#fdcb6e"

    return render_template("index.html", result=result, tip=tip, color=color)

if __name__ == "__main__":
    app.run(debug=True)