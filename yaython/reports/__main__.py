"""Display the local Yaython SDK index."""
import argparse
import json
from dataclasses import asdict

from . import search, summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="?")
    parser.add_argument("--source", choices=["csv179", "csv194", "android"])
    parser.add_argument("--service")
    parser.add_argument("--method", choices=["GET", "POST", "PUT", "DELETE"])
    args = parser.parse_args()
    if any(vars(args).values()):
        data = [asdict(row) for row in search(args.query or "", service=args.service,
                                             source=args.source, method=args.method)]
    else:
        data = summary()
    print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
