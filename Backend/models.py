from exts import db
import datetime


class Product(db.Model):
    __tablename__ = "product"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(45), nullable=False)
    detail1 = db.Column(db.String(1024), nullable=False)
    detail2 = db.Column(db.String(1024), nullable=True)
    detail3 = db.Column(db.String(1024), nullable=True)
    imageurl = db.Column(db.Text, nullable=True)
    userid = db.Column(db.Integer, db.ForeignKey("useraccount.id"), nullable=False)
    owner = db.relationship("UserAccount", backref="products")
    price = db.Column(db.Integer, nullable=False)


class ContactMsg(db.Model):
    __tablename__ = "contactmsg"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    UserName = db.Column(db.String(45))
    UserEmail = db.Column(db.String(45), nullable=False)
    UserPhone = db.Column(db.String(20))
    Msg = db.Column(db.Text, nullable=True)


class UserAccount(db.Model):
    __tablename__ = "useraccount"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    UserName = db.Column(db.String(45))
    UserEmail = db.Column(db.String(45), nullable=False)
    UserPwd = db.Column(db.String(20))


class UserStatus(db.Model):
    __tablename__ = "userstatus"
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    UserEmail = db.Column(db.String(45), nullable=False)
    VC = db.Column(db.String(4))
    VerifyTime = db.Column(db.DateTime)

