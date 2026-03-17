from flask import Flask, render_template, request, jsonify
import json

app = Flask("__name__")


@app.route("/index", methods=["POST"])
def index():
    data = request.get_json()
    print(data["username"], data["pwd"])
    if data["username"] == "Richi" and data["pwd"] == "1234":
        return jsonify({
            "httpstatus": 200,
            "msg": "success"
        })

    return "wrong username or pwd"


if __name__ == '__main__':
    app.run()
