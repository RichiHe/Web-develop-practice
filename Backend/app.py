from flask import Flask, render_template, request
import config
from exts import db, mail
from flask_migrate import Migrate
from models import ContactMsg, Product
from flask_mail import Message
from Blueprints.user import blueprint as bp


app = Flask("__name__")
app.config.from_object(config)
db.init_app(app)
migrate = Migrate(app, db)
mail.init_app(app)
app.register_blueprint(bp)


def CM_add(name, email, phone, msg):
    CM = ContactMsg(UserName = name, UserEmail = email, UserPhone = phone, Msg = msg)
    db.session.add(CM)
    db.session.commit()
    db.create_all()
    return None


@app.route("/")
def index():
    print("abc")
    return render_template("index.html")


@app.route("/products")
def products():
    product = Product.query.get(1)
    return render_template("product.html", product=product)


@app.route("/contact", methods=["POST", "GET"])
def contact():
    if request.method == "POST":
        UserName = request.form.get("Name")
        UserEmail = request.form.get("Email")
        UserPhone = request.form.get("Phone")
        message = Message(subject="Test", recipients=[UserEmail], body="This is a testing msg")
        mail.send(message)
        Msg = request.form.get("Text")
        print(UserName, UserEmail, UserPhone, Msg)
        CM_add(UserName, UserEmail, UserPhone, Msg)
        db.create_all()

    return render_template("contact.html")


@app.route("/support")
def support():
    return render_template("support.html")


@app.route("/bk1")
def bk1():
    return render_template("bk1.html")


@app.route("/bk2")
def bk2():
    return render_template("bk2.html")


@app.route("/bk3")
def bk3():
    return render_template("bk3.html")



if __name__ == '__main__':
    app.run(debug=True, port=5020)
