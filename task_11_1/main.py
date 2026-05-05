from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel

app = FastAPI()
db: dict[int, dict] = {}
next_id = 1


class UserIn(BaseModel):
    username: str
    age: int


class UserOut(UserIn):
    id: int


@app.post("/users", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: UserIn):
    global next_id
    user_id = next_id
    next_id += 1
    db[user_id] = user.model_dump()
    return {"id": user_id, **db[user_id]}


@app.get("/users/{user_id}", response_model=UserOut)
def get_user(user_id: int):
    if user_id not in db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **db[user_id]}


@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    if db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=204)
