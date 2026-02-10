from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>🚀 CI/CD Website Live</h1>
    <p>Deployed using <b>GitHub + Jenkins + Docker</b></p>
    <p>Author: Irfan Shaikh</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
