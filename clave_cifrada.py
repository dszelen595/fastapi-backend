from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from passlib.context import CryptContext
app= FastAPI()


crypt = CryptContext(
    schemes=["argon2"],
    deprecated="auto"
)

print(crypt.hash("1234567"))



