from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "Personal Care Intelligence Platform"


if __name__ == "__main__":
    app.run(debug=True)