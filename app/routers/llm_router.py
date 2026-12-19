"""Rotas que usam inteligência artificial."""

from fastapi import APIRouter, status

from app.models import HistoriaInput, HistoriaOutput
from app.utils import execute_prompt, get_logger

router = APIRouter()

logger = get_logger()


@router.post(
    "/gerar_historia/v1",
    status_code=status.HTTP_200_OK,
    response_model=HistoriaOutput,
)
def gerar_historia(historia: HistoriaInput):
    """Gera uma história sobre o tema informado, usando IA.
    \f
    Args:
        historia: Dados de entrada com o tema da história.

    Returns:
        Dicionário com a história gerada.
    """
    logger.info(f"Gerando história com o tema: {historia.tema}")

    # Montar o prompt
    prompt = f"Escreva uma história sobre o tema: {historia.tema}"

    historia = execute_prompt(prompt)

    logger.info(f"História gerada (primeiros 50 caracteres): {historia[:50]}...")

    return {"historia": historia}
