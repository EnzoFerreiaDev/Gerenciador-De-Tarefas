from http import HTTPStatus


def test_ola_mundo(client):

    response = client.get("/")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"mensagem": "API funcionando!"}


def test_exercicio(client):

    response = client.get("/hello")

    assert response.status_code == HTTPStatus.OK
    assert response.text == "Ola mundo!"


def test_create_users(client):

    response = client.post(
        "/users/",
        json={"nome": "alice", "email": "alice@gmail.com", "senha": "secreto123"},
    )

    assert response.status_code == HTTPStatus.CREATED
    assert response.json() == {
        "nome": "alice",
        "email": "alice@gmail.com",
        "id": 1,
    }


def test_list_users(client):
    response = client.get("/users/")
    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        "users": [{"nome": "alice", "email": "alice@gmail.com", "id": 1}]
    }


def test_update_users(client):
    response = client.put(
        "/users/1",
        json={"nome": "alice", "email": "alice@gmail.com", "senha": "secreto123"},
    )

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"nome": "alice", "email": "alice@gmail.com", "id": 1}


def test_delete_user(client):
    response = client.delete("/users/1")

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {"message": "usuario deletado"}
