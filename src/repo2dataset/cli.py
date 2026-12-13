import argparse
import json
import sys
from .core import make_examples, summarize, write_jsonl


def main(argv=None):
    parser = argparse.ArgumentParser(prog="repo2dataset")
    sub = parser.add_subparsers(dest="command", required=True)
    convert = sub.add_parser("convert")
    convert.add_argument("root")
    convert.add_argument("--output", required=True)
    convert.add_argument("--max-examples", type=int, default=500)
    convert.add_argument("--max-chars", type=int, default=4000)
    args = parser.parse_args(argv)
    examples = make_examples(args.root, args.max_examples, args.max_chars)
    write_jsonl(examples, args.output)
    print(json.dumps(summarize(examples), indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
