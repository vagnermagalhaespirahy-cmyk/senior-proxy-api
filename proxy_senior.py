from flask import Flask, jsonify
import requests

app = Flask(__name__)

@app.route("/senior/visao", methods=["GET", "POST"])  # ← aceita GET e POST
def visao_dinamica():
    url = "https://platform.senior.com.br/t/senior.com.br/bridge/1.0/rest/platform/dynamicviews/executeDynamicView"
    token = "0kZ5Z5HHVpaOL9Qw5mdjekK1F5vG9rQI"

    payload = {
        "view": {
            "id": "13b9ce52892b435e8aeb62a5689a1829",
            "name": "v_employee_individual_development_goal",
            "kind": "Generated"
        },
        "maxRows": 10000,
        "parameters": []
    }

    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        return jsonify(response.json())
    except requests.exceptions.RequestException as e:
        return jsonify({"erro": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
