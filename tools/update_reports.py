"""Rebuild the offline 2026-12-22 snapshot. No network calls or archive extraction."""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import io
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from zipfile import ZipFile

PACKAGE = Path(__file__).resolve().parents[1] / "yaython"
OUTPUT = PACKAGE / "reports" / "snapshot.json"


def operations():
    for source in sorted((PACKAGE / "API").glob("*_api.py")):
        tree = ast.parse(source.read_text(encoding="utf-8"))
        for fn in ast.walk(tree):
            if not isinstance(fn, ast.FunctionDef) or not fn.name.endswith("_serialize"):
                continue
            args = {k.arg: k.value.value for k in ast.walk(fn)
                    if isinstance(k, ast.keyword) and isinstance(k.value, ast.Constant)
                    and k.arg in {"method", "resource_path"}}
            yield (source.stem.removesuffix("_api"), fn.name[1:-10],
                   args["method"], args["resource_path"])


def read_entry(archive, name):
    matches = [i for i in archive.infolist() if i.filename.rsplit("/", 1)[-1] == name]
    if len(matches) != 1 or matches[0].file_size > 12_000_000:
        raise ValueError(f"unexpected archive entry: {name}")
    return archive.read(matches[0])


def master_report(docx):
    with ZipFile(io.BytesIO(docx)) as doc:
        body = ET.fromstring(read_entry(doc, "document.xml")).find("{*}body")
    classes = {}
    android = Counter()
    severity = {}
    previous = ""
    for table in body:
        if table.tag.endswith("}p"):
            previous = "".join(table.itertext())
            continue
        rows = [["".join(cell.itertext()) for cell in row.findall("{*}tc")]
                for row in table.findall("{*}tr")]
        if not rows:
            continue
        if rows[0] == ["ID", "深刻度", "対象", "領域", "概要"]:
            for key, level, *_ in rows[1:]:
                if not re.fullmatch(r"F-A?\d{1,2}", key) or level not in {"高", "中", "低", "情報"}:
                    raise ValueError("unexpected finding label")
                severity[key] = level
        if rows[0] != ["メソッド", "パス", "Base", "パラメータ"]:
            continue
        match = re.match(r"表F-\d+ (\w+)\((\d+)件", previous)
        if not match or int(match[2]) != len(rows) - 1:
            raise ValueError("unexpected Appendix F format")
        classes[match[1]] = len(rows) - 1
        for method, path, *_ in rows[1:]:
            # Only compare with existing SDK operations. No external routes are exported.
            android[method, path if path.startswith("/") else "/" + path] += 1
    if len(classes) != 36 or sum(classes.values()) != 431 or len(severity) != 20:
        raise ValueError(f"unexpected master report totals: {len(classes)}, {len(severity)}")
    return classes, android, severity


def build(path):
    with ZipFile(path) as z:
        pages = {}
        for suffix, count in (("", 179), (" (1)", 194)):
            data = read_entry(z, f"yay_space_エンドポイント一覧{suffix}.csv")
            entries = {row["endpoint"] for row in csv.DictReader(io.StringIO(data.decode("utf-8-sig")))}
            if len(entries) != count:
                raise ValueError("unexpected CSV count")
            pages[f"csv{count}"] = entries
        classes, android, severity = master_report(read_entry(z, "yay_security_master_report.docx"))
    index = []
    for service, name, method, route in operations():
        sources = [source for source, routes in pages.items() if route in routes]
        if (method, route) in android:
            sources.append("android")
        index.append(dict(service=service, name=name, method=method, path=route, sources=sources))
    return {
        "date": "2026-12-22", "archive_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "schema": "4.26.5", "android_version": "4.30.1",
        "csv": {"first": len(pages["csv179"]), "second": len(pages["csv194"]),
                "common": len(set.intersection(*pages.values())), "unique": len(set.union(*pages.values()))},
        # The two Web totals are summary-PDF figures, not lists of tested endpoints.
        "definitions": {"web": 96, "external_auth": 17, "android": sum(classes.values())},
        "android_classes": classes, "findings": severity, "operations": index,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    snapshot = build(args.archive)
    if args.check:
        if json.loads(OUTPUT.read_text(encoding="utf8")) != snapshot:
            raise SystemExit("snapshot out of date")
    else:
        OUTPUT.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n",
                          encoding="utf8", newline="\n")
    print(len(snapshot["operations"]), "SDK operations")
