from flask import Flask

app = Flask(__name__)


def c_to_f(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


@app.route("/")
def home():
    return "<h1>Hello World :)</h1>"


@app.route("/greet")
@app.route("/greet/<name>")
def greet(name=""):
    return f"Hello {name}"


@app.route("/convert/<celsius>")
def convert(celsius: str):
    try:
        c = float(celsius)
    except ValueError:
        return "Please provide a numeric Celsius value in the URL, e.g., /convert/37"
    f = c_to_f(c)
    return f"{c:.2f}°C = {f:.2f}°F"


if __name__ == "__main__":
    # debug=True enables auto-reload on code change
    app.run(debug=True)
