"""Ponto de entrada da API: cria a aplicação e registra as rotas."""

from dotenv import load_dotenv
from fastapi import Depends, FastAPI

from app.routers import llm_router, operacoes_router
from app.utils import common_api_token

load_dotenv()


app = FastAPI(
    title="API da aula",
    summary="API desenvolvida na disciplina de Construção de APIs para IA",
    version="0.1",
    contact={
        "name": "Rogério Rodrigues Carvalho",
        "url": "https://github.com/rogerior/",
        "email": "rogerior@ufg.br",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
    dependencies=[Depends(common_api_token)],
)


app.include_router(llm_router.router, tags=["IA"], prefix="/ia")
app.include_router(
    operacoes_router.router, tags=["Operações Matemáticas"], prefix="/operacoes"
)
