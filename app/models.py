"""Modelos de entrada e saída de dados usados pela API."""

from enum import Enum

from pydantic import BaseModel


class Numeros(BaseModel):
    """Par de números inteiros usado nas operações matemáticas."""

    numero1: int
    numero2: int


class Resultado(BaseModel):
    """Resultado de uma operação matemática."""

    resultado: float


class TipoOperacao(str, Enum):
    """Operações matemáticas aceitas pela API."""

    soma = "soma"
    subtracao = "subtracao"
    multiplicacao = "multiplicacao"
    divisao = "divisao"


class HistoriaInput(BaseModel):
    """Dados de entrada para gerar uma história."""

    tema: str


class HistoriaOutput(BaseModel):
    """História gerada pelo modelo de IA."""

    historia: str
