# Scripts de suporte N1

[![verificar](https://github.com/fabinvendas/suporte-n1-scripts/actions/workflows/verificar.yml/badge.svg)](https://github.com/fabinvendas/suporte-n1-scripts/actions/workflows/verificar.yml)

Três scripts pequenos em Python que fiz estudando suporte N1. A ideia é resolver o básico antes de escalar um chamado: coletar as informações da máquina, testar se o problema é rede/DNS e registrar o chamado de um jeito padronizado, sem esquecer de perguntar o que já foi tentado.

São projetos de estudo. Os exemplos de chamado são fictícios e nenhum script acessa dados de terceiros.

## Os scripts

| Arquivo | Para que serve |
| --- | --- |
| `scripts/info_sistema.py` | Mostra sistema operacional, hostname, versão do Python, núcleos de CPU e quanto do disco está usado. |
| `scripts/ping_dns.py` | Resolve o DNS de um host e manda 4 pings. Sai com código 1 se o DNS ou o ping falhar. |
| `scripts/gerador_chamado.py` | Faz algumas perguntas e monta o texto do chamado pronto para copiar e colar. |

## Como rodar

Precisa de Python 3.10 ou mais novo. Não tem biblioteca externa para instalar.

```bash
git clone https://github.com/fabinvendas/suporte-n1-scripts.git
cd suporte-n1-scripts
python scripts/info_sistema.py
python scripts/ping_dns.py example.com
python scripts/gerador_chamado.py
```

No Windows, se `python` não funcionar, tente `py` no lugar.

## Exemplos de saída

`info_sistema.py` (os valores mudam de máquina para máquina):

```text
=== Informações do sistema ===
Sistema operacional : Windows 11
Versão do SO        : 10.0.22631
Arquitetura         : AMD64
Hostname            : DESKTOP-EXEMPLO
Python              : 3.12.4
Núcleos de CPU      : 8
Disco (total)       : 476.9 GB
Disco (usado)       : 310.2 GB (65%)
Disco (livre)       : 166.7 GB
```

Repare que ele não mostra a pasta do usuário: esse caminho traz o nome de login da pessoa e não ajuda no diagnóstico. O hostname fica porque ajuda a identificar a máquina — se for colar a saída num lugar público, apague essa linha.

`ping_dns.py localhost`:

```text
[DNS] Resolvendo localhost ...
  -> 127.0.0.1
[PING] 4 pacotes para localhost ...
...
Host respondeu.
```

Se o host não responder, a última linha vira `Host não respondeu.` e o código de saída é 1. Vale lembrar que alguns servidores bloqueiam ping, então isso sozinho não prova que o serviço caiu.

`gerador_chamado.py`, apertando Enter em tudo para usar os exemplos:

```text
----- COPIE O TEXTO ABAIXO -----
Chamado aberto em : 26/12/2026 21:30
Solicitante       : Usuário Exemplo (Vendas)
Categoria         : sistema
Prioridade        : media
Descrição         : Sistema lento ao abrir relatórios
Já tentado        : Reiniciou o computador
--------------------------------
```

Categoria e prioridade são conferidas: se digitar algo fora da lista, ele pergunta de novo. "média" com acento também é aceito.

## O que estes scripts não fazem

- Não fazem varredura de rede nem testam hosts que você não informou
- Não alteram nada na máquina, só leem informações
- Não enviam dados para lugar nenhum

## Autor

Fabio Henrique Ferreira — Mauá/SP

- GitHub: https://github.com/fabinvendas
- LinkedIn: https://www.linkedin.com/in/fabioferreira01
