"""Informações do sistema local (projeto de estudo).

Uso:
    python scripts/info_sistema.py

Apenas lê informações da própria máquina. Nada é enviado
para a rede e nenhum dado de terceiros é acessado.
"""

import os
import platform
import shutil
import socket
import sys


def gb(bytes_valor: int) -> str:
    return f"{bytes_valor / (1024 ** 3):.1f} GB"


def main() -> int:
    print("=== Informações do sistema (estudo) ===")
    print(f"Sistema operacional : {platform.system()} {platform.release()}")
    print(f"Versão do SO        : {platform.version()}")
    print(f"Arquitetura         : {platform.machine()}")
    print(f"Hostname            : {socket.gethostname()}")
    print(f"Python              : {sys.version.split()[0]}")
    print(f"Núcleos de CPU      : {os.cpu_count()}")
    disco = shutil.disk_usage(os.path.expanduser("~"))
    print(f"Disco (total)       : {gb(disco.total)}")
    print(f"Disco (livre)       : {gb(disco.free)}")
    print(f"Pasta do usuário    : {os.path.expanduser('~')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
