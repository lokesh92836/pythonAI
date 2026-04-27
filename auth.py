from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated ="auto")
plain_password="loki7790"
hashed=pwd_context.hash(plain_password)
print(f"plain: {plain_password}")
print(f"hashed:{hashed}")

correct = pwd_context.verify("loki7790",hashed)
print(f"password correct:{correct}")

wrong=pwd_context.verify("wrong password",hashed)
print(f"wrong password:{wrong}")

hash1=pwd_context.hash("loki7790")
hash2=pwd_context.hash("loki7790")

print(hash1 ==hash2)
print(pwd_context.verify("loki7790",hash1))

