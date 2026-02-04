from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    jawaban = ""
    if request.method == "POST":
        pertanyaan = request.form.get("pertanyaan")
        jawaban = f"MONG menerima pertanyaan: {pertanyaan}"
    return render_template("index.html", jawaban=jawaban)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
