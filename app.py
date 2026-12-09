from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>Hello from Kubernetes!</h1>
    <h2>CI/CD using Jenkins and Argo CD</h2>
    <p>Application deployed successfully on Minikube.</p>
    """

@app.route("/health")
def health():
    return {"status": "healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
