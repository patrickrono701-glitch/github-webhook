from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def home():
    return "✅ Flask server is running! Use /github-webhook for GitHub payloads."

@app.route("/github-webhook", methods=["POST"])
def github_webhook():
    event = request.headers.get("X-GitHub-Event", "ping")
    payload = request.json

    print(f"📦 GitHub Event: {event}")
    print(f"Payload: {payload}")

    return {"status": "ok"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
