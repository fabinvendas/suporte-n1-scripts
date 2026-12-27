"""Teste básico de conectividade e DNS (projeto de estudo).

Uso:
    python scripts/ping_dns.py example.com

Sem argumento, o script pergunta qual host testar.
O código de saída é 0 quando o DNS resolve e o host responde ao ping;
é 1 quando qualquer um dos dois falha — assim dá para usar o script
em outro comando e saber se o teste passou.

Não faz varredura de rede nem acessa dados de terceiros:
testa apenas o host que você mesmo informar. Lembre que alguns
servidores bloqueiam ping, então "não respondeu" nem sempre
significa que o serviço está fora do ar.
"""

import platform
import socket
import subprocess
import sys


def resolver_dns(host: str) -> bool:
    print(f"[DNS] Resolvendo {host} ...")
    try:
        infos = socket.getaddrinfo(host, None)
    except socket.gaierror as erro:
        print(f"  Falha de DNS: {erro}")
        return False
    ips = sorted({info[4][0] for info in infos})
    for ip in ips:
        print(f"  -> {ip}")
    return True


def ping(host: str, tentativas: int = 4) -> bool:
    parametro = "-n" if platform.system().lower() == "windows" else "-c"
    print(f"[PING] {tentativas} pacotes para {host} ...")
    try:
        resultado = subprocess.run(
            ["ping", parametro, str(tentativas), host],
            capture_output=True,
            text=True,
            timeout=30,
        )
    except FileNotFoundError:
        print("  Comando 'ping' não encontrado neste sistema.")
        return False
    except subprocess.TimeoutExpired:
        print("  O ping demorou mais de 30 segundos e foi interrompido.")
        return False
    saida = (resultado.stdout or resultado.stderr).strip()
    if saida:
        print(saida)
    respondeu = resultado.returncode == 0
    print("Host respondeu." if respondeu else "Host não respondeu.")
    return respondeu


def main() -> int:
    if len(sys.argv) > 1:
        host = sys.argv[1].strip()
    else:
        try:
            host = input("Host para testar: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return 1
    if not host or " " in host or host.startswith("-"):
        print("Informe um host válido, ex.: python scripts/ping_dns.py example.com")
        return 1
    dns_ok = resolver_dns(host)
    ping_ok = ping(host) if dns_ok else False
    return 0 if dns_ok and ping_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
