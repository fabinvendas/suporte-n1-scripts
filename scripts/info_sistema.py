"""Informações do sistema local (projeto de estudo).

Uso:
    python scripts/info_sistema.py

Apenas lê informações da própria máquina, para colar num chamado
antes de escalar para o N2. Nada é enviado para a rede.

De propósito, o script não mostra a pasta do usuário: esse caminho
costuma trazer o nome de login da pessoa, e não ajuda no diagnóstico.
O hostname aparece porque ajuda a identificar a máquina no parque;
se for colar a saída num lugar público, apague essa linha.
"""

import os
import platform
import shutil
import socket
import sys


def gb(bytes_valor: int) -> str:
    return f"{bytes_valor / (1024 ** 3):.1f} GB"


def main() -> int:
    print("=== Informações do sistema ===")
    print(f"Sistema operacional : {platform.system()} {platform.release()}")
    print(f"Versão do SO        : {platform.version()}")
    print(f"Arquitetura         : {platform.machine()}")
    print(f"Hostname            : {socket.gethostname()}")
    print(f"Python              : {sys.version.split()[0]}")
    nucleos = os.cpu_count()
    print(f"Núcleos de CPU      : {nucleos if nucleos else 'não identificado'}")
    disco = shutil.disk_usage(os.path.expanduser("~"))
    usado = disco.total - disco.free
    percentual = (usado / disco.total * 100) if disco.total else 0
    print(f"Disco (total)       : {gb(disco.total)}")
    print(f"Disco (usado)       : {gb(usado)} ({percentual:.0f}%)")
    print(f"Disco (livre)       : {gb(disco.free)}")
    if percentual >= 90:
        print("Atenção: disco quase cheio, vale investigar antes de escalar.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
