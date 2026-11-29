from uuid import uuid4

from faker import Faker

from models.user import UserData

fake = Faker()


def generate_user() -> UserData:
    user = f"user_{uuid4().hex[:6]}"
    return UserData(username=user, password=fake.password(length=12), email=f"{user}@example.com")
