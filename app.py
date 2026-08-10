from flask import Flask
app = Flask(__name__)


def add_numbers(a, b):
    return a + b


@app.route('/add/<int:a>/<int:b>')
def home():
    return "CI/CD pipline application is running"


@app.route('/add/<int:a>/<int:b>')
def add(a, b):
    result = str(add_numbers(a, b))


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
git 