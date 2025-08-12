from fastapi import FastAPI, HTTPException
from typing import List
from schemas import User, UserCreate
from models import users

app = FastAPI()

# Create a user
@app.post("/users/", response_model=User)
def create_user(user: UserCreate):
    new_id = len(users)+1
    new_user = User(id=new_id, **user.dict())
    users.append(new_user)
    return new_user

# Get all the users
@app.get("/users/", response_model=List[User])
def get_users():
    return users

# Get user by id
@app.get("/users/{user_id}", response_model=User)
def get_user(user_id:int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User Not Found!")

# Update the user
@app.put("/users/{user_id}", response_model=User)
def update_user(user_id:int, update_user:UserCreate):
    for index, user in enumerate(users):
        if user.id == user_id:
            users[index] = User(id=user_id, **update_user.dict())
            return users[index]
    raise HTTPException(status_code=404, detail="User Not Found")

# delete a user
@app.delete("/users/{user_id}")
def delete_user(user_id:int):
    for index, user in enumerate(users):
        if user.id == user_id:
            del users[index]
            return {'message': 'User deleted'}
    raise HTTPException(status_code=404, detail="User not found!")