"""Funções auxiliares: log, autenticação e acesso ao modelo de IA."""

import logging
import os

from fastapi import HTTPException, status
from groq import Groq


def get_logger():
    """Configura o formato dos logs e retorna o logger da aplicação.

    Returns:
        Logger pronto para uso.
    """
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )

    logger = logging.getLogger("fastapi")

    return logger


def common_api_token(api_token: str):
    """Verifica se o token enviado na requisição é válido.

    O valor esperado vem da variável de ambiente API_TOKEN.

    Args:
        api_token: Token enviado como parâmetro na URL.

    Returns:
        Dicionário com o token validado.

    Raises:
        HTTPException: Erro 401, se o token for inválido.
    """
    API_TOKEN = os.getenv("API_TOKEN", "123")

    logger = get_logger()

    logger.info(f"Verificando token de autenticação: {api_token}")

    if api_token != API_TOKEN:
        logger.warning(f"Token de autenticação inválido: {api_token}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token de autenticação inválido",
        )

    logger.info(f"Token de autenticação válido: {api_token}")
    return {"api_token": api_token}


def execute_prompt(prompt: str, model: str = "openai/gpt-oss-20b"):
    """Envia um prompt para o Groq e retorna a resposta do modelo.

    A chave de acesso vem da variável de ambiente GROQ_API_KEY.

    Args:
        prompt: Texto enviado ao modelo.
        model: Nome do modelo de IA que vai responder.

    Returns:
        Texto gerado pelo modelo.
    """
    logger = get_logger()

    # Fazer requisição para o GROQ, enviando o prompt
    logger.info(f"Enviando prompt para o GROQ: {prompt}")
    client = Groq(
        api_key=os.environ.get("GROQ_API_KEY"),
    )

    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": prompt,
            }
        ],
        model=model,
    )
    logger.info("Prompt executado com sucesso no GROQ")

    # Pegar a resposta do GROQ
    resultado = chat_completion.choices[0].message.content

    return resultado
