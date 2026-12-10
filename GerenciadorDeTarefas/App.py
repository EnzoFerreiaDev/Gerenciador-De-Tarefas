from http import HTTPStatus

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from .schemas import Message, UserDB, UseresPublic, UseresSchemas, UserList

app = FastAPI()
database = []


@app.get("/")
def home():
    return {"mensagem": "API funcionando!"}


@app.get("/hello")
def hello():
    return HTMLResponse(content="Ola mundo!")


@app.post("/users/", status_code=HTTPStatus.CREATED, response_model=UseresPublic)
def create_users(users: UseresSchemas):
    users_with_id = UserDB(**users.model_dump(), id=len(database) + 1)
    database.append(users_with_id)

    return users_with_id


@app.get("/users/", response_model=UserList)
def list_users():
    return {"users": database}


@app.put("/users/{users_id}", response_model=UseresPublic)
def update_users(users_id: int, users: UseresSchemas):
    if users_id > len(database) or users_id < 1:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail="Usuario nao encontardo"
        )

    users_with_id = UserDB(**users.model_dump(), id=users_id)
    database[users_id - 1] = users_with_id

    return users_with_id


@app.delete("/users/{users_id}", response_model=Message)
def delete_user(users_id: int):
    if users_id > len(database) or users_id < 1:
        raise HTTPException(
            status_code=HTTPStatus.NOT_FOUND, detail="Usuario nao encontrado"
        )

    del database[users_id - 1]

    return {"message": "usuario deletado"}


# para testes -> poetry run pytest
# para ativar o ambiente virtual -> poetry env activate
# Testes de Codigo ->
"""python -m pytest
python -m ruff check .
python -m ruff format .
python -m poetry run pytest"""
