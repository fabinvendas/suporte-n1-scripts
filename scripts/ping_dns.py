"""Teste básico de conectividade e DNS (projeto de estudo).

Uso:
    python scripts/ping_dns.py exemplo.com

Não faz varredura de rede nem acessa dados de terceiros:
testa apenas o host que você mesmo informar.
"""

import platform
import socket
import subprocess
import sys


def resolver_dns(host: str) -> None:
    print(f"[DNS] Resolvendo {host} ...")
    try:
        infos = socket.getaddrinfo(host, None)
        ips = sorted({info[4][0] for info in infos})
        for ip in ips:
            print(f"  -> {ip}")
    except socket.gaierror as erro:
        print(f"  Falha de DNS: {erro}")


def ping(host: str, tentativas: int = 4) -> None:
    parametro = "-n" if platform.system().lower() == "windows" else "-c"
    print(f"[PING] {tentativas} pacotes para {host} ...")
    resultado = subprocess.run(
        ["ping", parametro, str(tentativas), host],
        capture_output=True,
        text=True,
        timeout=30,
    )
    print(resultado.stdout or resultado.stderr)
    print("Host respondeu." if resultado.returncode == 0 else "Host não respondeu.")


def main() -> int:
    host = sys.argv[1] if len(sys.argv) > 1 else input("Host para testar: ").strip()
    if not host:
        print("Informe um host, ex.: python scripts/ping_dns.py exemplo.com")
        return 1
    resolver_dns(host)
    ping(host)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
