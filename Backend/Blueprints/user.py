import datetime

from flask import request, render_template, Blueprint, jsonify, redirect, url_for
from models import UserAccount, UserStatus, Product
import random
from exts import db, mail
from flask_mail import Message

blueprint = Blueprint("user", __name__, url_prefix="/user")


def getvc():
    vc = str(random.randint(0, 9999))
    while len(vc) < 4:
        vc = "0" + vc
    return vc


def US_add(email, vc):
    print("new us")
    status = UserStatus(UserEmail=email, VC=vc, VerifyTime=datetime.datetime.now())
    print(type(status.VerifyTime))
    db.session.add(status)
    db.session.commit()
    db.create_all()
    return None


def US_changevc(status, vc):
    print("new vc is", vc)
    status.VC = vc
    status.VerifyTime = datetime.datetime.now()
    db.session.commit()
    db.create_all()
    return None


def Useradd(name, email, pwd):
    user = UserAccount(UserName=name, UserEmail=email, UserPwd=pwd)
    db.session.add(user)
    db.session.commit()
    db.create_all()
    return None


def sendvc(email, vc):
    msg = Message(subject="Verify code", recipients=[email], body=f"Your verify code is {vc}")
    mail.send(msg)
    return None


def UA_add(name, email, pwd):
    print("new ua")
    ua = UserAccount(UserEmail=email, UserName=name, UserPwd=pwd)
    db.session.add(ua)
    db.session.commit()
    db.create_all()
    return None


@blueprint.route("/ownedProducts", methods=["POST", "GET"])
def owned():
    user = UserAccount.query.get(request.args.get("userid"))
    if user != None:
        print(user.UserName)
    products = user.products
    for i in range(len(products)):
        print(products[i].name)
    return render_template("bk2.html", products=products)


@blueprint.route("/selectedProduct", methods=["POST", "GET"])
def selected():
    pro = Product.query.get(request.args.get("productid"))
    if request.method == "POST":
        np = request.form.get("np")
        nd = request.form.get("nd")
        pro.price = np
        pro.detail1 = nd
        db.session.commit()
        owner=pro.owner
        redirect("/user/ownedProducts?userid="+str(owner.id))
    if pro != None:
        print(pro.name)
    return render_template("bk3.html", pro=pro)


@blueprint.route("/login", methods=["POST", "GET"])
def login():
    if request.method == "POST":
        Username = request.form.get("name")
        Userpwd = request.form.get("pwd")
        print(Username, Userpwd)
        Users = UserAccount.query.filter_by(UserName=Username)
        count = 0
        for u in Users:
            print(u.id)
            count += 1
            if u.UserPwd == Userpwd:
                return "login success"
            if count == 0:
                return redirect("/user/signin")
            return redirect("/user/changepwd")
    return render_template("bk1.html")


@blueprint.route("/sendvcSignin")
def signing():
    email = request.args.get("email")
    vc = getvc()
    sendvc(email, vc)
    user = UserStatus.query.filter_by(UserEmail=email).first()
    if user == None:
        print(email, vc)
        US_add(email, vc)
        return jsonify({"code": 200, "message": "", "data": None})
    US_changevc(user, vc)
    return jsonify({"code": 400, "message": "user already exists", "data": None})


@blueprint.route("/sendvcChangepwd")
def changing():
    email = request.args.get("email")
    vc = getvc()
    sendvc(email, vc)
    user = UserStatus.query.filter_by(UserEmail=email).first()
    if user != None:
        print(user.UserEmail, vc)
        US_changevc(user, vc)
        return jsonify({"code": 200, "message": "", "data": None})
    return jsonify({"code": 400, "message": "No such user", "data": None})


@blueprint.route("/signin", methods=["POST", "GET"])
def signin():
    if request.method == "POST":
        Username = request.form.get("name")
        Userpwd = request.form.get("pwd")
        Cuserpwd = request.form.get("cpwd")
        Useremail = request.form.get("email")
        user = UserAccount.query.filter_by(UserEmail=Useremail).first()
        if user != None:
            return "UserAlready signed in"
        inputVC = request.form.get("vc")
        print(Username, Useremail, Userpwd, Cuserpwd, inputVC)
        Us = UserStatus.query.filter_by(UserEmail=Useremail).first()
        correctVC = Us.VC
        if correctVC != inputVC:
            return "Wrong verify code"
        if Userpwd != Cuserpwd:
            return "password and confirm password are different"

        if (datetime.datetime.now() - Us.VerifyTime).total_seconds() > 300:
            return "Verify code expired"
        UA_add(Username, Useremail, Userpwd)

        return "signin success"
    return render_template("signin.html")


@blueprint.route("/changepwd", methods=["POST", "GET"])
def changepwd1():
    if request.method == "POST":
        Useremail = request.form.get("email")
        user = UserAccount.query.filter_by(UserEmail=Useremail).first()
        print(user)
        inputVC = request.form.get("vc")
        Userpwd = request.form.get("pwd")
        Cuserpwd = request.form.get("cpwd")

        if user == None:
            return "This email has not signed in yet"

        Us = UserStatus.query.filter_by(UserEmail=Useremail).first()
        correctVC = Us.VC
        if correctVC != inputVC:
            return "Wrong verify code"

        if (datetime.datetime.now() - Us.VerifyTime).total_seconds() > 300:
            return "Verify code expired"

        if Userpwd != Cuserpwd:
            return "password and confirm password are different"
        print(user.UserName)
        user.UserPwd = Userpwd
        db.session.commit()
        print("changepwd")
        return redirect("/user/login")

    return render_template("changepwd.html")


@blueprint.route("/addproduct")
def addpr():
    user = UserAccount.query.get(1)
    pro = Product(name="Mouse", detail1="This is a mouse", )
