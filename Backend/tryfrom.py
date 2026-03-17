from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from datetime import datetime as dt
app = Flask("__name__")

@app.route("/")
def index():
    print("abc")
    if request.method == "GET":
        return render_template("tryform.html")

    name = request.form.get("name")
    pwd = request.form.get("password")
    print(name, pwd)
    return "post"


if __name__ == '__main__':
    # app.run(debug=True)
    dt1 = dt(2020, 10, 10, 12, 12, 12)
    dt2 = dt(2020, 10, 10, 12, 11, 12)
    print(type(dt1))
    print((dt1 - dt2).seconds)
