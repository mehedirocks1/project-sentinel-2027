#!/usr/bin/env python3
import argparse,json,sys
from sentinel.core import audit,DEMO
from sentinel.analyst import ask
from sentinel.server import serve
p=argparse.ArgumentParser(prog="sentinel"); s=p.add_subparsers(dest="cmd")
s.add_parser("demo"); s.add_parser("serve"); a=s.add_parser("ask"); a.add_argument("question")
args=p.parse_args()
if args.cmd=="serve": serve()
elif args.cmd=="ask": print(ask(args.question,audit(DEMO)))
else: print(json.dumps(audit(DEMO),indent=2))
