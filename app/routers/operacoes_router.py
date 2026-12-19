"""Rotas de operações matemáticas."""

from fastapi import APIRouter, HTTPException, status

from app.models import Numeros, Resultado, TipoOperacao
from app.utils import get_logger

router = APIRouter()

logger = get_logger()


# Soma - Formato 1
# http://localhost:8000/soma/v1/4/3
@router.post(
    "/soma/v1/{numero1}/{numero2}",
    response_model=Resultado,
    summary="Soma de dois números",
    description="Esta rota realiza a soma de dois números inteiros passados como parâmetros na URL.",
    status_code=status.HTTP_200_OK,
    deprecated=True,
)
def soma(numero1: int, numero2: int):
    """Soma dois números recebidos no caminho da URL.

    Args:
        numero1: Primeiro número.
        numero2: Segundo número.

    Returns:
        Dicionário com o resultado da soma.
    """
    logger.info(f"Realizando soma: {numero1} + {numero2}")

    total = numero1 + numero2
    logger.info(f"Resultado da soma: {total}")

    return {"resultado": total}


# Soma - Formato 2
# http://localhost:8000/soma/v2?numero1=3&numero2=3
@router.post("/soma/v2", status_code=status.HTTP_200_OK)
def soma_formato2(numero1: int, numero2: int) -> Resultado:
    """Soma dois números recebidos como parâmetros de consulta (query) na URL.
    \f
    Args:
        numero1: Primeiro número.
        numero2: Segundo número.

    Returns:
        Dicionário com o resultado da soma.
    """
    logger.info(f"Realizando soma: {numero1} + {numero2}")

    total = numero1 + numero2
    logger.info(f"Resultado da soma: {total}")

    return {"resultado": total}


# Soma - Formato 3
@router.post(
    "/soma/v3",
    response_model=Resultado,
    status_code=status.HTTP_200_OK,
)
def soma_formato3(numeros: Numeros):
    """Soma dois números recebidos no corpo da requisição.
    \f
    Args:
        numeros: Os dois números da soma.

    Returns:
        Dicionário com o resultado da soma.
    """
    logger.info(f"Realizando soma: {numeros.numero1} + {numeros.numero2}")

    total = numeros.numero1 + numeros.numero2
    logger.info(f"Resultado da soma: {total}")

    return {"resultado": total}


@router.post(
    "/divisao/v1",
    status_code=status.HTTP_200_OK,
    response_model=Resultado,
)
def divisao(numeros: Numeros):
    """Divide o primeiro número pelo segundo.
    \f
    Args:
        numeros: Dividendo (numero1) e divisor (numero2).

    Returns:
        Dicionário com o resultado da divisão.

    Raises:
        HTTPException: Erro 400, se o divisor for zero.
    """
    logger.info(f"Realizando divisão: {numeros.numero1} / {numeros.numero2}")

    if numeros.numero2 == 0:
        logger.error("Tentativa de divisão por zero")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Não é permitido realizar divisão por zero",
        )

    total = numeros.numero1 / numeros.numero2

    logger.info(f"Resultado da divisão: {total}")
    return {"resultado": total}


@router.post(
    "/operacao_matematica/v1",
    status_code=status.HTTP_200_OK,
    response_model=Resultado,
)
def operacao_matematica(numeros: Numeros, operacao: TipoOperacao):
    """Executa a operação matemática escolhida com os dois números.
    \f
    Args:
        numeros: Os dois números da operação.
        operacao: Soma, subtração, multiplicação ou divisão.

    Returns:
        Dicionário com o resultado da operação.
    """
    logger.info(
        f"Realizando operação: {operacao} com os números {numeros.numero1} e {numeros.numero2}"
    )

    if operacao == TipoOperacao.soma:
        resultado = numeros.numero1 + numeros.numero2

    elif operacao == TipoOperacao.subtracao:
        resultado = numeros.numero1 - numeros.numero2

    elif operacao == TipoOperacao.multiplicacao:
        resultado = numeros.numero1 * numeros.numero2

    elif operacao == TipoOperacao.divisao:
        resultado = numeros.numero1 / numeros.numero2

    logger.info(f"Resultado da operação {operacao}: {resultado}")
    return {"resultado": resultado}
