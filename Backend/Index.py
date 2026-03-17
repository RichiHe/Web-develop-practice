from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
app = Flask("__name__")

HOSTNAME = "127.0.0.1"

PORT = "3306"

USERNAME = "root"

PASSWORD = "1234"

DATABASE = "db"

app.config["SQLALCHEMY_DATABASE_URI"] = f"mysql+pymysql://{USERNAME}:{PASSWORD}@" \
                                        f"{HOSTNAME}:{PORT}/{DATABASE}?charset=utf8"

db = SQLAlchemy(app)

migrate = Migrate(app, db)


# # with app.app_context():
# #     with db.engine.connect() as conn:
# #         rs = conn.execute(sqlalchemy.text("select 1"))
# #         print(rs.fetchone())
#
class User2(db.Model):
    __tablename__ = "user2"
    id = db.Column(db.Integer, primary_key = True, autoincrement = True)
    name = db.Column(db.String(45), nullable=False)
    pwd = db.Column(db.String(45), nullable=False)
    gender = db.Column(db.String(10), nullable=False)
    age = db.Column(db.Integer, nullable = False)
#
def user_add():
    User = User2(name="Richi", pwd="123456", gender="Male", age=20)
    db.session.add(User)
    db.session.commit()

def check():
    user = User2.query.get(1)
    print(user.name, user.pwd)
    return

def update():
    user = User2.query.get(1)
    print(user.name)
    user.name = "Bella"
    print(user.name)
    db.session.commit()
    return

def delete():
    users = User2.query.filter_by(name="Richi")
    for user in users:
        db.session.delete(user)
    db.session.commit()

with app.app_context():
    # user_add()
    # check()
    # update()
    delete()
    db.create_all()
#
#
#
@app.route("/tryform", methods=["GET", "POST"])
def tryform():
    if request.method == "GET":
        return render_template("tryform.html")

    name = request.form.get("name")
    pwd = request.form.get("password")
    print(name, pwd)
    return "post"


if __name__ == '__main__':
    app.run()
