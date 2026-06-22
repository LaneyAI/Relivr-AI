# app/services/auth_service.py

from jose import JWTError, jwt
from fastapi import HTTPException
from datetime import datetime, timedelta
from app.config import ACCESS_TOKEN_EXPIRE_MINUTES, ALGORITHM, SECRET_KEY
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

# Mock user data (in a real app, store this securely in a database)
fake_users_db = {
    "admin": {
        "username": "admin",
        "password": "admin",  # In a real app, hash the password
    }
}

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def verify_password(plain_password, hashed_password):
    # In a real app, use a hashing function like bcrypt or Argon2
    return plain_password == hashed_password

def get_user(username: str):
    if username in fake_users_db:
        return fake_users_db[username]
    return None

def create_access_token(data: dict, expires_delta: timedelta = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)):
    to_encode = data.copy()
    expire = datetime.utcnow() + expires_delta
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def verify_token(token: str):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise JWTError("Username not found in token")
        return username
    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid token or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
