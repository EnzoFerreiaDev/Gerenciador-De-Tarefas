from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"mensagem": "API funcionando!"}


# para testes -> poetry run pytest
# para ativar o ambiente virtual -> poetry env activate
