# suporte-n1-scripts

Projeto **de estudo** com scripts Python úteis e **não invasivos** para tarefas comuns de suporte N1.

> Aviso: todos os exemplos e dados deste repositório são **fictícios**, criados apenas para estudo. Não use em ambientes reais sem autorização e revisão.

## Scripts

| Arquivo | O que faz |
|---|---|
| `scripts/ping_dns.py` | Testa conectividade básica (ping) e resolução DNS de um host informado pelo usuário. |
| `scripts/info_sistema.py` | Exibe informações do sistema local (SO, versão do Python, hostname, disco e memória quando disponíveis). |
| `scripts/gerador_chamado.py` | Gera um texto padronizado de abertura de chamado a partir de perguntas simples. |

## Como usar

Requer Python 3.10 ou superior. Nenhuma biblioteca externa é necessária.

```bash
python scripts/ping_dns.py exemplo.com
python scripts/info_sistema.py
python scripts/gerador_chamado.py
```

## O que estes scripts NÃO fazem

- Não acessam, alteram ou coletam dados de terceiros.
- Não fazem varredura de rede, força bruta ou qualquer ação invasiva.
- Apenas leem informações locais ou testam o host que você mesmo informar.

## Objetivo de estudo

Praticar Python, automação de tarefas repetitivas de suporte e documentação clara de procedimentos.
