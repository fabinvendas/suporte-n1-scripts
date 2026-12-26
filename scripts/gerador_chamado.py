"""Gerador de texto de chamado de suporte (projeto de estudo).

Uso:
    python scripts/gerador_chamado.py

Faz perguntas simples e monta um texto padronizado para
copiar e colar na ferramenta de chamados. Os dados de
exemplo são fictícios.
"""

from datetime import datetime


def perguntar(rotulo: str, padrao: str = "") -> str:
    resposta = input(f"{rotulo} [{padrao}]: ").strip()
    return resposta or padrao


def main() -> int:
    print("=== Novo chamado (exemplo fictício) ===")
    solicitante = perguntar("Solicitante", "Usuário Exemplo")
    setor = perguntar("Setor", "Vendas")
    categoria = perguntar("Categoria (rede/impressora/sistema/outro)", "sistema")
    prioridade = perguntar("Prioridade (baixa/media/alta)", "media")
    descricao = perguntar("Descreva o problema", "Sistema lento ao abrir relatórios")
    tentativas = perguntar("O que já foi tentado?", "Reiniciou o computador")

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
