from client import client
from pydantic import BaseModel

class Todo(BaseModel):
    userId: int
    id: int
    title: str
    completed: bool 

client.strukture(
    url="https://jsonplaceholder.typicode.com/todos/1",
    basemodel_name="Todo",
    method="GET"
)

respo = client.get(
    url="https://jsonplaceholder.typicode.com/todos/1",
    strukture=Todo
)

print(respo.userId)