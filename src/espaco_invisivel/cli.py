"""Command line: espaco-invisivel gerar|detectar|revelar|remover|tipos."""
from __future__ import annotations

import argparse
import json
import sys

from . import TYPES, __version__, find, generate, reveal, strip


def _text(args) -> str:
    if args.texto:
        return " ".join(args.texto)
    return sys.stdin.read().rstrip("\n") if not sys.stdin.isatty() else ""


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="espaco-invisivel",
                                description="Gere e encontre espaços e caracteres invisíveis (Unicode).")
    p.add_argument("-V", "--version", action="version", version=f"espaco-invisivel {__version__}")
    sub = p.add_subparsers(dest="cmd", required=True)
    g = sub.add_parser("gerar", help="gera caracteres invisíveis")
    g.add_argument("quantidade", nargs="?", type=int, default=1)
    g.add_argument("-t", "--tipo", default="hangul", choices=list(TYPES))
    g.add_argument("-n", "--sem-quebra", action="store_true", help="não imprime quebra de linha no final")
    for name, hlp in (("detectar", "lista os invisíveis de um texto"), ("revelar", "mostra [U+XXXX] no lugar"),
                      ("remover", "remove os invisíveis")):
        s = sub.add_parser(name, help=hlp)
        s.add_argument("texto", nargs="*")
        if name == "detectar":
            s.add_argument("-j", "--json", action="store_true")
    sub.add_parser("tipos", help="lista os tipos do gerador")
    a = p.parse_args(argv)

    if a.cmd == "gerar":
        try:
            out = generate(a.quantidade, a.tipo)
        except ValueError as e:
            p.error(str(e))
        sys.stdout.write(out if a.sem_quebra else out + "\n")
    elif a.cmd == "tipos":
        for t in TYPES.values():
            print(f"{t.id:<12} {t.label:<8} {t.name:<26} {t.note}")
    elif a.cmd == "detectar":
        hits = find(_text(a))
        if a.json:
            print(json.dumps([{"index": i, "codepoint": c, "name": n} for i, c, n in hits]))
        elif not hits:
            print("Nenhum caractere invisível encontrado.")
        else:
            for i, c, n in hits:
                print(f"{i:>5}  {c:<8} {n}")
            print(f"Total: {len(hits)}")
    elif a.cmd == "revelar":
        print(reveal(_text(a)))
    elif a.cmd == "remover":
        print(strip(_text(a)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
