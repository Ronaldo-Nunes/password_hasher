from __future__ import annotations

import argparse
import sys
from getpass import getpass

from .core import hash_password


def _read_password(args: argparse.Namespace) -> str:
    if args.password is not None:
        return args.password
    if args.stdin or not sys.stdin.isatty():
        data = sys.stdin.read()
        return data.rstrip("\r\n")
    return getpass("Senha: ")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="passhash",
        description="Gera hash bcrypt ($2b$) com rounds configuráveis.",
    )
    parser.add_argument(
        "-r",
        "--rounds",
        type=int,
        default=10,
        help="fator de custo (4..31), padrão: 10",
    )
    parser.add_argument(
        "-p",
        "--password",
        type=str,
        help="senha em texto (não recomendado em produção)",
    )
    parser.add_argument(
        "--stdin",
        action="store_true",
        help="ler senha do stdin (permite pipe)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    try:
        password = _read_password(args)
        if not password:
            print("Erro: senha vazia.", file=sys.stderr)
            return 2
        hashed = hash_password(password, rounds=args.rounds)
    except Exception as exc:
        print(f"Erro: {exc}", file=sys.stderr)
        return 2

    print(hashed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
