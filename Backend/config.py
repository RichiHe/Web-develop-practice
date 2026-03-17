HOSTNAME = "127.0.0.1"
PORT = "3306"
USERNAME = "root"
PASSWORD = "1234"
DATABASE = "poros"
SQLALCHEMY_DATABASE_URI = f"mysql+pymysql://{USERNAME}:{PASSWORD}@" \
                          f"{HOSTNAME}:{PORT}/{DATABASE}?charset=utf8"


MAIL_SERVER = "smtp.qq.com"
MAIL_USE_SSL = True
MAIL_PORT = 465
MAIL_USERNAME = "983111975@qq.com"
MAIL_PASSWORD = "achtawptzuavbcij"
MAIL_DEFAULT_SENDER = "983111975@qq.com"
