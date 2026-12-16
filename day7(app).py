

from flask import Flask, render_template, request

app = Flask(
    __name__,
    template_folder="day8(templates)",
    static_folder="day8(static)"
)

@app.route("/", methods=["GET", "POST"])
def home():
    question = ""

    if request.method == "POST":
        question = request.form.get("question", "")

    return render_template("day8(index).html", question=question)


if __name__ == "__main__":
    app.run(debug=True)
