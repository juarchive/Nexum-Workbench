"""Scriptable offline access to the same scientific engine as desktop/Android."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys
import tempfile

from nexum.core.portable import MAX_REQUEST, calculate, catalog


def write_json(value, destination=None):
    text = json.dumps(value, ensure_ascii=False, allow_nan=False, indent=2) + '\n'
    if destination is None:
        print(text, end='')
        return
    path = Path(destination)
    # A failed write never truncates an existing result.
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent,
                                     prefix=path.name + '.', suffix='.tmp', delete=False) as stream:
        temporary = Path(stream.name)
        try:
            stream.write(text)
            stream.flush()
        except BaseException:
            temporary.unlink(missing_ok=True)
            raise
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description='Nexum — cálculos reproduzíveis sem interface gráfica')
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('list', help='Listar ferramentas, unidades e hipóteses em JSON')
    example = sub.add_parser('example', help='Obter entradas de exemplo, identificadas como simuladas')
    example.add_argument('tool')
    example.add_argument('--output', type=Path)
    run = sub.add_parser('calculate', help='Calcular com entradas JSON explícitas')
    run.add_argument('tool')
    run.add_argument('inputs', help='Arquivo JSON ou - para entrada padrão')
    run.add_argument('--output', type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == 'list':
            write_json(catalog())
        elif args.command == 'example':
            tool = next((t for t in catalog() if t['id'] == args.tool), None)
            if tool is None:
                raise ValueError('Ferramenta desconhecida.')
            print('Exemplo editável; estes valores não são medições da sua amostra.', file=sys.stderr)
            write_json({f['key']: f['default'] for f in tool['fields']}, args.output)
        else:
            if args.inputs == '-':
                text = sys.stdin.read(MAX_REQUEST + 1)
            else:
                with Path(args.inputs).open(encoding='utf-8') as stream:
                    text = stream.read(MAX_REQUEST + 1)
            if len(text) > MAX_REQUEST:
                raise ValueError('Arquivo de entradas excede o limite de 100.000 caracteres.')
            record = calculate(args.tool, json.loads(text))
            write_json(record, args.output)
    except (ValueError, OSError, ArithmeticError) as exc:
        print(f'Erro: {exc}', file=sys.stderr)
        return 2
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
