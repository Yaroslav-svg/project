from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr

app = FastAPI()


# ----------------------------
# Pydantic схема користувача
# ----------------------------

class User(BaseModel):
    id: int
    username: str
    email: EmailStr


class UserCreate(BaseModel):
    username: str
    email: EmailStr


# ----------------------------
# "База даних" — список користувачів
# ----------------------------

users: list[User] = [
    User(id=1, username="pavlo", email="pavlo@example.com"),
    User(id=2, username="anna", email="anna@example.com"),
    User(id=3, username="mike", email="mike@example.com"),
]


# ----------------------------
# Ендпоінти
# ----------------------------

# GET /users — повертає список всіх користувачів
@app.get("/users", response_model=list[User])
def get_users():
    return users


# GET /users/{user_id} — повертає користувача за ID
@app.get("/users/{user_id}", response_model=User)
def get_user_by_id(user_id: int):
    for user in users:
        if user.id == user_id:
            return user

    raise HTTPException(status_code=404, detail="User not found")


# POST /create_user — створює нового користувача
@app.post("/create_user", response_model=User)
def create_user(user_data: UserCreate):
    new_id = users[-1].id + 1 if users else 1

    new_user = User(
        id=new_id,
        username=user_data.username,
        email=user_data.email,
    )

    users.append(new_user)
    return new_user
