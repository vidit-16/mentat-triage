#!/usr/bin/env python3
"""Reduce a labelled row to the fields a client sends: id, context and turn_index."""
import argparse
import json
from pathlib import Path


def project(task, row):
    if task != 'triage':
        raise ValueError('only the triage projection is defined')
    def pick(obj, keys):
        return {key: obj[key] for key in keys if key in obj}
    result = pick(row, ('id', 'turn_index'))
    result['context'] = [pick(turn, ('speaker', 'text')) for turn in row['context']]
    return result


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--input', type=Path, required=True)
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    rows = [json.loads(line) for line in args.input.read_text().splitlines() if line.strip()]
    args.output.write_text(''.join(json.dumps(project('triage', row), ensure_ascii=False, allow_nan=False) + '\n' for row in rows))


if __name__ == '__main__':
    main()
