from flask import Flask, jsonify, request
import requests

app = Flask(__name__)

@app.route('/senior/visao', methods=['GET'])
def obter_dados_visao():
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
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code == 200:
        return jsonify(response.json()["records"])
    else:
        return jsonify({"erro": response.text}), response.status_code

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
