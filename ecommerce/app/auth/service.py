from passlib.context import CryptContext

pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto",
)

users_db = {
    "admin": {
        "email": "admin",
        "password": pwd_context.hash("admin"),
        "role": "admin",
    }
}


def register_user(email: str, password: str):
    if email in users_db:
        raise ValueError("User already exists")

    users_db[email] = {
        "email": email,
        "password": pwd_context.hash(password),
        "role": "user",
    }


def authenticate(email: str, password: str):
    user = users_db.get(email)
    if not user:
        return None

    if pwd_context.verify(password, user["password"]):
        return user

    return None
