import os
import requests
from flask import Flask, request, jsonify, Response
from flask_cors import CORS

app = Flask(__name__)
# Allow any website to talk to this server (CORS)
CORS(app)

# Perplexity API URL
PERPLEXITY_ENDPOINT = "https://api.perplexity.ai/chat/completions"

@app.route('/')
def home():
    return "Perplexity Proxy is Running! Use /api/proxy endpoint."

@app.route('/api/proxy', methods=['POST'])
def proxy_request():
    # 1. Get the API Key from the Header
    api_key = request.headers.get('X-Perplexity-Key')
    if not api_key:
        return jsonify({"error": "Missing API Key"}), 401

    # 2. Get the data from your HTML frontend
    user_payload = request.json

    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:
        # 3. Send the data to Perplexity
        response = requests.post(
            PERPLEXITY_ENDPOINT, 
            json=user_payload, 
            headers=headers
        )

        # 4. Return Perplexity's answer back to your HTML
        return Response(
            response=response.content,
            status=response.status_code,
            mimetype='application/json'
        )
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
