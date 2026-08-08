from passlib.context import CryptContext

# define hashing algorithms
pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

def hash_password(password: str) -> str:
    # hash a plain text password
    return pwd_context.hash(password)

print(pwd_context)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)