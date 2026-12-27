"""Gerador de texto de chamado de suporte (projeto de estudo).

Uso:
    python scripts/gerador_chamado.py

Faz perguntas simples e monta um texto padronizado para copiar e
colar na ferramenta de chamados. Apertar Enter aceita o valor entre
colchetes. Categoria e prioridade são conferidas: se digitar algo
fora da lista, ele pergunta de novo ("média" e "media" valem igual).
Os dados de exemplo são fictícios.
"""

import unicodedata
from datetime import datetime

CATEGORIAS = ("rede", "impressora", "sistema", "outro")
PRIORIDADES = ("baixa", "media", "alta")


def sem_acento(texto: str) -> str:
    normalizado = unicodedata.normalize("NFKD", texto)
    return "".join(c for c in normalizado if not unicodedata.combining(c)).lower()


def perguntar(rotulo: str, padrao: str = "") -> str:
    resposta = input(f"{rotulo} [{padrao}]: ").strip()
    return resposta or padrao


def perguntar_opcao(rotulo: str, opcoes: tuple, padrao: str) -> str:
    while True:
        resposta = sem_acento(perguntar(rotulo, padrao))
        if resposta in opcoes:
            return resposta
        print(f"  Opção inválida. Escolha uma destas: {', '.join(opcoes)}.")


def main() -> int:
    print("=== Novo chamado (exemplo fictício) ===")
    try:
        solicitante = perguntar("Solicitante", "Usuário Exemplo")
        setor = perguntar("Setor", "Vendas")
        categoria = perguntar_opcao(
            "Categoria (rede/impressora/sistema/outro)", CATEGORIAS, "sistema"
        )
        prioridade = perguntar_opcao(
            "Prioridade (baixa/media/alta)", PRIORIDADES, "media"
        )
        descricao = perguntar(
            "Descreva o problema", "Sistema lento ao abrir relatórios"
        )
        tentativas = perguntar("O que já foi tentado?", "Reiniciou o computador")
    except (EOFError, KeyboardInterrupt):
        print("\nChamado cancelado, nada foi gerado.")
        return 1
    print("\n----- COPIE O TEXTO ABAIXO -----")
    print(f"Chamado aberto em : {datetime.now():%d/%m/%Y %H:%M}")
    print(f"Solicitante       : {solicitante} ({setor})")
    print(f"Categoria         : {categoria}")
    print(f"Prioridade        : {prioridade}")
    print(f"Descrição         : {descricao}")
    print(f"Já tentado        : {tentativas}")
    print("--------------------------------")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
