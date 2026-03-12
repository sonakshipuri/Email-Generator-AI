from flask import Flask, render_template, request, jsonify
from utils.email_generator import generate_email
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/generate", methods=["POST"])
def generate():
    subject   = request.form.get("subject", "").strip()
    recipient = request.form.get("recipient", "").strip()
    purpose   = request.form.get("purpose", "").strip()
    tone      = request.form.get("tone", "formal").strip()
    length    = request.form.get("length", "medium").strip()
    sender    = request.form.get("sender", "").strip()

    if not purpose:
        return jsonify({"error": "Purpose of email cannot be empty."}), 400

    if not tone:   tone   = "formal"
    if not length: length = "medium"
    if not subject:
        subject = "Generate an appropriate subject for this email"

    try:
        email = generate_email(subject, recipient, purpose, tone, length, sender)
        save_email(email, subject, recipient, tone)
        return jsonify({"email": email})

    except Exception as e:
        error_msg = str(e)
        if "429" in error_msg or "quota" in error_msg.lower():
            return jsonify({"error": "Rate limit reached. Please wait a moment and try again."}), 429
        return jsonify({"error": f"Generation failed: {error_msg}"}), 500


def save_email(email, subject, recipient, tone):
    with open("generated_emails.txt", "a", encoding="utf-8") as f:
        f.write(f"\n{'='*60}\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write(f"Subject: {subject} | Recipient: {recipient} | Tone: {tone}\n")
        f.write(f"{'='*60}\n\n")
        f.write(email)
        f.write("\n\n")


if __name__ == "__main__":
    app.run(debug=True)