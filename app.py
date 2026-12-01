import os
from flask import Flask, request, jsonify

app = Flask(__name__)

# Apni WhatsApp Agent API key Render ke Environment Variables mein rakhein
WHATSAPP_AGENT_KEY = os.environ.get("WHATSAPP_AGENT_KEY", "")


@app.route("/webhook", methods=["POST"])
def webhook():
  data = request.get_json(silent=True) or {}
  incoming_text = data.get("message", "") or data.get("text", "")

  if not incoming_text:
    return jsonify({"reply": "Salam! Koi message bhejein, main yahin hoon."})

  reply_text = f"Aapne kaha: {incoming_text}"
  return jsonify({"reply": reply_text})


@app.route("/", methods=["GET"])
def home():
  return "WhatsApp Agent is live!", 200


if __name__ == "__main__":
  port = int(os.environ.get("PORT", 5000))
  app.run(host="0.0.0.0", port=port)
