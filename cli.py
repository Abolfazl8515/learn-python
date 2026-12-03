# import argparse

# parser = argparse.ArgumentParser()

# parser.add_argument("num1")
# parser.add_argument("num2")

# args = parser.parse_args()

# print(args.num1)
# print(args.num2)

import argparse

parser = argparse.ArgumentParser()

subparser = parser.add_subparsers(dest="command",required=True)
sumParser=subparser.add_parser("sum")


sumParser.add_argument("num1",type=int)
sumParser.add_argument("num2",type=int)
args = parser.parse_args()

print(args.num1)
print(args.num2)
print(args.num1+args.num2)