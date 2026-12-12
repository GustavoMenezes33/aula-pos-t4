from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Numeros(BaseModel):
 numero1: int
 numero2: int

@app.get("/teste")
def hello_world():
 return {"mensagem": "Hello World"}

# Soma Formato 1
# Passando o número 1 e 2 na URL
@app.post("/soma/{numero1}/{numero2}")
def soma(numero1: int, numero2: int):
 total = numero1 + numero2
 return {"resultado": total}

# Soma Formato 2
# Passando o número 1 e 2 na URL
@app.post("/soma_formato2")
def soma_formato2(numero1: int, numero2: int):
 total = numero1 + numero2
 return {"resultado": total}

# Soma Formato 3
# Passando o número 1 e 2 no corpo da requisição em formato JSON
@app.post("/soma_formato3")
def soma_formato3(numeros: Numeros):
 total = numeros.numero1 + numeros.numero2
 return {"resultado": total}
