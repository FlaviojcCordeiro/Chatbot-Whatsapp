pip install flask requests openai

from flask import Flask, request, jsonify
import requests
from openai import OpenAI

app = Flask(__name__)

# CONFIGURAÇÕES
ZAPI_INSTANCE_ID = "3E4EB3E76810513B3BD65E8072250E75"
ZAPI_TOKEN = "72385ABDF9A26ED0FA9B94DC"
ZAPI_URL = f"https://api.z-api.io/instances/{ZAPI_INSTANCE_ID}/token/{ZAPI_TOKEN}"

openai_client = OpenAI(api_key="SUA_API_KEY_OPENAI")

# Recebe mensagens do WhatsApp (Webhook)
@app.route("/webhook", methods=["POST"])
def whatsapp_webhook():
    data = request.json
    if data and "message" in data:
        user_message = data["message"]
        phone = data["phone"]

        # Consulta o ChatGPT
        response = openai_client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": user_message}]
        )
        bot_reply = response.choices[0].message.content

        # Envia resposta pelo WhatsApp
        send_message(phone, bot_reply)

    return jsonify({"status": "ok"})

def send_message(phone, message):
    requests.post(f"{ZAPI_URL}/send-text", json={"phone": phone, "message": message})

if __name__ == "__main__":
    app.run(port=5000)

